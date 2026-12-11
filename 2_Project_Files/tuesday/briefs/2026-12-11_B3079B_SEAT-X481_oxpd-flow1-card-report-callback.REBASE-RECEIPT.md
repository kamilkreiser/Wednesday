# REBASE RECEIPT B3087B for 2026-12-11_B3079B_SEAT-X481_oxpd-flow1-card-report-callback.md (kit B3079B, seat X481)
CHECKER: B3087 lane B (in-session Agent; commission `2026-12-11_B3087_KITS-B3079AB-REBASE-AND-SLOTS_COMMISSION.md`) | MODEL: claude-opus-5-5
KIT sha256 378faea6f29f23b8 at start (`shasum -a 256`, 20:32:26) and end (20:36:31): unchanged, 61 lines (`wc -l`). Kit not edited.
MEASUREMENTS AT MAIN: 87793291f8b93c7a98553217fe7b2fb6e1e56cc8 (`gh api -X GET repos/datasecau/OXPd_2/commits/main`, read 20:29:43, 20:35:48, 20:36:31 AEDT: same every time). X477 has NOT landed (it opened PR #311 at 20:31:36 AEDT, still open at 20:35:51).
SLOTS DRAFT: `2026-12-11_B3079B_SEAT-X481_oxpd-flow1-card-report-callback.slots.draft.json` (sha256 7e6c066ac16f5903; no earlier draft existed, `ls | grep -i 'B3079B.*slots'` empty, so no `cp -n` backup was made).

## FOUND
1. **PR 310 changed none of this kit's content paths.** `gh pr view 310 --json files`: MERGED 2026-12-11T09:25:46Z, merge commit 87793291, 5 files: `A src/Datasec.Suite.Panel/CardSignIn/{CardSignInPage.cs,CardSignInStrings.cs,README.md}`, `M src/Datasec.Suite.Panel/States/README.md`, `A tests/Datasec.Suite.Panel.Tests/CardSignInPageTests.cs`. `compare/49ed8c93...87793291`: ahead 1, behind 0, files 5 (the same list). Recursive tree diff 49ed8c93 vs 87793291 (`git/trees?recursive=1`, truncated false; 1249 -> 1253 blobs): those 5 files only.
   - Kit paths PR 310 touches: only the F1-E X478 STOP-list entries on kit:24 (`S/Panel/CardSignIn/**`, `S/Panel/States/README.md`, `T/Panel.Tests/CardSignInPageTests.cs`). The kit cites no line or anchor in them. Old vs new, read with contents GET at both shas:
     - `CardSignInPage.cs`, `CardSignInStrings.cs`, `CardSignIn/README.md`, `CardSignInPageTests.cs`: old absent (404); new blobs 33ffd49b7d (90 lines), a81f9a0724 (99), bf7644fe58 (39), c311eeaa0d (189).
     - `States/README.md` (`diff` of the decoded files): old 40-41 "does. One caller exists: the Universal Print held-jobs page's list-read error / (`HeldJobsPage.RenderListUnavailable`, the service-unavailable state); the dialog has none." -> new 40-42 "does. Two callers exist: the Universal Print held-jobs page's list-read error / (`HeldJobsPage.RenderListUnavailable`, the service-unavailable state) and the card sign-in refusals / (`CardSignInPage.RenderRefused`, the badge-unknown state, not served); the dialog has none."; old 53 "...any state page but the one above..." -> new 54 "...any state page but the two above...".
   - Every file the kit's WHY, SPEC, CELLS, READ LIST, PARTITION read-only list or sidecar names: blob the same at both shas (contents GET `.sha`): ServerHost.cs 63ad0c9cae, ActionRoute.cs 645f99f419, Oxpd1CheckedAccessoriesEndpoint.cs d99d6aa328, Oxpd1AccessoriesEvents.cs 94a544a764, Oxpd1CallbackCredentials.cs 7a4a31f4c9, HostRig.cs 36c9a03eab, Oxpd1ActionRouteCellTests.cs b626992edb, FakeCardReader.cs bf24b3aeee, AgentRouteCellTests.cs c7c3cb6f61, Program.cs aa217f8318, AgentRig.cs b4c92ae1ab, Server.Tests packages.lock.json bf02708680. `Callbacks/Oxpd1CheckedAgentEndpoint.cs` blob 9b64abe56a in both trees (tree diff: no change). Spot prints at 87793291 (`awk NR==` on the tarball): ServerHost 101, 102, 203 `#if !SUITE_EDITION_OXPD1`, 206 `#endif`, 208 `app.MapPost(Oxpd1ActionRoute.Path, ...)`; AgentRouteCellTests:72 is still the 4-route array.
   - PR 310 adds no route: `grep -c -E 'Map(Get|Post|Put|Methods)\('` over `src/Datasec.Suite.Panel/CardSignIn/` is 0 for each file. `CardSignInPage` is named only in Panel files and the Panel test, not in `src/Datasec.Suite.Server`. So the A03 array is unchanged, and the receipt's C2 line edit still holds as written.
2. **Census re-run at 87793291** (tarball, 1253 files, `/usr/bin/grep -r -i -l`): `CardReportRoute|CardReportHost|card-report` 0 files (control `IOxpd1ActionHandler` 7). `/oxpd1/accessories` in `src/` 0 files (control `/oxpd1/agents/action` 2). `(Task|void) CK[0-9]+_` 0 files (control `R[0-9]+_` 15; `CR` 1). CRH, CRR and CKT absent (`test -e`; control ActionRoute.cs present). These match kit:19.
3. **State words** (`/usr/bin/grep -n -i -o -E` over the kit for the commission's 14 words). Positive control: `grep -c X481` gives 8. Hits are on lines 3, 4, 8, 18, 19, 24 and 32.
   - kit:4 "live board": the board, not a lane. Still true.
   - kit:32 "an open PR or branch on an owned path: STOP": an instruction. Still true.
   - kit:3, 8, 18, 19 and 24: see STAMP CORRECTIONS.
4. **Partition (S8).** `python3 -I .../b3087b/tools/part.py` (sha256 9635f241a6ccb11f) ran X481's 5 OWNED paths (with ROUND-2 K6a's `AgentRouteCellTests.cs`) against PR 310's 5 files, X477's 4 (`compare/87793291...ceac460e`: diverged ahead 1 behind 1, files 4), X480's 8 (B3069B:26), X479's 9 (B3079A:30), X484's 8 (B3084A:35) and X482's 16 (B3080A:35). It also checked X481's own STOP globs (kit:24) against its OWNED paths.
   - Result: "RESULT partition: hits 0".
   - Planted control: `src/Datasec.Suite.Adapters.Oxpd1.Agents/Action/README.md` gave "hits 2" (FIRED).
   - Future conflicts with the drafted, not-launched kits B3084A and B3080A: none.
   - Some other kits fence X481's paths. These are not overlaps, because those kits never edit the paths:
     - B3069B lists SH under landed lane C X470.
     - B3080A fences `src/**` and `tests/**`.
     - B3079A:31 and B3084A:36 fence SH, CRH, CRR and CKT as F1-CB X481. Neither names `AgentRouteCellTests.cs`, so X481 is its only owner.
5. **S2 hosted values** at 87793291: push run 48753995328, attempt 1.
   - Run 1, `hosted3.py --wait --hardened-scan` with the old T 6411: FAIL 4, only the total and succeeded rows. It printed "every total line: ['total: 6458', 'total: 6458']" on both legs.
   - Run 2 with T 6458: `HOSTED 87793291f8b93c7a98553217fe7b2fb6e1e56cc8: PASS`, rc 0.
   - Values: T 6458; skipped linux 4, windows 21; guard linux 50, windows 51; unit 168, floor 168; RULES clean (1253 files).
6. **S3 and S6:** in the slots draft.
   - `tmux list-panes -a`: 9 panes, with live X480 and X477 panes and no X478 pane. `vm.loadavg` { 7.63 10.96 10.15 } at 20:32:01.
   - The four tool sha prefixes equal B3083 receipt line 12.
7. **S4:** assembled by program (`tools/build_s4.py`) from the rulings file (sha256 1b40c8be9a1999f9) lines 4, 5, 10, 16, 19, 20, 21 and receipt B3083B (sha256 f0df05cbc6a9535c) lines 49 (C2) and 50 (C3), all verbatim. It carries **two CONFLICT lines for Tuesday**:
   - (a) rulings:20 says "new cell plus mutant mReadWhenOff", but receipt:50 (C3) extends CK01 and says "(cell count stays 6.)". This decides whether `+6` becomes `+7` in Steps 4 and 7 and in S2's `--total`.
   - (b) rulings:5 says "The kits' Q4 wording is corrected". In kit B the premise sits in Q2 (kit:49), and kit B's Q4 is "unpredicted red". Receipt:48 (C1) targets Q2.
8. **stamp_check.py, launch mode** (`python3 -I -B .../tools/stamp_check.py <kit>`, rc 0; tool sha256 e96747ed7f451195 = HEAD blob 2b5ab173):
   - Claims line: "stamp_check: 17 claims, 17 measured, 0 not measured (sidecar ...md.measured)".
   - Read list: "READ-LIST total 26853 B ... ADVISORY ... 6 item(s) UNRESOLVED (6 repo path(s)...)". This is expected in launch mode.
   - It printed no unfilled-slot line.
   - Extra run in STAMP mode with `STAMP_CHECK_REPO` set to the 87793291 tarball: "READ-LIST total 117365 B ... cap 153600 B", rc 0, the same as at 49ed8c93.
9. **STOP test:** the move of main makes no SPEC item or cell impossible. No cited file changed, and no route was added. Not STOPPED.

## TESTED / NOT TESTED
TESTED:
- PR 310's file list, the compare and the tree diff.
- Blobs of 14 cited paths at both shas.
- The census at the new main, the state words, the partition (with its planted control) and the hosted run of main.
- Panes, load, refs, the lane folder, Briefs names, dotnet, the tool shas and stamp_check (launch and stamp modes).

NOT TESTED:
- Any build or test run (no dotnet).
- The kit's PREDICTED red sets.
- X477's landing: it had not landed at 20:36:31.
- X480's branch: `matching-refs/heads/b3069b` is 0, so no pushed files. The partition used its kit's OWNED list.
- S1, S5, S7 and READ-WHOLE are left as `TUESDAY`, as the commission says.

## HOW
- `GH_CONFIG_DIR='<OXPd_2>/4_Credentials/.gh-config' gh api -X GET` and `gh pr view` only; nothing was written in OXPd_2. Scratch is under `/private/tmp/claude-501/s/289321304998/scratchpad/b3087b/`: `tar/` (the 87793291 tarball), `pr310_compare.txt`, `x477_files.txt`, `tree_*.txt`, `part_out.txt`, `hosted_run1.txt`, `hosted_run2.txt`, `stampcheck.txt`, `s4.txt`, and `tools/{part.py,build_s4.py,slots.py}`.
- Controls that fired:
  - all-state PR list 5;
  - heads/b3050a 1;
  - x480 in Briefs 3;
  - the census controls (7, 2, 15);
  - planted partition path, hits 2;
  - hosted3's DIFF rows on a wrong T. Its `NOT-A-LINE-OF-ANY-LOG` control printed 0, as expected.

## STAMP CORRECTIONS (verbatim old text with kit line, proposed Stamp wording)
1. kit:3 "## WHY (MEASURED by drafter B3079 at main 49ed8c93, `gh api -X GET` tarball, 1249 files; ..." -> "Measured at 49ed8c93. It holds at BASE 87793291 (PR 310 landed: 5 Panel files only; every cited blob unchanged, checker B3087B). The tree is 1253 files."
2. kit:8 "main moved 111a6156 -> 49ed8c93; PR 309 (lane X470, landed) changed `ServerHost.cs`; this kit edits it after that landing." -> keep it, and add: "then 49ed8c93 -> 87793291 (PR 310, lane X478, LANDED 2026-12-11T09:25:46Z: 5 files under `src/Datasec.Suite.Panel/` and `tests/Datasec.Suite.Panel.Tests/`, none of this kit's paths; ServerHost blob still 63ad0c9cae)."
3. kit:18 "## CENSUS (drafter, frame `src/` and `tests/` at 49ed8c93, ..." -> "re-run by checker B3087B at 87793291: the same counts (0 / 0 / 0, controls 7 / 2 / 15; CRH, CRR, CKT absent)."
4. kit:19 "Open PRs 0." -> "Open PRs 1 at 20:35:51: #311 (lane X477, `b3068a/x477-oxpd-flow1-card-blob-codec` head ceac460eac, 4 Identity files, none of this kit's paths). Re-read at the stamp: X477 may land first (Main moved rule)."
5. kit:24 "**F1-E X478** `S/Panel/CardSignIn/**`, `S/Panel/States/README.md`, `T/Panel.Tests/CardSignInPageTests.cs`;" listed as a live STOP section, plus "LIVE = STATUS last line not READY/DONE/STOPPED-final, or an open pane" -> "F1-E X478 LANDED (PR 310, main 87793291): its paths stay read-only fences, not a live lane. F1-A X477 is live (pane open, PR #311 open); F1-D X480 is live (pane open, no pushed branch). B3084A (X484) is drafted, not launched, and owns no X481 path." The kit:24 clause "`SH` was in the STOP list of lane X470 (PR 309, LANDED 49ed8c93): not live" stays true.
6. kit:23 "`M` `SH`; `A` `CRH`, `CRR`, `CKT`. **Any other: STOP.**" -> ROUND-2 K6a / receipt C2: OWNED adds `M` `tests/Datasec.Suite.Server.Tests/AgentRouteCellTests.cs`, ONE line (`:72`, still the 4-route array at 87793291, blob c7c3cb6f61), as quoted in S4.
7. kit:16 CK01, and kit:35 "Another red set: STOP q." (the mutant list) -> ROUND-2 K13 / receipt C3 as quoted in S4: the off state proves the body is never read, with mutant mReadWhenOff (CK01 red). **CONFLICT for Tuesday:** is this a new Fact (7 cases, `+7`, `--total 6465`) or CK01 extended (6 cases, `+6`, `--total 6464`)? Kit:16 "Expected new cases: 6", kit:35 "BASE + 6" and kit:38 "`<T+6>`" follow the answer.
8. kit:49 "the product owner's 2026-12-09 word holds the seam off the route until after Fri 18 Dec" (in Q2) -> the rulings:5 correction, as receipt C1 words it (receipt:48). **CONFLICT for Tuesday:** rulings:5 says "Q4 wording"; in kit B this is Q2.

Not counted, Tuesday's choice: receipt C4 (kit:12 "`none`, or `off`" wording) and P2-P4. The round-2 ruling for B adopts only C2 and C3.

CHECK B3087B: CORRECTIONS 8
