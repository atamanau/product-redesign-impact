# Did the new homepage make self-service easier?

A motor insurer replaced a long list of links on its customer account homepage with four task cards. Customers in the North saw the new homepage first. The South kept the original list. The product owner needs to decide whether to roll out the cards, change the design or revert to the list.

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

On desktop the four cards fit in a two-by-two grid. On mobile they appeared in a single column in the order shown above. That made the document shortcut easy to spot, but a customer looking for the claims link might have to scroll. The event data shows whether someone reached the upload screen, not whether they saw the card.

## How to compare the designs

Two clicks might be enough to download a policy document. They might also take someone to the wrong page and back. I'd start with the share of homepage visits that ended with a completed task.

The comparison covers eight weeks before and eight weeks after the release, excluding the deployment week. I compared the change in completion in the North with the change in the South, then looked at individual tasks, devices and the effort it took to get started.

Visits that start directly on a form bypass the homepage. They don't belong in the main comparison, but they can help identify changes elsewhere in the portal.

- [Measurement rules](docs/measurement.md): eligible visits, event definitions and checks on the regional comparison.
- [SQL investigation](analysis/redesign.sql): follow each visit from its first page to a confirmed completion and compare the two regions.
- [Reproduce the analysis](docs/setup.md): generate the events and run the same queries locally. All six SQL result sets matched between Databricks SQL and DuckDB.
- [Simulation notes](docs/simulation.md): how the fictional journeys were constructed. Read these last if you want to investigate the events independently.

## About this case study

This case study is inspired by a homepage release I evaluated in my professional work. The insurer, events and phased rollout are fictional. I used AI assistance to build the simulation, run the analysis and draft the documentation. No employer code or customer records are included.
