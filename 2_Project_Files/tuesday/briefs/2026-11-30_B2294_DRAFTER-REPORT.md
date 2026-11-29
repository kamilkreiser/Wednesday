STARTABLE: YES (if Stamp S4 answers Q1 and Q2 "a" in words; any other answer to either means a re-draft)

# B2294 drafter report: kit X135, OXPd lane N4 (onboarding v1, the library against fakes)

I am a read-only drafter (Opus) for Tuesday s345. Commission: `tuesday/briefs/2026-11-30_B2294-B2296_OXPD-N4-N5-N6-KITS_COMMISSION.md`, section N4 only.

Read whole before drafting:
- `DRAFTER_RULES.md` (lines 1 to 102).
- The shared commission of B2259 to B2261.
- The lane plan B2258.
- The form kit B2239 (325 lines).
- Kit B2261, the no-prototype form that landed as PR 86.
- The project's `CLAUDE.md` and CLARIFICATIONS C-125 to C-136.

Clocks, all printed by `date`:
- First read: `Mon 30 Nov 2026 07:14:05 AEDT`.
- GitHub reads: 07:14:49 to 07:29.
- The sidecar was written at 07:35:39 (its first line).
- I wrote this report after the 07:36:14 `date`.

Scratch: `fleet/state/s345/d2294/`.

## Outputs
- **Kit:** `tuesday/briefs/2026-11-30_B2294_SEAT-X135_oxpd2-n4-onboarding-v1.md`.
  - 99618 bytes, 273 lines.
  - sha256 `5a8d44bffa149ee233a649250dac43cda2a914e8fb3d7bd67d4b2f6b5f213689`.
  - 9 unfilled Stamp lines: S1 to S8 and `READ-WHOLE-BY-TUESDAY`.
- **Sidecar:** `...onboarding-v1.md.measured`, 200 claims.
  - `stamp_check.py <kit>` exits 0 (`200 claims, 200 measured, 0 not measured`).
  - About 36 lines say "0 in each". These are names the seat writes, placeholders, or PREDICTED and NEVER RUN outputs.
  - I patched 11 lines by hand with the run that measured each one: the 02 hash, `Oxpd1Writer.cs:451` and `:486`, `AssemblyMarker.cs:4`, the hosted control, the two prior-work greps and the README quote that spans two lines.
- **Seat tools:** `fleet/state/s345/d2294/seat-tools/`, nine files.
  - Byte-equal to kit B2261's tools (`cmp`, six of six): `clone.py`, `hosted3.py`, `run_step.py`, `words.py`, `mutants_c3.py` and `heavy.py`.
  - `heavy.py` is runner v3, `df9add82...`. It is equal to `fleet/state/s339/d2232/runner-v3/heavy.py` (`shasum`).
  - New for this lane:
    - `checks_n4.py`: twelve checks, each with a control.
    - `mutants_n4.suites.json`: one suite, 23 cells, no rows.
    - `commit-message.txt`: 402 bytes.

## BLUF
1. **What the kit builds.** The OXPd 1.x onboarding engine, as a pure library over its own two-method port `IOxpd1OnboardingDevice`.
   - It adds no reference, no package and no change to a project or lock file. Nothing can be written to a device in this commit, because nothing implements the port yet.
   - The rules are frozen as O1 to O8 and U1 to U4:
     - **Read whole first.** The three listings are read before any write. The run is refused on an unreadable listing or an entry of the wrong form (owed item 99's lesson), or on another agent's record (02:829, the agent half).
     - **Write only what is absent.** The CA, then the agent, then the buttons, each only when absent. A listed item, in any letter case, is never written (owed item 94).
     - **Dry run unless asked.**
     - **Stop at the first write that is not `Yes`.** A throw or a cancellation counts as `MayBeWritten`, and the result is returned with its manifest rather than thrown.
     - **Read back** after the writes.
   - **The undo** removes only rows that are `Written` or `MayBeWritten`, in reverse order, then reads back.
   - `NothingToUndo` is reported only when the manifest has no written row, and then with no port call at all (owed item 98).
2. **The cut (Q1, STOP-CLASS).**
   - Built: §8.3 steps 2a (the agent half), 3, 4, 6 and 9, and §8.5's 1.x undo.
   - Not built: step 1, the accessory and sign-in-method reads, the trusted-sites merge, step 5 (the landed writer has no accessory register: `RegisterOwnedAccessory` counts 0 in the Adapters README, with control `RegisterTopLevelButton` at 5), drift repair, a stored manifest, and the binding to the client.
3. **The form (Q2, STOP-CLASS).** This is kit B2261's no-prototype form (gate B2273 GO WITH FINDINGS; landed).
   - The seat writes the code to a frozen surface: 15 public types, frozen signatures, enums and constants.
   - The seat writes the 23 cells to the frozen table: 46 cases.
   - The seat writes the 18 mutant rows to frozen properties and red cells.
4. **The model.** `gen/model_n4.py` is a Python model of the rules, the cells and the mutants. It printed `cells 23 of 23 green, mutants 18 of 18 red as frozen`. The kit lists each mutant's model reds as the "at least".
5. **PREDICTED numbers (NEVER RUN):**
   - Onboarding executable `Total: 47` (1 landed + 46).
   - Whole solution `total: 3454` (3408 + 46).
   - `RULES: clean (893 files)` (883 + 10).
   - About 52 heavy jobs.

## Facts re-measured (instrument; control)
- **Main:** `ca735b72b52112065bf39007f09b6273991de23e`, tree `dd1a338a`, parent `21bf8ff8`.
  - One open pull request, 89 (head `338f49e8`). Its compare lists 21 files, none under the two folders (`gen/pr89-files.txt`).
  - `matching-refs/heads/b2294` returns 0 rows (control: main 1).
  - `contents` lengths at main: Onboarding 3, Onboarding.Tests 3 (control: OneDrive 10).
  - private and push are both true.
- **BASE's push run:** `hosted3.py` printed PASS at `--total 3408 --rules 883 --guard-linux 30 --guard-windows 31`, with unit floor 117/117. Its control `--total 3409` printed `FAIL 4`, rc 1.
- **Tarball:** 883 files. Committed into the scratch `sim` repository, its tree equals the origin's `dd1a338a`.
- **Six folder files** hashed (kit FACTS 3).
- **No other project references Onboarding.** The Server project file counts 0 for `onboarding` (control `graph` 1). Only the test project references Onboarding (`grep -rn` over every `.csproj`).
- **Writer anchors** printed by `awk`:
  - `Oxpd1Writer.cs:15`, `:49`, `:203`, `:229` (lower-case hex), `:451` (`Holds`) and `:486` (`Lists`).
  - 02 lines 365, 823 to 852 and 636; 03 line 295.
  - BACKLOG lines 691, 724 and 732.
- **BACKLOG:** no owed item names my paths. `Datasec.Suite.Onboarding` counts 0 over BACKLOG.md (control `Datasec.Suite.Mailflow` 7). Item 207 names "the onboarding calls that register the accessory": that is FOR RECORDS, not this cut.
- **Checker runs** (`checks_n4.py`):
  - BASE index: 4 of 12, every control FIRED.
  - Stub tree: 12 of 12.
  - Planted variant: 7 of 12 (checks 4, 5, 6, 7 and 11 FAIL).
- **Other tools:**
  - `words.py --control` fired 13 of 13. It printed clean over the stub's 306 added lines and the commit message.
  - `mutants_c3.py --list` printed `0 mutants, 1 suites, 23 cells`. The bad-row control was `LIST REFUSED`, rc 1.
  - `repo_rules.py` (without `--source-documents`) over the stub tree printed `RULES: clean (893 files)` and the R5 note.
  - gitleaks 8.30.1: the planted control returned rc 1; the tools folder returned rc 0.
- **State at 07:19:**
  - Load `20.89 11.99 8.62`; 807 GiB free.
  - `heavy-slots` is `2\n`. Slot 1 is held by X134 (whole-test, pid 72726).
  - The only OXPd pane is `Datasec/OXPd2-X134` (%770). The lane folder is absent.
  - X135 appears only in the commission among the 285 briefs of 29 and 30 November, and in 0 of the 398 project Briefs file names (underscore-aware scan; its control fired).
- **Port block:** none.

## D-decisions (Tuesday's defaults as coordinator)
D1 own port, no reference · D2 keys · D3 a listing is read whole or not at all · D4 matching (a match in any letter case counts; a matched item is never written) · D5 one stack (exactly one agent; any other agent refuses the run) · D6 write order CA, agent, buttons · D7 dry run unless asked · D8 internal manifest and undo of written rows only · D9 stop at the first write that is not `Yes`, and never rethrow after a write · D10 bounds 1 / 1 / 8.

## Q-questions for Tuesday (each with its default)
- **Q1 (STOP-CLASS): the cut and the port.** Default **a**: the engine over its own port, against a fake, one seat. Alternatives:
  - **b**: also bind it to `Oxpd1Writer` here. This adds a reference, changes the lock files and needs a re-draft.
  - **c**: add the accessory as a port kind with no writer behind it.
- **Q2 (STOP-CLASS): the kit's form.** Default **a**: no prototype, as in B2261. Alternative **b**: a re-draft with a prototype.
- Q3: fail closed on the first unusable listing.
- Q4: refuse only; no "warn by admin choice".
- Q5: the manifest is internal and not stored.
- Q6: bounds 1 / 1 / 8.
- Q7: one G1 gate, round 1 of 2; Opus; 300 / 270; pane X135.
- Q8: names; runner v3; BASE = S2 exactly, with the rebase rule covering PR 89 and X134 if they land first.

## The rebase rule (how this kit differs from B2261's)
- A `main` that changed `.github/**` or `build/**` does NOT stop the seat. X134 adds `timeout-minutes` lines and fingerprints to those paths. After a rebase the seat re-reads the CI predicates and stops only if one moved beyond a `timeout-minutes` line.
- After a rebase, the seat reads `--unit` and `--floor` from the new main's hosted rules job.
- The two owned folders, the slnx, the props, `global.json` and `NuGet.config` still STOP the rebase.

## Chain inputs
Every step's inputs exist at BASE or come from an earlier step. The table is printed in the kit's CHAIN INPUTS: steps 0 to 7, the same shape as B2261.

## UNMEASURED (named in the kit)
- Every device behaviour: how a device answers each call, a button that shows late, the exported CA form, the button limit.
- Two runs at once on one device.
- Whether gitleaks reads the 64-`c` synthetic CA key as a secret. If it does, the kit makes that a STOP.
- Every compile, test total and mutant result in C#. These are PREDICTED or NEVER RUN; only the Python model ran.

## Outside-the-fences disclosure
- **Writes:** only the kit, its sidecar, this report, and files under `fleet/state/s345/d2294/`: the tarball, its extract, the `sim` and `sim2` scratch repositories, `gen/`, `seat-tools/` and `_quarantine/leakctl`.
  - `sim` and `sim2` are scratch repositories built from the tarball. Their `init`, `add` and `commit` ran there only, with an `example.test` identity passed by `-c`.
  - The gitleaks control token was moved to the scratch `_quarantine`, not deleted. No file was deleted.
- **GitHub:** `gh api -X GET` only, under the project `GH_CONFIG_DIR`, plus `hosted3.py` (GET only).
- **Not done:** no dotnet, test, bicep or az; no lock; nothing written in the project folder; no Jira, cards or mail; nothing sent to any device, tenant or host.
- **Not opened:**
  - `Source_Documents/`, the NAS library, and the contents of `4_Credentials/` (I only pointed `GH_CONFIG_DIR` at it).
  - Any WEDNESDAY or FRIDAY tree, `fleet/briefs_staged/`, the scoreboard and the ledger.
- **Read-only reads of the project:**
  - `CLAUDE.md` whole, C-125 to C-136 whole, and BACKLOG by `grep` and `awk`.
  - 02 and 03 at the lines cited.
  - `.tools/heavy-slots` (`od -c`) and slot 1's `owner.txt` (`cat`).
- **Two scripts I ran myself:**
  - A slow `os.walk` census was stopped by TaskStop. A narrower scan replaced it.
  - One `git init` was refused by a hook because my path was an unexpanded variable. I re-ran it with the literal scratch path, inside Tuesday's tree.
