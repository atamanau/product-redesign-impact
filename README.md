# Account homepage redesign: rollout decision

**Recommendation: keep the northern pilot running. Hold the rollout to the South.**

A fictional motor insurer replaced 15 links with four task cards in the North. The South kept the original homepage. In the North, the median time to start a task fell from 32 to 28 seconds. That figure leaves out anyone who couldn't find their task.

| Decision for the release team | Evidence |
| --- | --- |
| Keep the document shortcut in the pilot | Relative to the South, the North gained 40.8 downloads per 1,000 desktop homepage visits and 22.8 per 1,000 mobile visits. |
| Investigate the mobile route to claims first | In the North, visits reaching the upload screen fell from 160 to 123 per 1,000 mobile homepage entries. |
| Leave the upload form unchanged for now | About 68% of mobile uploads that started in the North were completed in both periods. The drop came earlier. |

The [findings](docs/findings.md#what-would-change-the-rollout-decision) set out what would change this recommendation.

![Compared with the South, the North gained 22.8 policy document downloads but lost 18.5 claim evidence uploads per 1,000 mobile homepage visits.](figures/tasks.png)

## What changed on the homepage?

The original homepage doubled as a directory. Each time the insurer made another service available online, the team responsible for it added a link. The existing links stayed. Over time, the page ended up listing both whole sections and individual actions side by side.

For example, a customer looking for a copy of their policy could open **My policy**, go to **Documents** or select **Download policy document** directly. All three were on the homepage. Only the last link took them straight to the document screen.

The redesign gave four tasks a direct route from the top of the page. The other links were still available through the account menu. The forms themselves didn't change.

| Links on the original homepage, grouped here by topic | Card on the new homepage |
| --- | --- |
| My policy, Documents, Download policy document, Renewal notice | Download my policy document |
| My payments, Payment history, Direct debit, Change payment date | Change my payment date |
| My vehicle, Vehicle details, Update annual mileage | Update my annual mileage |
| My claims, Report an incident, Track a claim, Upload evidence | Upload evidence for a claim |

On desktop the four cards fit in a two-by-two grid. On mobile they appeared in a single column in the order shown above. A customer looking for the claims link might have to scroll. The event data shows whether someone reached the upload screen, not whether they saw the card.

## Did more visits end with a completed task?

Two clicks might be enough to download a policy document. They might also take someone to the wrong page and back. I counted a visit as successful only when the service confirmed a completed task.

I compared eight weeks before and eight weeks after the September 2025 release, excluding the deployment week. The 232,607 homepage visits include those where nobody clicked anything. Visits starting directly on a form bypassed the homepage, so I analysed them separately.

| Completion rate | Before | After | Change in percentage points |
| --- | ---: | ---: | ---: |
| North, new homepage | 41.90% | 42.14% | +0.23 |
| South, original homepage | 42.48% | 41.18% | -1.30 |

The difference between the changes was **+1.53 percentage points**, mostly because completion fell in the South. Sampling alone could move that figure between +0.73 and +2.33 points. The comparison was +4.92 points on desktop and -0.24 points on mobile, where it can't be told apart from no change. Changes are calculated before rounding.

The regions weren't randomly assigned, so those ranges understate the uncertainty. The North's own completion rate barely moved. The positive result relies on the South's decline being one the North would have shared. The [checks on the comparison](docs/findings.md#how-convincing-is-the-comparison) support that reading without proving it. The drop in mobile claim uploads depends much less on the South, which is why the recommendation starts there. A change in the number of customers with an open claim could also explain it, so I'd investigate the route to claims rather than revert the whole homepage.

## Explore the analysis

- [Pilot evidence](docs/findings.md): what changed, how much chance could explain and the mobile claims journey.
- [Checks on the comparison](docs/checks.md): placebo comparisons before the release, the weekly gap between regions and other explanations.
- [Follow-up plan](docs/release-check.md): the mobile test I'd run next and a release check for the next redesign.
- [Measurement rules](docs/measurement.md): eligible visits, event definitions and checks on the regional comparison.
- [SQL investigation](analysis/redesign.sql): follow each visit from its first page to a confirmed completion and compare the two regions.
- [Query results](analysis/results.md): each query with the rows it returned, so you can check the figures without running anything.
- [Reproduce the analysis](docs/setup.md): generate the events and run the same queries locally. All eight SQL result sets matched between Databricks SQL and DuckDB.
- [Simulation notes](docs/simulation.md): how the fictional journeys were constructed. Read these last if you want to investigate the events independently.

The analysis is in the [SQL investigation](analysis/redesign.sql). The Python stands in for what a company would already have: it generates the fictional events, runs the queries locally in DuckDB instead of Databricks, checks the results and draws the charts. It also takes the North's change minus the South's for each task, and the weekly gap between the regions, from the query results.

## About this case study

At work I evaluated a homepage release: whether visitors reached a meaningful action, how many clicks and how much time it took, whether they looped back to the homepage, and how this differed by device and task. That evaluation is the starting point for this case study.

The insurer, its events and every figure here are fictional. The phased rollout, the comparison region and the checks on that comparison were designed for this project. I used AI assistance to build the simulation and the Python around the SQL, run the analysis and draft the documentation. No employer code or customer records are included.
