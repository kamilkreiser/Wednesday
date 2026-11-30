# FOR RECORDS: gate B2307 (G1), OXPd onboarding v1 (lane N4, plan r2 L7 in part), and its one landing

For the records pass. Covers ONE commit landing as ONE squash: kit B2294, seat X135, gate B2307 (round 1 of 2 of lane
N4; no earlier round). Every number here was measured by gate B2307 (Opus, read-only, re-commissioned by Tuesday s347
after the s346 reader rotated unwritten; scratch `fleet/state/s347/d2307/`) unless marked RELAYED. Verdict: see
`VERDICT.md` (first line).

## What lands (one squash, head-pinned to 4f7e5734)

- Branch `b2294/x135-onboarding-v1` at `4f7e573423809e641b0b901df5f8917eeecad628`, one commit on `b9f496d9`; main
  moved to `fc6910ab` (PR 91, lane N5, Identity.Entra only) before the landing; the two touch disjoint folders and the
  expected merge tree is `67eab064d559cd1bcc0c0ee74186c3430bbe0003` (899 files, `git merge-tree`, no conflict).
- 11 files under `src/Datasec.Suite.Onboarding/` and `tests/Datasec.Suite.Onboarding.Tests/`: 10 added, 1 modified
  (`AssemblyMarker.cs`, its one summary line); 1464 insertions, 1 deletion. 15 public types, exactly the kit's.
- No project, lock, props, solution, `global.json`, `NuGet.config`, workflow or build file changes (checks_n4.py check
  2: 10 of 10 byte-equal, against b9f496d9 and against the new main's tree). The Onboarding project still references
  nothing; the module's usings are `System...` and its own namespace only.

## What is built (RELAYED from kit B2294's FOR RECORDS; checked by this gate against the code)

- Onboarding v1 (plan r2 L7 in part; lane N4 of plan B2258; WP2.2 in part): the OXPd 1.x onboarding engine over its
  own device port `IOxpd1OnboardingDevice`, against a fake: the three listings (CA store, sign-in agent records,
  top-level buttons) read whole first and the run refused on an unreadable one or another agent's record (02 section
  8.3 step 2a, the agent half); the CA, the sign-in agent and the buttons written in that order only when absent, a
  dry run unless asked, a stop at the first write that is not `Yes`; a manifest of every item; a read back; an undo of
  exactly what was written or may have been, in reverse order, with a read back (02 section 8.5, the 1.x half).
- Cells B01 to B15 and U01 to U08 (23 cells, 46 cases; the Onboarding executable `Total: 47`); eighteen mutants, each
  MATCH with its frozen red cells (the seat's run, read by this gate per mutant log).
- Nothing is bound to a device; nothing here ran against a device; how a device answers each call is UNMEASURED.

## The lessons it carries (owed items; RELAYED, no item ticked by this lane: they are the lab tool's)

- Item 94: a listed item is never written (`PresentBefore`), so an undo never removes what was there before.
- Item 98: `NothingToUndo` is said only from a manifest with no `Written` or `MayBeWritten` row, and makes no call.
- Item 99: a listing that cannot be read whole (not answered, one entry of another form, a throw) fails CLOSED.

## What is not built (later lanes; RELAYED from the kit)

- The binding of `IOxpd1OnboardingDevice` to the OXPd 1.x client (`Oxpd1Writer`'s import, register and read calls).
- Step 1 (probe, model and firmware check); step 2a's accessory and sign-in-method reads and "warn by admin choice";
  step 3's trusted-sites merge; step 5 (the accessory register, which needs a writer row in `Adapters.Oxpd1`); steps 7
  and 8; drift repair; a stored manifest; OXPd 2 onboarding (WP1.11); batch jobs; the admin API.
- "Nothing else uses it" before a CA remove is not checked (02:851's second half; a README limit).

## Checked by the gate (see VERDICT.md for the commands and controls)

- The 11 files read whole at the head; THE RULES O1 to O8 and U1 to U4 traced to lines of `Oxpd1Onboarder.cs`.
- The 18 mutant rows against their frozen properties: each OLD once in its head file, each NEW breaks that property,
  each red set holds its frozen cells (rows file sha256 456588d5...ad7d5b, unchanged).
- checks_n4.py 12 of 12 (controls fired); words.py clean over the 1464 added lines and the message; gitleaks over the
  commit no leaks (planted control rc 1).
- The branch's push run re-read: `HOSTED 4f7e5734...: PASS` at 3520 / 899 / 32 / 33 (control 3521 FAIL 4).
- A randomised-fake probe in the gate's scratch clone of the expected merge tree (see VERDICT.md ask 5).

## For the binding lane (RELAYED from the kit, with the gate's notes)

- Map each item to the landed writer's call (`ImportCaCertificate` / `RemoveCaCertificate`, `RegisterSignInAgent` /
  `UnregisterSignInAgent`, `RegisterTopLevelButton` / `UnregisterTopLevelButton`) with `Execute` set, each listing to
  `ReadCaStoreAsync`, the agent records read and `ReadTopLevelButtonsAsync`, answering `Unreadable()` on any outcome but
  `Answered`; map `Oxpd1Applied` to `DeviceApplied` one to one; never throw.
- The gate's notes for that lane: the engine's agent and button listing form is whatever `Guid.TryParseExact(entry,
  "D")` reads (VERDICT n2 states what it reads around the UUID); the binding should hand the device's ids through
  unchanged. No cell drives a cancellation between calls or a remove that throws; the binding lane's cells are the
  place to add them (VERDICT n1; and m2 for a stopped undo).

Nothing here ran against a device or a tenant, and no person was signed in.
