# Would I roll out the task cards?

Not unchanged. Policy document downloads increased, but completed claim uploads per 1,000 mobile homepage entries fell. The overall rate gives both tasks the same weight. For a customer with an outstanding claim, the two aren't interchangeable.

## What changed in the pilot?

Of 301,151 synthetic visits, 17,486 took place during the deployment week. A further 51,058 started on a task page rather than the homepage. That leaves **232,607 homepage entries**. I kept visits where the customer left without clicking anything.

| Region and period | Homepage entries | Completed tasks | Started a task | Returned to the homepage before starting | Mean clicks to start | Median seconds to start |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| North before | 61,721 | 25,864 | 50.46% | 12.26% | 1.72 | 32 |
| North after | 61,411 | 25,878 | 50.16% | 11.79% | 1.21 | 28 |
| South before | 55,034 | 23,377 | 50.92% | 12.24% | 1.72 | 31 |
| South after | 54,441 | 22,419 | 49.81% | 12.34% | 1.72 | 31 |

The North recorded just 14 more completions after the release. Its completion rate rose by 0.23 percentage points while the South's fell by 1.30. Subtracting the second change from the first gives +1.53 points. This is a difference-in-differences comparison, not a randomised test.

The share of visits with a task start fell slightly in the North but fell further in the South. The difference between the changes was +0.81 points. The share of visits that looped back to the homepage changed by -0.58 points relative to the South. This includes visits where nobody started a task.

Among visitors who started a task, the mean number of clicks in the North fell from 1.72 to 1.21 and the median time fell by four seconds. Both measures barely changed in the South. These figures exclude everyone who couldn't find their task. They can also improve if a larger share of starts are for quick tasks.

## How convincing is the comparison?

![Weekly completion rates in both regions. The North trailed the South just before deployment, and the South dipped in October.](../figures/weekly.png)

Before the release, the gap between regions was already moving. Comparing the last four pre-release weeks with the first four gives a difference of **-0.62 points** when neither region had the cards. I'd be wary of attributing the full +1.53 points to the design.

| Check | Result | Interpretation |
| --- | --- | --- |
| Drop one calendar week at a time from both regions | +1.37 to +1.68 points | The positive comparison doesn't depend on one week. This range isn't a confidence interval. |
| Apply the same pre-release device mix to both regions and periods | +1.78 points | A changing mobile share doesn't explain the positive comparison. |
| Compare direct visits to forms, bypassing the homepage | +0.33 points | A smaller difference is visible even without exposure. These visitors may have different intentions, so I wouldn't subtract this from the main result. |

There is only one region per design after release. Treating every visit as an independent assignment would make the estimate look much more precise than the rollout supports. The comparison would be misleading if, for example, a change in claims demand affected only the North.

## Where did the mobile claims journey change?

| Mobile claims measure | North before | North after | South before | South after |
| --- | ---: | ---: | ---: | ---: |
| Homepage entries | 39,395 | 41,975 | 31,560 | 33,444 |
| Upload screen views per 1,000 entries | 160.1 | 123.0 | 160.8 | 161.8 |
| Started an upload, among screen views | 79.48% | 79.28% | 80.51% | 79.10% |
| Completed an upload, among starts | 67.50% | 68.09% | 67.74% | 67.74% |
| Completed uploads per 1,000 entries | 85.9 | 66.4 | 87.7 | 86.7 |

Looking only at completion after a start would have missed the issue. In the North, mobile homepage traffic increased while visits reaching the upload screen fell from 6,306 to 5,163. Relative to the South, there were 38.1 fewer screen views and 18.5 fewer completed uploads per 1,000 mobile entries. Omitting individual weeks put the relative fall in screen views between 36.9 and 39.7 per 1,000.

Over the same period, mobile policy document downloads increased by 22.8 per 1,000 relative to the South. That gain masks the drop in claims uploads and part of the drop in mileage changes. On desktop, policy documents accounted for 40.8 of the 49.2 additional completions per 1,000 entries relative to the South.

## What I'd test next

First I'd check whether the North had fewer open claims requiring evidence and whether customers received more direct links to the upload screen. The events show direct visits, but not how many links were sent. I'd also verify that the mobile upload screen still records a view when it loads.

The claims card is last on mobile, but we don't know who scrolled far enough to see it. If demand and tracking are comparable, I'd test moving it to the top for customers with an outstanding request for evidence. I'd keep the label and form unchanged so that only the position varies.

I'd randomly assign eligible policyholders to the current or revised order, keeping their assignment consistent across visits. The main measure would be the share who submit evidence within seven days of assignment. I'd also check document downloads and support contacts. This needs policyholder and claims data that the website events alone don't provide.

Before the test, I'd agree with the claims team on the smallest improvement worth rolling out and size the test accordingly. I'd base the decision on timely uploads and the impact on other tasks rather than on the overall site rate.
