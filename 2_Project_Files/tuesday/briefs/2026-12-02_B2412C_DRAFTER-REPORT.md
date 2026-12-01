STARTABLE: YES

# B2412 lane C DRAFTER REPORT: kit X175 (OXPd_2, Mailflow wording, gate B2395 F1)

Written 2026-12-02 by the read-only lane-C drafter (Opus) for Tuesday s357; `date` before the kit printed `Wed  2 Dec 2026 04:21:03 AEDT`, the last check ran at 04:24:58.
- Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-02_B2412C_SEAT-X175_oxpd2-mailflow-refusal-wording.md`, 289 lines, 9 Stamp slots (S1 to S8 and the last line).
- Sidecar `.measured`: 79 claims. `stamp_check.py <kit>` rc 0: `79 claims, 79 measured, 0 not measured`.
- Scratch: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s357/d2412C/` (seat-tools, rig, tarballs, census, partition, run logs).

## BLUF
- **Main moved while I drafted.** At 04:18:56, pull request 117 had merged and main was `ccaa11e2` (Server paths only; 9 files). Neither Mailflow file nor `GraphClient.cs` changed. The kit's BASE is `ccaa11e2`. The two blobs are equal at `a8a07d6a` and `ccaa11e2`, and equal to pull request 111's head bytes.
- **The lane is wording only.** It is one commit on `b2412/x175-mailflow-refusal-wording` that replaces two files whole:
  - `src/Datasec.Suite.Mailflow/MailComposer.cs`: 3 lines of its `///` comment;
  - `src/Datasec.Suite.Mailflow/README.md`: 3 lines become 4.
  
  Rig diff: `2 files changed, 7 insertions(+), 6 deletions(-)`. There is no code change, no cell and no mutant.
- **The wording.** Both texts take the gate's HOW wording verbatim: "every final status that is not a success and is not a 401, 429 or 503 is a refusal".
  - The comment adds a cref to `GraphFailure.HttpStatus`; the README names `HttpStatus`.
  - Both add "as is a 401 that stood".
  - The 500/502/504 clause and the "not settled" clause are kept word for word.
- **The commission's paraphrase is wrong on 401.** It says "401, 429 and 503 keep the draft", but a 401 does NOT keep it:
  - a 401 that stands ends `Unauthorized` (`GraphClient.cs:495`);
  - `IsRefusal` counts `Unauthorized` (`MailComposer.cs:128`);
  - cell C10's row 401 (`ComposeTests.cs:249`, `:253`) pins that the draft is deleted.
  
  Only 429 and 503 keep the draft (C17, `ComposeTests.cs:398`). That is why the kit adds the 401 clause (D1/Q2).
- **The red proof replaces mutants.** `x175_commentonly.py` checks two things: every changed `.cs` line is `///`, and the code lines are equal to BASE's.
  - On the rig it printed PASS.
  - Its controls fired: `CONTROL FIRED: 4 of 4` (two planted code edits, each failing both judgements), and `FAIL 1` when the diff holds no `.cs` file.
- **The gate is G2, per the commission.** Hosted predicted: every number equal to S2's.

## FACTS RE-MEASURED (instrument and control)
- **Origin (`gh api -X GET` under the project `GH_CONFIG_DIR`):**
  - main was `a8a07d6a` at 04:15:08 and `ccaa11e2` at 04:18:56;
  - pull request 117 is merged (merge commit `ccaa11e2`); open pull requests 0;
  - `matching-refs/heads/b2412` holds 0 refs; `.private` true, push true;
  - pull request 111 merged as `300c825a` with 4 files.
- **Partition.** `tools/partition.py` over the 972-blob tree of `ccaa11e2` (`partition_out.txt`), with lane C's folders from `pulls/111/files`:
  - overlap 0 with A (`pulls/112`), B (`pulls/113`), pull request 117 and the not-owned set;
  - 4 planted controls each counted 1; `overlaps total: 0`.
  - Note for Tuesday: `pulls/113/files` includes one `src/Datasec.Suite.Server/` path, so lane B's folder set by that list includes Server.
- **Census** (`tools/census.py`, `census_out.txt`).
  - Frame: 349 files under `tests/`, `build/` and `.github/`.
  - Hits: 0 for each of the 6 sentence fragments and for both file names. The one exception is `its draft is deleted`, which occurs only in `MailHygieneTests.cs:137`, a test's `///` summary.
  - 0 files read a README while naming Mailflow.
  - Controls: 6 of 6 fragments are found in the sources, and a planted reader line fires all three tests.
  - **So no cell is added.**
- **The imprecise sentence exists in exactly 2 files** (a case-insensitive search of the whole tree). The precise "and is not retried" form is already in `MailComposeException.cs:15`, `GraphFailure.cs:12` and `GraphClient.cs:57`.
- **Rules job.** `repo_rules.py` reads every tracked file. The frozen files hold 0 non-ASCII bytes, and `words.py` printed `WORDS: clean (4 files)`. The B-number and seat-id scan (underscore-aware) printed 0 and 0, control 2.
- **Lane tool.**
  - `x175_lane.py` differs from X172's `x172_lane.py` only in docstring and MANIFEST (`diff` hunks shown in the kit).
  - On the rig: `--self` 2 of 2; dry-run, apply and check PASS; check-range PASS.
  - Controls: FAIL 2 before the apply, REFUSED 3 on a second apply, FAIL 2 for check-range BASE..BASE.
- **Machine:** dotnet `10.0.404`; load1 1.44; `heavy-slots` `2\n`; 747 GiB free; 0 OXPd tmux windows live.

## D-DECISIONS
- **D1:** the HOW wording verbatim, plus "as is a 401 that stood".
- **D2:** no cell and no mutant (by the census); the comment-only proof stands in.
- **D3:** frozen whole files.
- **D4:** a lane of its own.

## Q-QUESTIONS FOR TUESDAY (defaults in the kit)
- **Q1:** Opus, G2, round 1 of 2.
- **Q2:** the wording. The alternatives are the HOW wording alone (which can be read as a 401 keeping its draft) or the commission's words (wrong as built).
- **Q3:** no cell.
- **Q4, the ride-along question.** The lane is under a dozen lines (7 inserted, 6 removed), so per the commission it MAY ride inside lane A's or B's kit as a separate commit.
  - My default is a standalone X175, because this kit is ready and disjoint, and riding needs an addendum to another drafter's kit.
  - Riding would save one clone, one build chain and one hosted run.
  - Tuesday decides.
- **Q5:** red rule. Both classes are named by signature:
  - 247 is recorded;
  - 204 is recorded and reported as NEWS, not a STOP on its own;
  - any Mailflow.Tests red, and any hosted red, is a STOP.
- **Q6:** names and window. READY at Step 0 + 150; push by Step 0 + 120.

## UNMEASURED / NOT RUN
- **No build was run, so the compile of the new cref is unverified.** `GraphFailure.HttpStatus` exists (`GraphClient.cs:523`), and `TreatWarningsAsErrors` is true (`Directory.Build.props:6`). The seat's Step 3 build proves it; a compile error is a STOP.
- **The Mailflow.Tests local `Total:` is unmeasured.** It is equal at BASE and at the head by construction.
- **BASE `ccaa11e2`'s hosted numbers are unmeasured.** S2 must give them. The `a8a07d6a` reference numbers are RELAYED from `s357/main_a8a07d6a_r2/hosted3.out`, whose last line reads `FAIL 4` on attempt numbers although every job succeeded.
- `hosted3.py`, `clone.py` and `run_step.py` were not run by me; they are byte-equal to X172's. `heavy.py` was not placed; that is S8.

## CHAIN INPUTS
| Step | Inputs | From |
|---|---|---|
| 0 | kit, S1 to S8 | Tuesday |
| 1 | `<src>` (4 programs, `x175_lane.py`, `x175_commentonly.py`, `files/x175`, `message.txt`, `heavy.py`), origin, S2 | drafter scratch, Tuesday, GitHub |
| 2 | BASE files, VERDICT | Step 1 clone, briefs |
| 3 | restored and built clone, lane tool | Step 1 |
| 4 | applied tree, commentonly tool | Steps 3, 1 |
| 5 | green applied tree | Steps 3, 4 |
| 6 | staged tree, words.py, message | Steps 5, 1 |
| 7 | commit, origin/main, hosted3.py | Steps 6, 1 |

## WHAT TUESDAY DECIDES AT THE STAMP
- **S2:** BASE (`ccaa11e2`, or later), its hosted numbers, and the two blobs `405321e0` and `67832fc9`.
- **S8:** place `heavy.py` (runner v3).
- **Q4:** standalone or ride-along.
- **Q2:** the 401 clause.
- Whether to correct the record of gate B2395 F1 if it was carried as "401 keeps the draft".

## OUTSIDE-THE-FENCES DISCLOSURE
- **Scratch repo.** I made one scratch git repo (`d2412C/rig`) with a repo-local identity `drafter rig <rig@invalid.example>` and no remote. I committed in it twice: the BASE blobs, then the frozen files.
- **Downloads.** I downloaded the tarballs of `a8a07d6a` and `ccaa11e2` and read trees, compares and pull requests 111, 112, 113 and 117, all by `gh api -X GET`.
- **Reads.** The `.tools/` listing, `<project>/CLAUDE.md` lines 7 and 82, `heavy-slots` (`od`), and the B2412-sibling-free briefs (scanned for the seat id).
- **tmux.** I ran `tmux list-panes` and `list-windows` for names only.
- **Not done:**
  - no dotnet, build, test or lock;
  - no write to the OXPd project;
  - nothing read under `Source_Documents/` or `3_Access_Keys/`, nor under `4_Credentials/` beyond `GH_CONFIG_DIR`;
  - no mail, nothing published.
- **Quarantine.** A first draft of the frozen files and of `x175_lane.py` was moved to `d2412C/_quarantine/v1/`, not deleted.
- **Hook refusal.** One `echo ====` was refused by the zsh hook and re-run with `----`.
