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

Among visitors who started a task, the mean number of clicks in the North fell from 1.72 to 1.21 and the median time fell by four seconds. Both measures barely changed in the South. These figures exclude everyone who couldn't find their task. They can also improve if a larger share of starts are for quick tasks.

## How convincing is the comparison?

![Weekly completion rates in both regions. The North trailed the South just before deployment, and the South dipped in October.](../figures/weekly.png)

The comparison rests on one assumption: without the cards, the North would have followed the South. Most of the +1.53 points comes from the South falling by 1.30. The North's own change was +0.23 points, and sampling alone could put it anywhere between -0.32 and +0.78. If the South's dip had a cause that never reached the North, there is no measurable improvement left.

| Comparison with the South | Difference | Range from sampling alone |
| --- | ---: | ---: |
| Completion rate, all homepage entries | +1.53 points | +0.73 to +2.33 |
| Completion rate on desktop | +4.92 points | +3.58 to +6.25 |
| Completion rate on mobile | -0.24 points | -1.25 to +0.76 |
| Mobile claim uploads per 1,000 entries | -18.5 | -24.2 to -12.8 |
| Mobile policy document downloads per 1,000 entries | +22.8 | +15.0 to +30.7 |

Each range is the estimate plus or minus 1.96 standard errors. It treats every visit as an independent draw and shows how far the figure would move if the same weeks were sampled again. It doesn't cover a change that affected one region around the release date. With one region per design, that is the larger risk, so I read these ranges as the least uncertainty there can be. They aren't confidence intervals for the effect of the cards.

Even on that generous basis, the overall mobile result can't be told apart from no change. The desktop gain and the mobile claims loss are several times larger than their sampling error. The claims result also depends much less on the comparison region. Completed uploads in the North fell by 19.5 per 1,000 mobile entries, while the South moved by 1.0.

I also checked whether the gap between the regions was stable before the release, whether device mix explained the result and whether it depended on the comparison window. The [checks](checks.md) found nothing that sampling noise couldn't explain. They can't rule out a one-off change in one region during the release week.

Taken together, the overall difference is probably positive and comes from desktop. I wouldn't quote +1.53 points as the effect of the cards.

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

## What would change the rollout decision?

The first question for Claims is whether fewer customers needed to submit evidence or whether fewer of those who needed to submit it found the form. The distinction changes what the release team should do.

| If the follow-up shows... | Proposed action |
| --- | --- |
| The upload screen stopped recording views reliably | Fix the measurement and repeat the comparison. Don't use the affected weeks to judge the layout. |
| More customers used direct links and timely submissions held up across all routes | Reconsider the rollout. Fewer homepage visits to the form wouldn't be a problem in itself. |
| Customers with open requests submitted evidence less often, with tracking intact | Keep the wider rollout on hold. Prioritise restoring access to claims, even if the overall completion rate improves. |

First I'd check whether the North had fewer open claims requiring evidence and whether customers received more direct links to the upload screen. The events show direct visits, but not how many links were sent. I'd also verify that the mobile upload screen still records a view when it loads.

If demand and tracking are comparable, I'd test moving the claims card to the top on mobile for customers with an outstanding request for evidence. The [follow-up plan](release-check.md) describes that test and what I'd agree with the journey owners before the next redesign.
