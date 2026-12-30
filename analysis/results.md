# Query results

Each query from the [SQL notebook](redesign.sql) with the rows it returned for the default dataset (seed 92743). The [local runner](run.py) writes this file with `--results`, so it can be regenerated and compared. The same queries returned the same rows in Databricks SQL. Rates are percentages and differences are percentage points, to three decimals.

## Setup: one row per visit

```sql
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
```

## overview

```sql
SELECT entry, region, period, count(*) AS visits, sum(completed) AS completions,
       100.0*avg(completed) AS completion_pct, 100.0*avg(started_task) AS start_pct,
       100.0*avg(looped) AS loop_pct, avg(clicks_to_start) AS mean_clicks,
       median(seconds_to_start) AS median_seconds,
       100e0*sum(completed)/nullif(sum(started_task),0) AS completion_per_start_pct,
       100.0*avg(CASE WHEN device='mobile' THEN 1 ELSE 0 END) AS mobile_pct
FROM visits GROUP BY entry, region, period ORDER BY entry, region, period DESC;
```

| entry | region | period | visits | completions | completion_pct | start_pct | loop_pct | mean_clicks | median_seconds | completion_per_start_pct | mobile_pct |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Direct | North | Before | 13423 | 9347 | 69.634 | 83.640 | 0.000 | 0.000 | 17 | 83.255 | 63.786 |
| Direct | North | After | 13594 | 9323 | 68.582 | 82.551 | 0.000 | 0.000 | 16 | 83.078 | 68.832 |
| Direct | South | Before | 11902 | 8313 | 69.845 | 83.524 | 0.000 | 0.000 | 16 | 83.623 | 57.125 |
| Direct | South | After | 12139 | 8311 | 68.465 | 82.321 | 0.000 | 0.000 | 17 | 83.168 | 61.793 |
| Homepage | North | Before | 61721 | 25864 | 41.905 | 50.464 | 12.265 | 1.715 | 32 | 83.038 | 63.828 |
| Homepage | North | After | 61411 | 25878 | 42.139 | 50.162 | 11.786 | 1.215 | 28 | 84.006 | 68.351 |
| Homepage | South | Before | 55034 | 23377 | 42.477 | 50.925 | 12.243 | 1.716 | 31 | 83.412 | 57.346 |
| Homepage | South | After | 54441 | 22419 | 41.180 | 49.812 | 12.342 | 1.721 | 31 | 82.672 | 61.432 |

## weekly

```sql
SELECT week_start, period, region, count(*) AS visits, sum(completed) AS completions,
       100.0*avg(completed) AS completion_pct
FROM visits WHERE entry='Homepage'
GROUP BY week_start, period, region ORDER BY week_start, region;
```

| week_start | period | region | visits | completions | completion_pct |
| --- | --- | --- | ---: | ---: | ---: |
| 2025-07-14 | Before | North | 7749 | 3335 | 43.038 |
| 2025-07-14 | Before | South | 6893 | 2936 | 42.594 |
| 2025-07-21 | Before | North | 7833 | 3234 | 41.287 |
| 2025-07-21 | Before | South | 6838 | 2853 | 41.723 |
| 2025-07-28 | Before | North | 7602 | 3137 | 41.265 |
| 2025-07-28 | Before | South | 6846 | 2842 | 41.513 |
| 2025-08-04 | Before | North | 7731 | 3331 | 43.086 |
| 2025-08-04 | Before | South | 6827 | 2997 | 43.899 |
| 2025-08-11 | Before | North | 7739 | 3224 | 41.659 |
| 2025-08-11 | Before | South | 6789 | 2795 | 41.170 |
| 2025-08-18 | Before | North | 7779 | 3304 | 42.473 |
| 2025-08-18 | Before | South | 6953 | 3014 | 43.348 |
| 2025-08-25 | Before | North | 7650 | 3167 | 41.399 |
| 2025-08-25 | Before | South | 6859 | 2938 | 42.834 |
| 2025-09-01 | Before | North | 7638 | 3132 | 41.005 |
| 2025-09-01 | Before | South | 7029 | 3002 | 42.709 |
| 2025-09-15 | After | North | 7600 | 3303 | 43.461 |
| 2025-09-15 | After | South | 6810 | 2848 | 41.821 |
| 2025-09-22 | After | North | 7676 | 3230 | 42.079 |
| 2025-09-22 | After | South | 6645 | 2801 | 42.152 |
| 2025-09-29 | After | North | 7707 | 3340 | 43.337 |
| 2025-09-29 | After | South | 6741 | 2891 | 42.887 |
| 2025-10-06 | After | North | 7706 | 3195 | 41.461 |
| 2025-10-06 | After | South | 6934 | 2864 | 41.304 |
| 2025-10-13 | After | North | 7688 | 3195 | 41.558 |
| 2025-10-13 | After | South | 6876 | 2719 | 39.543 |
| 2025-10-20 | After | North | 7668 | 3160 | 41.210 |
| 2025-10-20 | After | South | 6780 | 2731 | 40.280 |
| 2025-10-27 | After | North | 7758 | 3267 | 42.111 |
| 2025-10-27 | After | South | 6806 | 2755 | 40.479 |
| 2025-11-03 | After | North | 7608 | 3188 | 41.903 |
| 2025-11-03 | After | South | 6849 | 2810 | 41.028 |

## comparisons

```sql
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
```

| comparison | north_pp | south_pp | difference_pp |
| --- | ---: | ---: | ---: |
| Direct | -1.052 | -1.380 | 0.328 |
| Homepage | 0.234 | -1.297 | 1.531 |
| Placebo | -0.532 | 0.091 | -0.623 |
| desktop | 2.966 | -1.950 | 4.916 |
| mobile | -0.455 | -0.211 | -0.244 |

## adjusted

```sql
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
```

| region | period | adjusted_pct |
| --- | --- | ---: |
| North | Before | 42.170 |
| North | After | 43.057 |
| South | Before | 42.129 |
| South | After | 41.236 |

## tasks

```sql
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
```

| region | period | device | task | homepage_visits | task_views | starts | completions | starts_per_view_pct | completions_per_start_pct | per_thousand | views_per_thousand |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| North | Before | desktop | annual_mileage | 22326 | 2114 | 1649 | 1396 | 78.004 | 84.657 | 62.528 | 94.688 |
| North | After | desktop | annual_mileage | 19436 | 1829 | 1363 | 1175 | 74.522 | 86.207 | 60.455 | 94.104 |
| South | Before | desktop | annual_mileage | 23474 | 2248 | 1773 | 1513 | 78.870 | 85.336 | 64.454 | 95.766 |
| South | After | desktop | annual_mileage | 20997 | 2078 | 1589 | 1330 | 76.468 | 83.700 | 63.342 | 98.967 |
| North | Before | mobile | annual_mileage | 39395 | 3365 | 2466 | 2003 | 73.284 | 81.225 | 50.844 | 85.417 |
| North | After | mobile | annual_mileage | 41975 | 3073 | 2253 | 1775 | 73.316 | 78.784 | 42.287 | 73.210 |
| South | Before | mobile | annual_mileage | 31560 | 2719 | 1964 | 1584 | 72.232 | 80.652 | 50.190 | 86.153 |
| South | After | mobile | annual_mileage | 33444 | 2830 | 2077 | 1681 | 73.392 | 80.934 | 50.263 | 84.619 |
| North | Before | desktop | claim_evidence | 22326 | 3874 | 3216 | 2327 | 83.015 | 72.357 | 104.228 | 173.520 |
| North | After | desktop | claim_evidence | 19436 | 3324 | 2739 | 2019 | 82.401 | 73.713 | 103.879 | 171.023 |
| South | Before | desktop | claim_evidence | 23474 | 4136 | 3490 | 2559 | 84.381 | 73.324 | 109.014 | 176.195 |
| South | After | desktop | claim_evidence | 20997 | 3699 | 3080 | 2261 | 83.266 | 73.409 | 107.682 | 176.168 |
| North | Before | mobile | claim_evidence | 39395 | 6306 | 5012 | 3383 | 79.480 | 67.498 | 85.874 | 160.071 |
| North | After | mobile | claim_evidence | 41975 | 5163 | 4093 | 2787 | 79.276 | 68.092 | 66.397 | 123.002 |
| South | Before | mobile | claim_evidence | 31560 | 5074 | 4085 | 2767 | 80.508 | 67.736 | 87.674 | 160.773 |
| South | After | mobile | claim_evidence | 33444 | 5412 | 4281 | 2900 | 79.102 | 67.741 | 86.712 | 161.823 |
| North | Before | desktop | payment_date | 22326 | 2939 | 2536 | 2106 | 86.288 | 83.044 | 94.329 | 131.640 |
| North | After | desktop | payment_date | 19436 | 2664 | 2285 | 1858 | 85.773 | 81.313 | 95.596 | 137.065 |
| South | Before | desktop | payment_date | 23474 | 3108 | 2674 | 2234 | 86.036 | 83.545 | 95.169 | 132.402 |
| South | After | desktop | payment_date | 20997 | 2689 | 2255 | 1850 | 83.860 | 82.040 | 88.108 | 128.066 |
| North | Before | mobile | payment_date | 39395 | 4648 | 3835 | 2935 | 82.509 | 76.532 | 74.502 | 117.985 |
| North | After | mobile | payment_date | 41975 | 5174 | 4149 | 3183 | 80.189 | 76.717 | 75.831 | 123.264 |
| South | Before | mobile | payment_date | 31560 | 3765 | 3084 | 2358 | 81.912 | 76.459 | 74.715 | 119.297 |
| South | After | mobile | payment_date | 33444 | 4022 | 3251 | 2481 | 80.830 | 76.315 | 74.184 | 120.261 |
| North | Before | desktop | policy_document | 22326 | 5379 | 4904 | 4766 | 91.169 | 97.186 | 213.473 | 240.930 |
| North | After | desktop | policy_document | 19436 | 5502 | 4896 | 4748 | 88.986 | 96.977 | 244.289 | 283.083 |
| South | Before | desktop | policy_document | 23474 | 5665 | 5181 | 5033 | 91.456 | 97.143 | 214.407 | 241.331 |
| South | After | desktop | policy_document | 20997 | 4967 | 4430 | 4292 | 89.189 | 96.885 | 204.410 | 236.558 |
| North | Before | mobile | policy_document | 39395 | 8607 | 7529 | 6948 | 87.475 | 92.283 | 176.368 | 218.480 |
| North | After | mobile | policy_document | 41975 | 10584 | 9027 | 8333 | 85.289 | 92.312 | 198.523 | 252.150 |
| South | Before | mobile | policy_document | 31560 | 6713 | 5775 | 5329 | 86.027 | 92.277 | 168.853 | 212.706 |
| South | After | mobile | policy_document | 33444 | 7235 | 6155 | 5624 | 85.073 | 91.373 | 168.162 | 216.332 |

## sensitivity

```sql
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
```

| omitted | completion_difference_pp | mobile_claim_views_difference_per_thousand |
| --- | ---: | ---: |
| 2025-07-14 | 1.677 | -37.775 |
| 2025-07-21 | 1.549 | -37.413 |
| 2025-07-28 | 1.579 | -38.387 |
| 2025-08-04 | 1.499 | -38.747 |
| 2025-08-11 | 1.680 | -39.039 |
| 2025-08-18 | 1.487 | -38.985 |
| 2025-08-25 | 1.409 | -36.888 |
| 2025-09-01 | 1.370 | -37.715 |
| 2025-09-15 | 1.436 | -37.639 |
| 2025-09-22 | 1.675 | -37.714 |
| 2025-09-29 | 1.601 | -37.093 |
| 2025-10-06 | 1.647 | -38.698 |
| 2025-10-13 | 1.378 | -38.036 |
| 2025-10-20 | 1.536 | -39.743 |
| 2025-10-27 | 1.435 | -38.272 |
| 2025-11-03 | 1.543 | -37.760 |

## uncertainty

```sql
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
```

| comparison | north_pp | north_se_pp | south_pp | difference_pp | se_pp | lower_pp | upper_pp |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Direct | -1.052 | 0.562 | -1.380 | 0.328 | 0.819 | -1.278 | 1.933 |
| Homepage | 0.234 | 0.281 | -1.297 | 1.531 | 0.410 | 0.728 | 2.335 |
| Homepage, desktop | 2.966 | 0.490 | -1.950 | 4.916 | 0.682 | 3.580 | 6.253 |
| Homepage, mobile | -0.455 | 0.341 | -0.211 | -0.244 | 0.512 | -1.247 | 0.759 |
| Mobile claim screen views | -3.707 | 0.245 | 0.105 | -3.812 | 0.378 | -4.553 | -3.070 |
| Mobile claim uploads | -1.948 | 0.186 | -0.096 | -1.852 | 0.289 | -2.419 | -1.284 |
| Mobile policy downloads | 2.216 | 0.273 | -0.069 | 2.285 | 0.401 | 1.498 | 3.071 |
| Placebo | -0.532 | 0.397 | 0.091 | -0.623 | 0.579 | -1.758 | 0.512 |

## windows

```sql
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
```

| comparison | weeks_each_side | after_starts | difference_pp | se_pp |
| --- | ---: | --- | ---: | ---: |
| Release | 2 | 2025-09-15 | 2.351 | 0.822 |
| Release | 3 | 2025-09-15 | 2.005 | 0.671 |
| Release | 4 | 2025-09-15 | 1.432 | 0.580 |
| Release | 6 | 2025-09-15 | 1.623 | 0.474 |
| Release | 8 | 2025-09-15 | 1.531 | 0.410 |
| Placebo | 2 | 2025-07-28 | -0.519 | 0.820 |
| Placebo | 2 | 2025-08-04 | 0.176 | 0.820 |
| Placebo | 2 | 2025-08-11 | 0.316 | 0.820 |
| Placebo | 2 | 2025-08-18 | -0.987 | 0.820 |
| Placebo | 2 | 2025-08-25 | -1.364 | 0.818 |
| Placebo | 3 | 2025-08-04 | -0.326 | 0.669 |
| Placebo | 3 | 2025-08-11 | -0.116 | 0.669 |
| Placebo | 3 | 2025-08-18 | -1.145 | 0.669 |
| Placebo | 4 | 2025-08-11 | -0.623 | 0.579 |

## task_changes

Change in the North minus the change in the South, per 1,000 homepage entries on each device. Calculated by the runner from `tasks`.

| device | task | views_per_1000 | completions_per_1000 |
| --- | --- | ---: | ---: |
| desktop | annual_mileage | -3.785 | -0.961 |
| desktop | claim_evidence | -2.470 | 0.983 |
| desktop | payment_date | 9.761 | 8.328 |
| desktop | policy_document | 46.926 | 40.813 |
| mobile | annual_mileage | -10.672 | -8.630 |
| mobile | claim_evidence | -38.119 | -18.515 |
| mobile | payment_date | 4.315 | 1.860 |
| mobile | policy_document | 30.045 | 22.847 |

## changes

Change in the North minus the change in the South for the device-adjusted rate and the effort measures. Calculated by the runner from `adjusted` and `overview`.

| device_adjusted_pp | starts_pp | loops_pp | mean_clicks | median_seconds |
| ---: | ---: | ---: | ---: | ---: |
| 1.780 | 0.811 | -0.577 | -0.505 | -4 |

## weekly_gap

North minus South completion rate in each week, with the standard error from sampling alone. Calculated by the runner from `weekly`.

| week_start | period | gap_pp | se_pp |
| --- | --- | ---: | ---: |
| 2025-07-14 | Before | 0.444 | 0.819 |
| 2025-07-21 | Before | -0.436 | 0.816 |
| 2025-07-28 | Before | -0.248 | 0.821 |
| 2025-08-04 | Before | -0.813 | 0.823 |
| 2025-08-11 | Before | 0.490 | 0.819 |
| 2025-08-18 | Before | -0.875 | 0.817 |
| 2025-08-25 | Before | -1.436 | 0.821 |
| 2025-09-01 | Before | -1.703 | 0.815 |
| 2025-09-15 | After | 1.640 | 0.825 |
| 2025-09-22 | After | -0.073 | 0.827 |
| 2025-09-29 | After | 0.450 | 0.826 |
| 2025-10-06 | After | 0.157 | 0.815 |
| 2025-10-13 | After | 2.015 | 0.815 |
| 2025-10-20 | After | 0.930 | 0.819 |
| 2025-10-27 | After | 1.632 | 0.817 |
| 2025-11-03 | After | 0.875 | 0.821 |

## gap_spread

How much the weekly gap varied in each period, next to the variation that sampling alone would produce. Calculated by the runner from `weekly_gap`.

| period | weeks | mean_gap_pp | observed_sd_pp | sampling_sd_pp |
| --- | ---: | ---: | ---: | ---: |
| Before | 8 | -0.572 | 0.798 | 0.819 |
| After | 8 | 0.953 | 0.756 | 0.821 |
