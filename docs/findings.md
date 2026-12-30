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

The comparison rests on one assumption: without the cards, the North would have followed the South. Most of the +1.53 points comes from the South falling by 1.30. The North's own change was +0.23 points, and sampling alone could put it anywhere between -0.32 and +0.78. If the South's dip had a cause that never reached the North, there is no measurable improvement left.

### How much could chance explain?

| Comparison with the South | Difference | Range from sampling alone |
| --- | ---: | ---: |
| Completion rate, all homepage entries | +1.53 points | +0.73 to +2.33 |
| Completion rate on desktop | +4.92 points | +3.58 to +6.25 |
| Completion rate on mobile | -0.24 points | -1.25 to +0.76 |
| Mobile claim uploads per 1,000 entries | -18.5 | -24.2 to -12.8 |
| Mobile policy document downloads per 1,000 entries | +22.8 | +15.0 to +30.7 |

Each range is the estimate plus or minus 1.96 standard errors. It treats every visit as an independent draw and shows how far the figure would move if the same weeks were sampled again. It doesn't cover a change that affected one region around the release date. With one region per design, that is the larger risk, so I read these ranges as the least uncertainty there can be. They aren't confidence intervals for the effect of the cards.

Even on that generous basis, the overall mobile result can't be told apart from no change. The desktop gain and the mobile claims loss are several times larger than their sampling error. The claims result also depends much less on the comparison region. Completed uploads in the North fell by 19.5 per 1,000 mobile entries, while the South moved by 1.0.

### Was the gap between regions stable before the release?

![North minus South completion rate for each week. The gap averaged -0.57 points before the release and +0.95 after, with weekly values spread around both averages.](../figures/gap.png)

I pretended the release had happened earlier and repeated the comparison at every possible date within the eight pre-release weeks. Neither region had the cards, so none of these differences can come from the design.

| Weeks on each side | Placebo comparisons | Differences | Standard error of each |
| --- | ---: | ---: | ---: |
| 2 | 5 | -1.36 to +0.32 points | 0.82 |
| 3 | 3 | -1.15 to -0.12 points | 0.67 |
| 4 | 1 | -0.62 points | 0.58 |

All nine are within two standard errors of zero, so sampling noise is enough to explain them. They share weeks, which means they aren't nine independent tests. Seven were negative, and the North trailed the South in each of the last three weeks before the release. I can't tell whether that was noise or the start of a real decline. If it was noise, part of the +1.53 points is the North returning to its usual level. If the decline was real and would have continued, the comparison understates what the cards did.

The gap also didn't swing more from week to week than sampling would produce. Its standard deviation was 0.80 points before the release and 0.76 after, against 0.82 expected from the number of visits. Eight weeks from two regions can't confirm that the regions always move together, though.

The comparison stayed positive when I shortened the window around the release: +2.35 points with two weeks on each side, +1.43 with four and +1.62 with six. The two-week figure has a standard error of 0.82 points, twice that of the full window. I wouldn't read it as an early effect that faded.

### Other explanations

| Check | Result | Interpretation |
| --- | --- | --- |
| Drop one calendar week at a time from both regions | +1.37 to +1.68 points | The positive comparison doesn't depend on one week. This range isn't a confidence interval. |
| Apply the same pre-release device mix to both regions and periods | +1.78 points | A changing mobile share doesn't explain the positive comparison. |
| Compare direct visits to forms, bypassing the homepage | +0.33 points | Completion on these visits fell by 1.05 points in the North and 1.38 in the South. The South's dip on the homepage wasn't unique to that region. These visitors may have different intentions, so I wouldn't subtract this from the main result. |

Taken together, the overall difference is probably positive and comes from desktop. I wouldn't quote +1.53 points as the effect of the cards. What the checks can't rule out is a one-off change in one region during the release week, such as a change in claims demand in the North. That needs data from outside the website, which is why the follow-up below starts with Claims.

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

### What I'd test next

First I'd check whether the North had fewer open claims requiring evidence and whether customers received more direct links to the upload screen. The events show direct visits, but not how many links were sent. I'd also verify that the mobile upload screen still records a view when it loads.

The claims card is last on mobile, but we don't know who scrolled far enough to see it. If demand and tracking are comparable, I'd test moving it to the top for customers with an outstanding request for evidence. I'd keep the label and form unchanged so that only the position varies.

I'd randomly assign eligible policyholders to the current or revised order, keeping their assignment consistent across visits. The main measure would be the share who submit evidence within seven days of assignment. I'd also check document downloads and support contacts. This needs policyholder and claims data that the website events alone don't provide.

Before the test, I'd agree with the claims team on the smallest improvement worth rolling out and size the test accordingly. I'd base the decision on timely uploads and the impact on other tasks rather than on the overall site rate.

## A release check I'd reuse

**Before launch**, the product owner and the owner of each critical journey should agree on what counts as success and how much deterioration would stop the rollout. For claims, that means specifying who owes evidence and when it's due. A site-wide completion target can't answer that question.

**At launch**, Analytics should check that the same action produces the same event on both layouts, including mobile and direct links. If an event changes meaning, mark the break in the series rather than treating it as a change in customer behaviour.

**At the rollout review**, show the overall result alongside each critical journey and device. Record the decision, who will follow up and what would reopen it. In this pilot, the missing evidence is the submission rate among policyholders with an outstanding request. The acceptable loss wasn't defined before the pilot, so I wouldn't invent a threshold after seeing the results.
