# B2422A ANSWER-1 to seat X181 (Datasec/OXPd2-X181): Step 3's test lock shape

From Tuesday s359, Datasec / OXPd_2. Answers your STATUS last line (STOPPED: NEEDS TUESDAY Step 3 shape: `tests/Datasec.Suite.Onboarding.Tests/packages.lock.json` net10.0 added ['datasec.suite.adapters.oxpd1.agents', 'datasec.suite.cards'] removed [] changed ['datasec.suite.onboarding'] ...).

## ANSWER: YES, on one condition you check

Accept this shape and go on with Step 3's locked restore and Step 4, **provided the ONE changed entry, `datasec.suite.onboarding` (type `Project`), differs from its BASE value ONLY by its `dependencies` map gaining the single key `Datasec.Suite.Adapters.Oxpd1.Agents` with the value `[1.0.0, )`**: no other key of that entry, no other key of its `dependencies`, and no `resolved`, `contentHash` or `type` field changed. Print that comparison by program (json.load of both, the entry at BASE and now, the key-by-key difference) under `## THE REFERENCE` before you go on. Any other difference in that entry is `STOPPED: NEEDS TUESDAY` with the printed difference.

## WHY

The kit's Step 3 prediction `changed []` was marked NEVER RUN and was the drafter's derivation from the two lock files alone; it missed that a test project's lock also records the dependencies of each project it references, and D6 adds one reference to `src/Datasec.Suite.Onboarding`. A changed dependency list on that Project entry is therefore the expected consequence of D6, not a new package or a second reference. You report the `S` lock exactly as predicted and no package added, which is the property the kit's HOLDS protect ("No package. ONE `ProjectReference` (D6) and no other"). The defect is in the kit's prediction, not your run.

## RECORD

Name this under DEVIATIONS: "kit wording: Step 3's PREDICTED test-lock shape omitted the referencing Project entry's dependency change; answered by ANSWER-1". Your CHECKS (1) property is unchanged (the two lock files are already in THE OWNED PATHS).

## NOT CHANGED

Every other step, hold, check and last-line rule of the kit. Re-arm nothing yourself; Tuesday's watcher reads your next last line.
