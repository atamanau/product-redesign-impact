# How the sample was generated

The generator creates visits for 17 weeks in two regions using a fixed random seed. The middle week contains a partial rollout in the North. Both versions are present in that region during the week, which is why the analysis leaves it out.

Each visit has a device and a possible task. Some visits start directly on a form. Others start on the homepage and can end there, go back to the homepage, reach a task screen, start a task or finish it. The output only contains observed events. A visitor's unobserved intention isn't available to the analyst.

The cards change the probability of reaching a task screen and how often visitors take a detour. A document is easier to find, but some other actions are less prominent on a phone. Once someone reaches a form, the probabilities of starting and finishing it don't depend on the homepage version. The number and mix of people who get that far can still change.

The mobile share and the probability of starting a task after viewing it change in both regions. Weekly fluctuations in form starts are shared. This gives a reason to compare regions rather than attribute every change in the North to the release. Direct entries bypass the homepage and share the same form behaviour.

All probabilities, dates and volumes are fictional. A visit represents at most one attempt. There are no persistent customer identifiers, cross-session completions, support interactions or independent measures of intent. The simulation doesn't prescribe the aggregate result or a decision threshold.
