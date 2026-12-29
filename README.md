# Did the new homepage make self-service easier?

A fictional motor insurer replaced 15 links on its customer account homepage with four task cards. Customers in the North saw the new homepage first. The South kept the original list.

**I'd keep the pilot running but hold off on the wider rollout.** In the North, the median time to start a task fell from 32 to 28 seconds. That figure leaves out anyone who couldn't find their task. On mobile, visits reaching the claim upload screen fell from 160 to 123 per 1,000 homepage entries.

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

The difference between the changes was **+1.53 percentage points**, mostly because completion fell in the South. The comparison was +4.92 points on desktop and -0.24 points on mobile. Changes are calculated before rounding.

In the North, about 68% of uploads started on mobile were completed, both before and after the release. The drop came earlier. I'd check demand for uploads and how customers find the form before changing the form itself. The regions weren't randomly assigned, so the comparison alone can't establish that the new layout caused the drop.

## Explore the analysis

- [Findings and rollout recommendation](docs/findings.md): the weekly comparison, the mobile claims journey and what I'd test next.

- [Measurement rules](docs/measurement.md): eligible visits, event definitions and checks on the regional comparison.
- [SQL investigation](analysis/redesign.sql): follow each visit from its first page to a confirmed completion and compare the two regions.
- [Reproduce the analysis](docs/setup.md): generate the events and run the same queries locally. All six SQL result sets matched between Databricks SQL and DuckDB.
- [Simulation notes](docs/simulation.md): how the fictional journeys were constructed. Read these last if you want to investigate the events independently.

## About this case study

This case study is inspired by a homepage release I evaluated in my professional work. The insurer, events and phased rollout are fictional. I used AI assistance to build the simulation, run the analysis and draft the documentation. No employer code or customer records are included.
