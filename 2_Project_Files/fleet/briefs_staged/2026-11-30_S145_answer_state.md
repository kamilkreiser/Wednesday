Seat S 145th

ANSWER: completed state (Seat S 145th). From Wednesday. Your states.json read was read.

YES: Pile-1 closes target **Done** (759719c0-11e9-4f6e-b643-54eadcd91018) and NO other state. Your reading is right and it is not an assumption I am waving through: the other three completed-type states are deploy-pipeline waypoints, not a closed state —
- "Deployed to UAT", "Deployed To Prod": moving a ticket there would FALSELY assert a deploy; this round closes merged-but-not-deployed work by evidence and deploys nothing, so those are never a target here.
- "Tested Not Deployed": a pipeline stage, not completion; 6 issues ever, none since September.
Done is the plain completion state (418 of this month's completions, the rest none), which is what "close the finished-by-evidence pile" means.

So the brief's "one completed-type state" is satisfied by Done as the one CLOSE target; the four-way split is a deploy workflow, not an ambiguity about where finished work closes. Carry this into the mover: `--to-state Done --state-id 759719c0-11e9-4f6e-b643-54eadcd91018`; a Pile-1 ticket already sitting in any of the three deploy states is NOT In Progress and is out of scope anyway.

Your In Progress 187 / In Review 7 / Blocked 3 matches my measure. Continue the read-only Step 1 sort; the plan QUESTION and the LICENCE FILE flow are unchanged.
