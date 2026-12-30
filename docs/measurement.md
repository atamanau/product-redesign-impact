# How the homepage is measured

## The decision

A fictional motor insurer replaced its long list of account links with four task cards in the North region. Customers in the South still see the list. The product owner wants to know whether to roll out the cards to the South, revise them first or revert the change.

North was ready to release first. Customers weren't randomly assigned. Both regions use the same policy forms and tracking. The comparison relies on the assumption that, without the redesign, the change in the North would have been similar to the change in the South.

## Who had a chance to see the change?

The release started on Monday 8 September 2025. Compare the eight full weeks from 14 July to 7 September with the eight from 15 September to 9 November, inclusive. The deployment week is excluded from both regions. All dates refer to the first event of the session in UTC.

Include visits that started on the signed-in homepage, even if the visitor never clicked anything. Exclude visits starting directly on a task page. Someone who opens a link to the claims form in an email has bypassed the page being tested. Keep those visits as a separate check for changes elsewhere in the portal.

The unit is a visit. The same customer can return more than once. The result doesn't measure how many distinct customers succeeded.

## Event data

The synthetic dataset represents a standardised event table prepared for product analysis, rather than a raw web analytics export. It covers the four tasks featured on the [redesigned homepage](../README.md#what-changed-on-the-homepage). Other account services are outside the scope of the simulation. The table records navigation steps, not which individual link a visitor selected or which cards were visible on screen.

`events.parquet` contains one row per event. The session key is `session_id`. `event_no` starts at one and orders events within that session. `event_time` is a UTC timestamp. `region` is North or South, `device` is mobile or desktop, and `homepage` is the version available in that region (`list` or `cards`), not evidence that a visitor saw it.

| event_name | When it is recorded |
| --- | --- |
| `home_view` | The signed-in homepage loads, including any return to it. |
| `navigation` | A visitor selects a link or card, opens a category or goes back. |
| `task_view` | The form or document screen loads. |
| `task_start` | The visitor makes the first edit, selects a file or requests a document. |
| `task_complete` | The service confirms the change, accepts the upload or delivers the document. |

`task` is populated on task screens, starts and completions only. The four values are `policy_document`, `claim_evidence`, `annual_mileage` and `payment_date`. If someone leaves before reaching a task screen, we don't know what they came to do.

### Why one task attempt per visit?

In practice, someone could download a policy document and then change their payment date in the same visit. Counting all clicks from the start of that visit would overstate the effort needed to change the payment date.

The simulation allows at most one attempt per visit so that the navigation steps leading up to a task start belong to a single journey. With multiple attempts, I'd identify each attempt separately, match it to its own completion and count navigation from the start of that journey. A visit with two completed tasks would still count only once in the homepage completion rate.

## Measures

| Question | Measure |
| --- | --- |
| Did more visits result in a completed task? | **Primary:** visits with a confirmed completion after a matching start, divided by all homepage entries. |
| Did people start a task? | Visits with a task start divided by all homepage entries. Navigation alone doesn't qualify. |
| Where did visitors get stuck? | For each task, starts per task view and completions per start. Also report completions per 1,000 homepage entries so a changing denominator doesn't hide a loss of reach. |
| How much effort did it take? | Mean navigation clicks and median elapsed seconds before the first start, among visits with a start. Show the start rate alongside these measures. |
| Did visitors go round in circles? | Share of homepage entries with a second homepage view before a task start, including visits that never started a task. |

For each rate, subtract the North pre-release rate from its post-release rate, then subtract the equivalent change in the South. Report the difference in percentage points. Check weekly trends, device mix and direct entries before attributing any change to the homepage. A flat comparison series alone doesn't establish causality.

## How much weight the comparison can carry

There is one region per design, so the comparison has two sources of uncertainty. They need different checks.

| Source | Check | What it can't show |
| --- | --- | --- |
| Sampling: the same weeks could have produced slightly different rates | A range of 1.96 standard errors either side of each difference, from the binomial variance of the four region and period rates | Whether the regions would have moved together without the release |
| Instability between regions: the gap may drift for reasons unrelated to the homepage | Placebo comparisons at every possible date within the pre-release weeks, using two, three and four weeks on each side. Compare the week-to-week spread of the gap with the spread sampling would produce. Repeat the release comparison with shorter windows. | A one-off change in one region during the release week |

Report the sampling range as the least uncertainty there can be, not as a confidence interval for the effect of the cards. Standard errors that treat each visit as independently assigned would be valid in a randomised test. Here they describe the precision of the rates, not of the causal claim.

The original professional question concerned a homepage release, meaningful actions, navigation effort, loops and completion. The insurer, phased rollout, comparison region and checks are independent choices for this case study.
