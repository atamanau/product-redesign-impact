# After the pilot: the next test and a release check

The [findings](findings.md#what-would-change-the-rollout-decision) recommend holding the rollout until Claims can say whether demand for uploads changed. This page covers what I'd do after that.

## The test I'd run on mobile

The claims card is last on mobile, but we don't know who scrolled far enough to see it. If demand and tracking are comparable, I'd test moving it to the top for customers with an outstanding request for evidence. I'd keep the label and form unchanged so that only the position varies.

I'd randomly assign eligible policyholders to the current or revised order, keeping their assignment consistent across visits. The main measure would be the share who submit evidence within seven days of assignment. I'd also check document downloads and support contacts. This needs policyholder and claims data that the website events alone don't provide.

Before the test, I'd agree with the claims team on the smallest improvement worth rolling out and size the test accordingly. I'd base the decision on timely uploads and the impact on other tasks rather than on the overall site rate.

## A release check I'd reuse

**Before launch**, the product owner and the owner of each critical journey should agree on what counts as success and how much deterioration would stop the rollout. For claims, that means specifying who owes evidence and when it's due. A site-wide completion target can't answer that question.

**At launch**, Analytics should check that the same action produces the same event on both layouts, including mobile and direct links. If an event changes meaning, mark the break in the series rather than treating it as a change in customer behaviour.

**At the rollout review**, show the overall result alongside each critical journey and device. Record the decision, who will follow up and what would reopen it. In this pilot, the missing evidence is the submission rate among policyholders with an outstanding request. The acceptable loss wasn't defined before the pilot, so I wouldn't invent a threshold after seeing the results.
