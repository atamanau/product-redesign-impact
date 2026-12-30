-- Databricks notebook source
-- Input: events. Use UTC and assign each visit to the week of its first event.
CREATE OR REPLACE TEMP VIEW visits AS
WITH ordered AS (
    SELECT *, min(CASE WHEN event_name='task_start' THEN event_no END)
                  OVER (PARTITION BY session_id) AS first_start
    FROM events
), sessions AS (
    SELECT session_id, min(region) AS region, min(device) AS device,
           min(homepage) AS homepage, min(event_time) AS entered,
           max(CASE WHEN event_no=1 THEN event_name END) AS entry_event,
           max(CASE WHEN event_name='task_view' THEN task END) AS task,
           max(CASE WHEN event_name='task_start' THEN task END) AS started_task_name,
           min(first_start) AS start_no,
           min(CASE WHEN event_name='task_start' THEN event_time END) AS started,
           max(CASE WHEN event_name='task_complete' AND event_no>first_start THEN task END) AS finished_task,
           count(CASE WHEN event_name='navigation' AND event_no<first_start THEN 1 END) AS clicks,
           max(CASE WHEN event_name='home_view' AND event_no>1
                    AND (first_start IS NULL OR event_no<first_start) THEN 1 ELSE 0 END) AS looped
    FROM ordered GROUP BY session_id
)
SELECT session_id, region, device, homepage, task,
       CAST(date_trunc('week', entered) AS DATE) AS week_start,
       CASE WHEN entered < DATE '2025-09-08' THEN 'Before' ELSE 'After' END AS period,
       CASE WHEN entry_event='home_view' THEN 'Homepage' ELSE 'Direct' END AS entry,
       CASE WHEN start_no IS NOT NULL THEN 1 ELSE 0 END AS started_task,
       CASE WHEN finished_task=started_task_name THEN 1 ELSE 0 END AS completed,
       CASE WHEN start_no IS NOT NULL THEN clicks END AS clicks_to_start,
       unix_timestamp(started)-unix_timestamp(entered) AS seconds_to_start, looped
FROM sessions
WHERE (entered >= DATE '2025-07-14' AND entered < DATE '2025-09-08')
   OR (entered >= DATE '2025-09-15' AND entered < DATE '2025-11-10');

-- COMMAND ----------
-- result: overview
SELECT entry, region, period, count(*) AS visits, sum(completed) AS completions,
       100.0*avg(completed) AS completion_pct, 100.0*avg(started_task) AS start_pct,
       100.0*avg(looped) AS loop_pct, avg(clicks_to_start) AS mean_clicks,
       median(seconds_to_start) AS median_seconds,
       100e0*sum(completed)/nullif(sum(started_task),0) AS completion_per_start_pct,
       100.0*avg(CASE WHEN device='mobile' THEN 1 ELSE 0 END) AS mobile_pct
FROM visits GROUP BY entry, region, period ORDER BY entry, region, period DESC;

-- COMMAND ----------
-- result: weekly
SELECT week_start, period, region, count(*) AS visits, sum(completed) AS completions,
       100.0*avg(completed) AS completion_pct
FROM visits WHERE entry='Homepage'
GROUP BY week_start, period, region ORDER BY week_start, region;

-- COMMAND ----------
-- result: comparisons
-- Re-use the same contrast for the main question, direct visits and a fictitious pre-release date.
WITH samples AS (
    SELECT entry AS comparison, region, period, completed FROM visits
    UNION ALL
    SELECT 'Placebo', region, CASE WHEN week_start<DATE '2025-08-11' THEN 'Before' ELSE 'After' END,
           completed FROM visits WHERE entry='Homepage' AND period='Before'
    UNION ALL
    SELECT device, region, period, completed FROM visits WHERE entry='Homepage'
), changes AS (
    SELECT comparison, region,
           100.0*(avg(CASE WHEN period='After' THEN completed END)
                 -avg(CASE WHEN period='Before' THEN completed END)) AS change_pp
    FROM samples GROUP BY comparison, region
)
SELECT comparison, max(CASE WHEN region='North' THEN change_pp END) AS north_pp,
       max(CASE WHEN region='South' THEN change_pp END) AS south_pp,
       sum(CASE WHEN region='North' THEN change_pp ELSE -change_pp END) AS difference_pp
FROM changes GROUP BY comparison ORDER BY comparison;

-- COMMAND ----------
-- result: adjusted
-- Standardise each region and period to the same device mix, pooled across pre-release homepage entries.
WITH weights AS (
    SELECT device, 1e0*count(*)/sum(count(*)) OVER () AS weight
    FROM visits WHERE entry='Homepage' AND period='Before' GROUP BY device
), rates AS (
    SELECT region, period, device, avg(completed) AS rate
    FROM visits WHERE entry='Homepage' GROUP BY region, period, device
)
SELECT region, period, sum(100.0*weight*rate) AS adjusted_pct
FROM rates JOIN weights USING(device) GROUP BY region, period ORDER BY region, period DESC;

-- COMMAND ----------
-- result: tasks
-- Include visits that never reached a task in the base, not in the task-specific conversion rates.
WITH assigned AS (
    SELECT *, count(*) OVER (PARTITION BY region, period, device) AS base
    FROM visits WHERE entry='Homepage'
)
SELECT region, period, device, task, max(base) AS homepage_visits, count(*) AS task_views,
       sum(started_task) AS starts, sum(completed) AS completions,
       100.0*avg(started_task) AS starts_per_view_pct,
       100e0*sum(completed)/nullif(sum(started_task),0) AS completions_per_start_pct,
       1000e0*sum(completed)/max(base) AS per_thousand
FROM assigned WHERE task IS NOT NULL
GROUP BY region, period, device, task ORDER BY task, device, region, period DESC;

-- COMMAND ----------
-- result: sensitivity
-- Omit the same calendar week in both regions and recalculate from counts, not averaged weekly rates.
WITH weeks AS (
    SELECT DISTINCT week_start FROM visits
), counts AS (
    SELECT week_start, region, period, device, task, count(*) AS n, sum(completed) AS k
    FROM visits WHERE entry='Homepage' GROUP BY week_start, region, period, device, task
), measures AS (
    SELECT w.week_start AS omitted, region, period,
           100e0*sum(k)/sum(n) AS completion_pct,
           1000e0*sum(CASE WHEN device='mobile' AND task='claim_evidence' THEN n ELSE 0 END)
                 /sum(CASE WHEN device='mobile' THEN n ELSE 0 END) AS mobile_claim_views
    FROM weeks w JOIN counts c ON c.week_start<>w.week_start
    GROUP BY w.week_start, region, period
), contrasts AS (
    SELECT omitted, CASE WHEN (region='North' AND period='After')
                            OR (region='South' AND period='Before') THEN 1 ELSE -1 END AS direction,
           completion_pct, mobile_claim_views
    FROM measures
)
SELECT omitted, sum(direction*completion_pct) AS completion_difference_pp,
       sum(direction*mobile_claim_views) AS mobile_claim_views_difference_per_thousand
FROM contrasts GROUP BY omitted ORDER BY omitted;

-- COMMAND ----------
-- result: uncertainty
-- Sampling error only: the binomial variance of each region and period, added across a comparison.
-- These intervals don't cover a change that affected one region and coincided with the release.
WITH samples AS (
    SELECT 'Homepage' AS comparison, region, period, completed AS outcome
    FROM visits WHERE entry='Homepage'
    UNION ALL
    SELECT concat('Homepage, ', device), region, period, completed FROM visits WHERE entry='Homepage'
    UNION ALL
    SELECT 'Direct', region, period, completed FROM visits WHERE entry='Direct'
    UNION ALL
    SELECT 'Placebo', region, CASE WHEN week_start<DATE '2025-08-11' THEN 'Before' ELSE 'After' END,
           completed FROM visits WHERE entry='Homepage' AND period='Before'
    UNION ALL
    SELECT 'Mobile claim screen views', region, period, CASE WHEN task='claim_evidence' THEN 1 ELSE 0 END
    FROM visits WHERE entry='Homepage' AND device='mobile'
    UNION ALL
    SELECT 'Mobile claim uploads', region, period, CASE WHEN task='claim_evidence' THEN completed ELSE 0 END
    FROM visits WHERE entry='Homepage' AND device='mobile'
    UNION ALL
    SELECT 'Mobile policy downloads', region, period, CASE WHEN task='policy_document' THEN completed ELSE 0 END
    FROM visits WHERE entry='Homepage' AND device='mobile'
), cells AS (
    SELECT comparison, region, CASE WHEN period='After' THEN 1 ELSE -1 END AS direction,
           avg(outcome) AS rate, count(*) AS n
    FROM samples GROUP BY comparison, region, period
), regions AS (
    SELECT comparison, region, 100e0*sum(direction*rate) AS change_pp,
           sum(rate*(1-rate)/n) AS variance
    FROM cells GROUP BY comparison, region
), contrasts AS (
    SELECT comparison,
           max(CASE WHEN region='North' THEN change_pp END) AS north_pp,
           100e0*sqrt(max(CASE WHEN region='North' THEN variance END)) AS north_se_pp,
           max(CASE WHEN region='South' THEN change_pp END) AS south_pp,
           sum(CASE WHEN region='North' THEN change_pp ELSE -change_pp END) AS difference_pp,
           100e0*sqrt(sum(variance)) AS se_pp
    FROM regions GROUP BY comparison
)
SELECT *, difference_pp-1.96e0*se_pp AS lower_pp, difference_pp+1.96e0*se_pp AS upper_pp
FROM contrasts ORDER BY comparison;

-- COMMAND ----------
-- result: windows
-- Move the comparison date and vary its length. A placebo pretends the release happened earlier
-- and uses pre-release weeks only, so any difference it finds can't come from the cards.
WITH weekly AS (
    SELECT week_start, dense_rank() OVER (ORDER BY week_start) AS week_no, region,
           count(*) AS n, sum(completed) AS k
    FROM visits WHERE entry='Homepage' GROUP BY week_start, region
), splits AS (
    SELECT DISTINCT b.week_no AS last_before, l.week_no AS weeks_each_side
    FROM weekly b CROSS JOIN weekly l
    WHERE l.week_no IN (2, 3, 4, 6, 8) AND b.week_no >= l.week_no
      AND b.week_no+l.week_no <= CASE WHEN b.week_no=8 THEN 16 ELSE 8 END
), assigned AS (
    SELECT last_before, weeks_each_side, region, week_start, n, k,
           CASE WHEN week_no<=last_before THEN 'Before' ELSE 'After' END AS block
    FROM splits JOIN weekly
      ON week_no>last_before-weeks_each_side AND week_no<=last_before+weeks_each_side
), blocks AS (
    SELECT last_before, weeks_each_side, region, block, min(week_start) AS first_week,
           1e0*sum(k)/sum(n) AS rate, sum(n) AS n
    FROM assigned GROUP BY last_before, weeks_each_side, region, block
)
SELECT CASE WHEN last_before=8 THEN 'Release' ELSE 'Placebo' END AS comparison, weeks_each_side,
       max(CASE WHEN block='After' THEN first_week END) AS after_starts,
       100e0*sum(CASE WHEN (region='North' AND block='After')
                        OR (region='South' AND block='Before') THEN rate ELSE -rate END) AS difference_pp,
       100e0*sqrt(sum(rate*(1-rate)/n)) AS se_pp
FROM blocks GROUP BY last_before, weeks_each_side
ORDER BY comparison DESC, weeks_each_side, after_starts;
