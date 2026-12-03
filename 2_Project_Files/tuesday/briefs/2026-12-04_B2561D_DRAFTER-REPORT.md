STARTABLE: YES (after the Stamp; part R starts on frozen, already-gated bytes; part F's four test files are the seat's, as in kit B2535A2)

# B2561D DRAFTER REPORT: lane D, NL3 NexusAI static front end, seat N217

Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-04_B2561D_SEAT-N217_nexusai-nl3-rd1071-on-main-then-xss-csv.md` (183 lines, sha256 prefix `54c11d4bfcd835e3` at 09:29:17) and its sidecar `.measured` (86 claims, 86 measured; `stamp_check.py <kit>` exit 0). Scratch: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s373/d2561D/` (frozen/, jira/, raw/, m -> tarball of main, proto/, proto2/, proto3/, proto-applied/, probe.js, mt.tsv). Model of this drafter: Opus (the Agent call). Read window: 09:15:19 to 09:29:17 AEDT (`date`), load1 2.71 at the end.

## BLUF
- **Part R (RD-1071) is a clean replay.** Main's `static/js/first-run-setup.js` is still blob `db40c3c5`, the one seat N209's frozen `apply2419a.py` was built for; none of the 14 paths main changed since `768b7c1c` is under `static/**`, `__tests__/helpers/**` or N209's 27 neighbours. So "rebased onto main" is done without a rebase verb: a new branch from main, the same frozen writer and the same frozen test file, byte-equal to `1bb07421` (the kit checks that by a diff that must print nothing), its own counts (6919/449 DERIVED), verify, CodeQL, one push, and a `READY-R` line mid-STATUS so Tuesday can open its PR while part F runs.
- **Part F (RD-1075, RD-1064, RD-1065, RD-1060)**: one frozen writer `apply2561d.py`, 19 rows, TRIAL-applied, reverted and compiled on copies of main AND of part R's tree; 19 mutants each do/compile/undo clean; plain-node probes show the builder going from 8 raw tags to 0 and `csvNumberCell` quoting exactly the comma, quote and line-break values. Four new test files are the seat's (Opus, row C3), with the red sets stated as properties.
- One EXISTING test file is edited, only by frozen rows T1 and T2 (rd1015 U2 and U3, which the ticket itself says to turn). It sits in NL4's path class; no NL4 seat is commissioned (Q-6).
- Deploy: a landing STARTS `deploy-demo.yml` (`static/**` and `__tests__/**` are not in `paths-ignore`); its jobs skip while `CI_DEPLOY_ENABLED` is unset (variables `total_count` 0; the three newest runs `push skipped`).

## Facts re-measured with instruments (each the kit's FOUND n)
| fact | instrument | reading | control |
|---|---|---|---|
| main | `gh api -X GET .../git/ref/heads/main` 09:15:25 | `cf387a78190f552b957d7ade33833e199e4c407d` | open PRs 0 |
| N209 branch | ref GET; compare main...branch | `1bb07421`; diverged, ahead 2, behind 18; merge base `768b7c1c`; 3 files | parent chain `1bb07421` -> `24d12ce0` -> `768b7c1c` (commits GET) |
| blobs | contents `.sha` at 768b7c1c / 1bb07421 / main; `git hash-object` on the tarball | first-run-setup.js db40c3c5 / 5134247f / db40c3c5; index.js ab285419 x3; counts 413e1538 / c96d558d / 181b27e8 | hash-object equals `.sha` |
| main changed since 768b7c1c | compare, 14 names | no static/**, helpers, jest.config, verify-suite; 0 of N209's 27 neighbours | the same `grep -x -F` finds `HISTORY.md` in the list |
| rd1071 test at 1bb07421 | contents `.sha` | `485b17cee195c500be900da15dff41198c35fd1f` = kit B2419A's frozen blob | |
| counts at main | raw file | tests 6911, suites 448 | 448 `__tests__/*.test.js` in the tree |
| part F sites | `awk NR==n` / `grep -n -F` on raw copies | lines in kit FOUND 5 | all 11 index.js functions already call `escapeHtml` (program) |
| applier | `apply2561d.py check/apply/apply/check/revert` on copies | BASE 19 -> 3 blob-afters -> REFUSED -> APPLIED 19 -> cmp equal 3/3 | the first draft REFUSED (I5 counted 2, not 1): the check fires; fixed to count 2 (lines 7467 and 7843) |
| part R tree | apply2419a then apply2561d --only F1..F7 | `f3dc8c87...`; CHECK2419A APPLIED still | |
| mutants | mut2354.py do / node --check / undo x19 | 19 clean; blobs back | uniqueness asserted by program before writing the pairs |
| behaviour | probe.js (plain node, lifted functions) | see kit FOUND 9 | BASE run of the same probe shows the defects (8 raw tags; raw comma values) |
| lifted-test census | `grep -l -F` over tarball `__tests__`, `tests` | 0 files hold any OLD text; rd1014-page-values lifts with `HELPERS` incl. escapeHtml (line 37) | control `escapeHtml(anomaly.user)` 1 file |
| PRIOR WORK | `search/issues` `is:pr` GET | RD-1060/1064/1065/1075/1071: 0 each | RD-1015 -> PR 268; RD-1014 -> 6 PRs |
| slots | worktreeSlot formula in python | lane 15 (29600-30239), whole 7 (24480-25119); `lsof` 0 each | b2419a lane 6 / whole 12 equal kit B2419A |
| lock | ls, `od -c` | slots-jest `2\n`; no holder; queues empty | 4 entries listed |
| seat id | `ls briefs | grep -o SEAT-N[0-9]*` | max 216; N217 0 files | N216 3 files |
| deploy | workflow raw, `actions/variables`, runs GET | push to main, paths-ignore `**.md`, `docs/**`, `tests/**`; gates at 53, 91; variables 0; runs skipped x3 | |

## D-decisions (the drafter's, in the kit as Tuesday's defaults)
- D-1: two branches, part F on part R's head; R pushed and announced (`READY-R`) before F begins.
- D-2: no rebase/cherry-pick/merge verb; the replay is by the frozen writer plus a byte-equality diff against `1bb07421`.
- D-3: part F's product edits FROZEN (spelled-out escapes, compiled and probed); its test files NOT frozen (time box; the B2535A2 form).
- D-4: rd1015 goes in `lane2354.sh`'s PFS, not TFS (the lane refuses a TFS path that exists in the tree); measured by reading `lane2354.sh` whole.
- D-5: `formatSamplePreview` left alone: `formatSampleValue` (3149) already escapes `&`, `<`, `>`, `"` before it, so it is not a raw sink (read at source).
- D-6: RD-1065's text field is `message` (server.js 20694-20734); a string recommendation still shows as itself.

## Questions for Tuesday (each with a default)
- **Q-1** Tier: Opus builder row C3 (NexusAI CLAUDE.md has no seat model line); gates part R G2 (line 109, B2423 already measured the bytes), part F G1 (line 108); each round 1 of 2. Default: yes.
- **Q-2** "Rebased onto main" done as a byte-equal replay on a new branch `b2561d/nl3-rd1071-on-main` (N209's branch left as it is). Default: yes.
- **Q-3** Part R READY first (mid-STATUS `READY-R` line, the seat goes on), part F branched from R's head. Default: yes.
- **Q-4** Include the three drafter-found sites of RD-1064's property: I2 (`index.js:2079` recent prints sheets) and I5 (`c.capacity.toLocaleString()` at 7467 and 7843). Default: include (same class, same helper, one row each; named in FOR RECORDS).
- **Q-5** RD-1065 writes `rec.message` (string recommendations as themselves; else empty). Default: yes.
- **Q-6** The frozen T1/T2 edit of the existing rd1015 test (U2 and U3 turned, the values moved to the new rd1060 file), in NL4's path class while no NL4 seat is live. Default: yes; a live NL4 seat at Step 1 is a STOP.
- **Q-7** One commit per part (A-R + K-R; A-F + K-F), not one per ticket. Default: yes.
- **Q-8** Re-run part R's lane under jest (about 15 to 25 minutes) rather than rely on N209's measurement of the same bytes. Default: yes (the commission asks red-proof per behaviour change).
- **Q-9** Jest slots 15 and 7 (`b2561d-nodot/lane`, `whole`). Default: yes.
- **Q-10** The live red classes (rd798 LIVE, S-163; rd523 E2) rerun once, as kits B2419B and B2535A2. Default: yes.

## UNMEASURED
Jest anywhere (no lane, no neighbour, no verify), `npm ci`, CodeQL, gitleaks; the four new test files (they do not exist); whether the old U2/U3 cells go red under the fix (RELAYED from RD-1060's measurement, DERIVED from the probe); a real browser; real Linux; a spreadsheet's evaluation; where each answer field comes from; whether the 3 `[object Object]` hits in other test files (rd452, rd1016, rd801) are unrelated (not read; none lifts `showKeyInsights`); the code-scanning alert list for `static/**` (sweep B2560 lists none there; not re-read).

## Outside-the-fences disclosure
- I invoked `fillk2252.py` once with NO arguments (rc 1, a traceback; it wrote nothing) before reading its header: a breach of fence 5's "read a tool's usage from its header, never by invoking it". Then I ran it on scratch copies only (two filled first lines in scratch).
- One tarball of main (80 MB) was fetched by GET and unpacked in my scratch. No write in NexusAI, no `.tools` change, no lock touched, no Jira or GitHub write, no card read (no `decision_queue.sh` call: lane D has no card question), no HTTP to any host.
- Reads inside Tuesday's tree: DRAFTER_RULES, the commission, sweep B2560 (sections 1-2, 5-8), kits B2419A and B2535A2 whole, gate B2550 and B2423 verdicts, B2316's verdict LOW-2, model-routing rows, models_latest; N209's STATUS (headings and tail) and its `.tools/b2419a/frozen/` (read and hashed).

READY-FOR-STAMP B2561D: kit sha256 prefix 54c11d4bfcd835e3, report written at 09:29 AEDT 2026-12-04 (date)
