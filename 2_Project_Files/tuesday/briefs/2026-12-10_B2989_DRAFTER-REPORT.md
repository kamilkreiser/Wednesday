STARTABLE: YES for X434 and X435 after the stamp (each lane's kit holds only the items that survived full-text reading; 13 of the 20 sweep items are dropped below with reasons).

# B2989 DRAFTER REPORT: OXPd_2 Lane A (X434) and Lane F (X435) kits from sweep B2988

Drafter B2989 (claude-opus-5-5), Thu 2026-12-10, measured 19:44:04 to 19:59:02 AEDT (`date` at the first and last reads). The only writes are the two kits, their `.measured` sidecars and this report. Scratch: `/private/tmp/claude-501/s/764099872021/scratchpad/b2989/` (BACKLOG item extracts, job logs, the Lane F prototype `proto/`). Read whole: the commission, DRAFTER_RULES.md, template kit B2958B with its sidecar, report B2958, sweep B2988, VERDICT-X417-A and -B, the 20 BACKLOG items' full text, CLARIFICATIONS C-375 to C-377. Marks: MEASURED / RELAYED / DERIVED / PREDICTED.

## Facts re-measured
- Main: `git ls-remote origin refs/heads/main` = 748838dba921101192701f526f1c7b26a184d71e (PR 288, one parent e0ef74f4). Open PRs 0 by GET. `matching-refs/heads/b2989` 0 (control `heads/b2836` 4). Neither lane folder exists. 0 `x434`/`x435` names in the project's Briefs folder (control `x417`: 2).
- Hosted at 748838db (push run 48481715177, job logs by GET 19:47): `total: 6213` x4, `failed: 0`, `skipped: 4` and `skipped: 21`, `RULES: clean (1213 files)`, `Ran 162 tests`, `UNIT-TEST FLOOR: ran 162, floor 162`, GUARD 48 and 49 files (plus the edition lines 46 and 47).
- Tracked blobs at 748838db: 1213 (`ls-tree -r`, cat-file batch). R7 ("No tracked file holds a NUL byte") is already in `build/repo_rules.py:56`; 0 blobs with a NUL byte (control: 971 blobs hold `namespace`).
- BACKLOG.md is at the project root (1284388 B, not in the repository). CLARIFICATIONS C-376 is at `1_Project_Definition/CLARIFICATIONS.md:4360`; its reading line is :4364.
- dotnet `<project>/.tools/dotnet/dotnet --version` = 10.0.404. Heavy slots: `<project>/.tools/heavy-slots` = 2; no `heavy-light-projects` file. `<src>` tool sha256 first 16 hex equal B2958's S6 (clone 6dc8394528ea9f94, heavy df9add82469efad0, hosted3 969fe376db2f8823, words 1863886bb7e2a421).
- 0 of the two kits' owned paths are in `owned_x428.txt` (44 lines), compared by hand over its whole text.

## Lane A (X434): items in and out
IN: 477, 478, 479, 480, 481 (each quoted beside its WHY line from VERDICT-X417-A/B), 461 parts (1) and (2); 461 (3) is a FOR RECORDS note (it asks only to be noted at a Security mutant re-run).
DROPPED (none in the kit):
- 270: its one open note (the frame check for the two request readers) is "owed to a lane with a real device capture": NEEDS DEVICE. Its other two notes were closed by PRs 174 and 225.
- 196: what is left is the store over the server's secret store and vault (Azure), the credential written into the device record, the same check in front of the accessories callback (route wiring, barred before the 1.9 floor by C-376) and the device run: NEEDS DEVICE / AZURE / WIRING.
- 243: its open point (4), a cell checking the sent body against HP's schema and a 43-character base64url row, lives in `src/Datasec.Suite.Adapters.Oxpd1/` and its tests. That is Lane I's folder, not Lane A's.
- 245: point (1) is ALREADY MET at main. `Agents/Callbacks/Oxpd1CallbackCredentials.cs:20-23` now says "that a device does so ... is UNMEASURED", and `Callbacks/README.md:5-6` says "UNMEASURED on any device". Points (2) to (4) are in the Oxpd1 client's README and tests (Lane I). Its "still owed" list is registration and wiring.
HOW: catch everything but the request's own cancellation (the `EP:171` filter) around the reply write. Freeze the payload with a copy on every read. Three cells (P02 the seam-on strength cell with a signed control, P03 the T42 escape, P04 a mutation after `Operation`) and three mutants (mNarrow, mLive, mSignedFault). A rename, and comment and README text. 8 owned paths. PREDICTED AGT 361 to 364, hosted 6216, RULES 1213.
TESTED: no build (drafter holds no lock). NOT TESTED: the frozen cell and mutant text has never compiled. Red-first is PREDICTED: P03 from verdict B's MEASURED T42, P04 from verdict B's MEASURED T22.

## Lane F (X435): items in and out
IN: 130 (the `30 83` frame, the EnvelopedData Limits clause, the README's incomplete G2 list). Also, on the same README line pair, the stale G3 sentence I found ("Formats with no magic bytes are not seen: brotli, lzma-alone, an old tar without `ustar`" while `RG:37-44` reads lzma-alone and v7 tar), under Q1.
DROPPED:
- 14: NEEDS KAM. "whether a packaging job must call it in release mode is NOT DECIDED 1 of OXPD2-24". Release mode itself landed in PR 16.
- 17: the content half (a NUL-byte rule) is ALREADY MET as R7. The hash half on a runner means copying HP's supplied source to a runner: NEEDS KAM/HP (licence).
- 20: the script exists (`build/squash_scan.py`, PR 16). What is left is "what to do if a flagged message ever reaches main", which is a decision (NEEDS KAM / org owner), plus a `SETUP_RUNBOOK.md` line, which is a records or runbook pass, not `build/`.
- 21: per-place planted counts and a batched export inside the fingerprinted `secret-scan` job. The expected per-place counts appear in no log (gitleaks runs with no report at `ci.yml:207`, `:211`), so no literal can be measured before a run. It needs a two-step lane (add a report, measure, then pin) with its own design. Not a needs-Kam drop, a Q (Q-C).
- 27: the pin half is met (`ci.yml:37` and `:102` at v6.1.0, by the 12-05 records pass). Whether `.pdb` and `web.config` ship is NOT DECIDED 2 of OXPD2-24: NEEDS KAM.
- 50, 56, 35: runbook lines, ticket moves and kit-process records. No file under `build/` or `.github/`, so they belong to Lane R or a runbook pass.
- 274: the one open part is "one start of the edition's host". That needs a .NET build and run, and Lane F has no dotnet slot (Lanes C/D/E).
HOW: Rule 1's function text, the cell and the FLOOR change were run by the drafter on scratch copies of `build/` and `.github/` at 748838db (Python 3.14.10, 19:51). New cell red on BASE's guard, the only red. `test_release_guard` Ran 44, OK after. `test_pipeline_controls` Ran 7, OK with FLOOR=163 and 163 cases, and red at FLOOR=162. The whole `build/tests` in scratch Ran 163 with 17 reds, all from files absent in the partial scratch tree (src/, deploy/). The same 17 are red at BASE in scratch, so they are not from the change. A full clone is the seat's. Fingerprints do not move (`PC:25`, `:28`: FLOOR read as N).

## Chain inputs (each produced earlier or present at BASE)
X434: S2 BASE, `<src>` tools (S6), the lane folders (Step 1), the clone (Step 1), the owned list and message (Step 1), the red cells (Step 2), the rules and mutants (Step 3), the commit (Step 6). X435: the same, without heavy.py or dotnet.

## Read lists (wc -c at 748838db)
X434: whole files CLAUDE.md 12166 + EP 20853 + OP 3247 + RD 5177 + PW 1929 + SG 3046 = 46418 B; awk ranges SR 3541 + TY 2254 + ET 2221 + AF 4105 = 12121 B; total **58539 B**. If stamp_check counts the ranged files whole: 114714 B, under its 153600 cap. X435: CLAUDE.md 12166 + RG 21584 + RM 10032 = 43782 B; ranges TG 6412 + CI 763 + PC 3615 = 10790 B; total **54572 B**. Kits: X434 10239 B, X435 10234 B. Each sidecar is filled, and `stamp_check.py` gives rc 0 on both (launch mode: repo paths unresolved until `STAMP_CHECK_REPO` is set).

## D-decisions (mine)
- D1 The kits are standalone (no `as X395K Step n`), so X395K's 19046 B stays off the read lists. Setup, chain, checks and hosted are written inline in the template's order.
- D2 480 is fixed in the endpoint, not the route (`ActionRoute.cs` is Server code, a route; C-376 and Lane A's folders). After the change, nothing from the write reaches the route's 400.
- D3 words.py counts seat ids X1-X399 only (its header). X434 and X435 would read 0, so each kit adds a `X4[0-9]{2}` scan with a planted control.

## Q-questions for Tuesday (each with a default)
- Q-A (X434 Q1) 481 shape: default (a) a copy on every read of `Payload`; (b) store the serialised form.
- Q-B (X434 Q2) heavy: the commission says "heavy slot only for the closing whole-solution test", but `heavy.py`'s header says "any build, any restore ... a heavy slot". Default (a) every dotnet call via `heavy.py` (short jobs, 2 slots), with the one whole-solution run at Step 4.
- Q-C 21: default, a later two-step Lane F kit (add a gitleaks report, measure the per-place counts from a hosted log, then pin them). Not in X435.
- Q-D (X435 Q1) also fix `RM:68`'s stale G3 list and sentence: default (a) yes. (X435 Q2) the EnvelopedData Limits clause: default (a) yes.
- Q-E Gates: both G1 (X434 is the signed route; X435 is a release check). Model: claude-opus-5-5 (`models_latest.json` levels.opus; OXPd `CLAUDE.md` line 7 "every agent on this project runs on the newest Opus"; `model-routing.md` has no OXPd row, `grep -i oxpd` printed 0 lines). Launch with `BRIEF_SEAT_LEVEL=opus`.
- Q-F Records (for R450 or a later pass, not these kits): 245 (1) is met at main; 17's content half is met by R7; 27's pin half is met. X417 verdict B m1 (mHoist: N24 pins the order of the answers, not the parse) is a residue on 456, which the sweep lists as DONE-BUT-OPEN.

## UNMEASURED
Local AGT and whole-solution totals and timings (no build). Whether X433 is launched or holds a slot (no pane list read). The local whole `build/tests` in a full clone (PREDICTED Ran 162 OK from hosted). The C# cell and mutant text (never compiled). Whether `XText` subclasses survive `Operation`'s copy (not needed: P03 uses the array path).

## Outside the fences
None crossed. Git in the project: `ls-remote`, `show`, `ls-tree`, `log`, `grep`, `rev-parse`, `cat-file --batch` (read verbs, `--no-optional-locks`) in the read-only clone `.tools/b2979a-x428/clone` and the project checkout. `gh api -X GET` only, under OXPd_2's own `GH_CONFIG_DIR` (runs, jobs, job logs, pulls, matching-refs). One `dotnet --version`. No `.env`, `3_Access_Keys`, decision queue, scoreboard or ledger read. A large BACKLOG extract was auto-saved by the harness under TUESDAY's `4_Credentials/.claude/.../tool-results/`. I did not open it and re-extracted to scratch instead. Two shell refusals by hooks (an `rm -rf` and an unquoted `====`) ran nothing.

DRAFTER B2989: DONE
