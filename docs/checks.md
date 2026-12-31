# Checks on the regional comparison

The [findings](findings.md#how-convincing-is-the-comparison) report how far sampling alone could move each comparison. These checks look at the other risk: that the two regions would have moved apart without the redesign.

## Was the gap between regions stable before the release?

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

## Other explanations

| Check | Result | Interpretation |
| --- | --- | --- |
| Drop one calendar week at a time from both regions | +1.37 to +1.68 points | The positive comparison doesn't depend on one week. This range isn't a confidence interval. |
| Apply the same pre-release device mix to both regions and periods | +1.78 points | A changing mobile share doesn't explain the positive comparison. |
| Compare direct visits to forms, bypassing the homepage | +0.33 points | Completion on these visits fell by 1.05 points in the North and 1.38 in the South. The South's dip on the homepage wasn't unique to that region. These visitors may have different intentions, so I wouldn't subtract this from the main result. |

What the checks can't rule out is a one-off change in one region during the release week, such as a change in claims demand in the North. That needs data from outside the website, which is why the follow-up starts with Claims.

## Did visitors start more tasks or loop less?

The share of visits with a task start fell slightly in the North but fell further in the South. The difference between the changes was +0.81 points. The share of visits that looped back to the homepage changed by -0.58 points relative to the South. This includes visits where nobody started a task.
