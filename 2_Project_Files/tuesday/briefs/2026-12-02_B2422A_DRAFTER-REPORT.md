STARTABLE: YES

# B2422A drafter report: lane A, seat X181, OXPd lane OL2 (the onboarding caller, shape S-a)

Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-02_B2422A_SEAT-X181_oxpd2-onboarding-credentialed-runner.md` (231 lines; sidecar `.measured` beside it: `stamp_check.py` printed `106 claims, 106 measured, 0 not measured`, rc 0; slot lines 9). Clocks by `date`: first `Wed  2 Dec 2026 07:17:39 AEDT`, measurements `07:28:25`, last before this report `07:29:18 AEDT`. Scratch `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s358/d2422A/` (`clone/` at main, `tree_fdba.txt`, `disjoint.py` and `disjoint_out.txt`, `meas.out`, `fill.py`, `seat-tools/`).

## BLUF
- **OL2 is still owed at the current main `fdba40d7` (PR 121). Nothing is already fixed.** `CredentialedOnboarding` appears nowhere under `src` or `tests` (`git grep` rc 1; control `QB20_` found). The Onboarding csproj does not reference the Agents project. Owed 245 still reads `[ ]` at `BACKLOG.md:1846`. No Onboarding path has changed since `89d64c9`.
- **The kit's shape:** one internal type, `Oxpd1CredentialedOnboarding`, plus two internal records and an internal enum, in one new file. The flow is dry run, then `Issue` (only when the plan is `Planned`, the agent is not listed, and execute is set), then an agent copy carrying the issued network credential, then one executed run, then settle. The credential is kept on `Written` or `MayBeWritten` and forgotten otherwise, and also forgotten on any exception after the issue. The undo forgets it once the agent's remove went through. The names and cell assertions are frozen; the seat writes the C# (X176's form, not X180's frozen-files form).
- **Cost:** 6 paths. Two are new: the product file and `CredentialedOnboardingTests.cs`. Four are modified: the csproj gains one `ProjectReference` to Agents, the two Onboarding lock files change through one unlocked restore, and the README changes. The kit has 18 cells (QC01 to QC09) and 7 mutants. Opus, ONE G1 gate.
- **Coupling:** X179's K13 pins `Oxpd1CallbackCredentials.cs` `:16`, `:51` and `:99` (count 1 each at `fdba40d7`). This lane changes no Agents or Oxpd1-adapter line, and CHECKS 3 enforces that.

## ALREADY FIXED
None.

## Facts re-measured (instrument)
- **Origin:** `gh api -X GET` returned `fdba40d7811ac911dcfb7a8e3bc0e65a2b1a5896` (1 parent) and 0 open PRs. `matching-refs/heads/b2422` returned 0 (control `heads/b2` returned 82). The repo reads `[private, push] = [true, true]`.
- **BASE hosted numbers:** RELAYED from Tuesday's `main_fdba40d7/hosted3.out`, `job-linux.a3.log` and `job-windows.log`. The drafter re-counted them with `grep -c -F`:
  - total 3978 on both legs;
  - succeeded 3974 / 3957, skipped 4 / 21;
  - GUARD 40 / 41, RULES 974, unit 121.
  - Linux was green only on attempt 3, so S2 must say which attempt was green; the kit does not re-run `hosted3` on BASE.
- **Head numbers (PREDICTED):** total 3996, rules 976, guards unchanged. The guards stay the same because the Server does not reference Onboarding: only the slnx `:19` and the test csproj `:8` name it.
- **Onboarding.Tests census:** 26 `[Fact]`, 18 `[Theory]` and 69 `[InlineData(`, so 95 cases, with 0 `MemberData`. That equals X172's STATUS `Total: 95`. The head is PREDICTED at 113.
- **Lock files:**
  - The Agents lock holds only `datasec.suite.cards` (Project), and the Cards lock is empty.
  - So the PREDICTED Onboarding lock change is two `Project` entries in each file, with no package.
- **Partition:** `disjoint.py` over 974 files printed OL2 20, X178 32, X179 20, X180 42, `overlaps total: 0`. The controls fired: the planted Onboarding file counted 1, and `Oxpd1CallbackCredentials.cs` counted 1 for X179 and 0 for OL2.
- **`Oxpd1SignInAgent`:** 10 public properties (`Oxpd1Writer.cs:126` to `:224`). QC06 pins that census for `WithCredential`.
- **Toolchain and state:** dotnet `10.0.404`; `heavy-slots` `2\n`.
- **Tools:** `seat-tools/` holds 5 tools copied with `cp -n` from `d2420C/seat-tools`, and their sha256 equal kit X180's. `heavy.py` is Tuesday's to place (S8).
- **Seat id:** `ls briefs | grep -c -i X181` printed 0 (control X180 printed 3). `.tools/` holds 0 names with x181.

## Chain inputs
| Step | Inputs | From |
|---|---|---|
| 0 | kit, S1-S8 | Tuesday's stamp |
| 1 | `<src>`, `heavy.py` (S8), origin, S2 | drafter scratch; Tuesday; GitHub |
| 2 | BASE files | Step 1 clone |
| 3 | csproj line; restored BASE | Step 1 |
| 4 | the reference and its locks; THE DECISIONS | Step 3; kit |
| 5 | compiled tree; `mutants_x181.json` (written in Step 4) | Step 4 |
| 6 | green tree | Step 5 |
| 7 | staged tree, `words.py`, message file | Steps 6, 1 |
| 8 | commit, `origin/main`, `hosted3.py` | Steps 7, 1 |

## D-decisions (the drafter's)
- **D-a: seat-written code with frozen names, cells and mutants**, not frozen files. The work is a new type of about 150 lines plus a test file of about 18 cases. Freezing it uncompiled would risk the compile stops recorded for X170 and X171, so Compile FIRST makes a compile error in a mutant a STOP.
- **D-b: `internal`, not public.** The existing sole `InternalsVisibleTo` to the test project makes the type unreachable at compile time. That is stronger than a census, and QC09 and `mPublicRunner` pin it.
- **D-c: dry run before issue.** `Issue` replaces any stored hash at once (`:79`). Issuing for an agent the device already lists would break that agent's live credential, so a listed agent is refused.
- **D-d: a seam constructor taking `Func<catalogue, IOxpd1OnboardingDevice>`.** The landed fake can then script every state. QC01 runs end to end on the landed stub.
- **D-e: no red-first run at BASE,** because the type is absent there. The red proof is the 7 mutants.

## Q-questions for Tuesday (defaults in the kit)
- **Q-A0 (must be answered, a REFUSE item):** F5 says "whichever lane first gives it a real host, issued credential or lab flag needs his word". Read literally, "issued credential" could cover this lane. The default follows Tuesday's reading in B2413 §3: a credential issued in cells to a stub is outside that phrase. The alternative is a card to Kam before launch.
- **Q-A1:** internal shape.
- **Q-A2:** refuse a listed agent rather than rotate its credential.
- **Q-A3:** the keep/forget rule.
- **Q-A4:** the undo forgets in this lane.
- **Q-A5:** no BACKLOG tick; a records seat narrows 245.
- **Q5:** Opus, G1, round 1 of 2.
- **Q6:** names, with READY at Step 0 + 240.

## UNMEASURED / NOT RUN
- No C# exists. Nothing was compiled, built or tested, no mutant ran, and the `--list` count is unrun. Every test and hosted number is PREDICTED. The lock-file diff is PREDICTED from the two lock files that were read.
- Whether the unlocked restore of the test csproj alone rewrites exactly the two lock files is UNMEASURED. The kit makes any other shape a STOP.
- Whether the stub's register body parses as the cell expects is DERIVED only, from `Oxpd1Writer.cs:948` to `:950` and the landed QB cells that read `register.Body`.
- No port scan was needed: the stub binds `127.0.0.1:0`.

## Outside-the-fences disclosure
- **GitHub:** `gh api -X GET` only, under OXPd's `GH_CONFIG_DIR`. One HTTPS `git clone` into scratch used `gh auth git-credential`.
- **Project files:** read `BACKLOG.md`, `CLAUDE.md`, `CLARIFICATIONS.md` (C-84 lines) and X172's STATUS by path, with no recursive search under the project. `git grep` ran inside the scratch clone only.
- **Not opened:** `Source_Documents/`, `3_Access_Keys/`, and `4_Credentials/` beyond `GH_CONFIG_DIR`.
- **Writes:** the kit, its sidecar and this report; everything else stayed in scratch. No Jira, mail, board or ref write.
- **Hooks:** two Bash calls were refused by hooks (a `====` separator and an unquoted `$G`). Each was re-issued, and nothing ran from the refused calls.
