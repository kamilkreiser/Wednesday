STARTABLE: YES after the stamp (kit B2992A, seat X436). Its base follows Tuesday's addendum: main 3a52f970 (PR 289 landed).

# B2992 DRAFTER REPORT: OXPd_2 X436, the fix round on X434

Drafter B2992 (claude-opus-5-5), Thu 2026-12-10. The first and last `date` reads were 20:27:09 and 20:34:55 AEDT. I wrote three files: the kit `2026-12-10_B2992A_SEAT-X436_oxpd1-action-x434-fix-round.md` (10223 B), its `.measured` sidecar (11 lines, `stamp_check.py` rc 0, 11 of 11 claims measured), and this report. Scratch: `/private/tmp/claude-501/s/003450226067/scratchpad/` (`pr289.txt`, `cmp289.txt`).

Read whole: the commission, DRAFTER_RULES.md, kit B2989A with its sidecar, report B2989, VERDICT-X434-A and -B, X434's STATUS (`<project>/1_Project_Definition/Briefs/2026-12-10_B2989A_X434_STATUS.md`, path confirmed, last line `READY B2989A-X434: d5a69f97...`). At d5a69f97 I read EP and OP whole, PW whole and IOxpd1ActionSignature.cs whole, plus these ranges: TY 1-30 and 95-130, RD 10-60, AF 1-59 and 60-160, ET 480-500 and 575-600, AR 60-102, ActionFakes 180-200, CallbackFakes 88-100, and Directory.Build.props.

## Facts re-measured
- **Main.** It is `3a52f970d0bbe6315aac50847598fd912cd51de0` by GET at 20:32, with one parent, 748838db. Compare 748838db...3a52f970 lists 42 files: 39 modified and 3 added (`src/Datasec.Suite.Panel/PanelFont.cs`, `tests/Datasec.Suite.Panel.Tests/PlaybookStyleTests.cs`, `tests/Datasec.Suite.Server.Tests/PanelFontCellTests.cs`). None of the 42 paths matches `Oxpd1|Action|Security` (the count was 0). The positive control was the same file list fed to the `^added` filter, which printed 3.
- **Owned-path blobs at 3a52f970** (tree GET): EP 2cdeed4e8b, OP 1e4c42cddc, TY 58a9803b9a, RD 0f89b70d8a, SG 9762c4d33c, SR 607b534522, ET 273a60c2a6, PW 28cf38cd98, AF ff6bb81104. These are exactly X434's BASE list from 748838db, so rebasing X434 onto 3a52f970 is predicted conflict-free and gives d5a69f97's owned blobs (EP 2f077a7be2, OP 6559117f72, TY 36cab3f53a, RD 5e0cc63556, PW f1ee91ce66). The kit turns this into two `git diff --quiet` REFUSE checks.
- **Tracked blobs.** 3a52f970 has 1216 and 748838db has 1213 (tree GET, truncated=false). Predicted RULES after X436 is 1217, because NF is the one new file. `T/ActionSeamFaultTests.cs` is absent at d5a69f97 (rev-parse fatal).
- **Hosted.** d5a69f97's run 48511777650 is push, completed, success, attempt 1 (GET). Its totals (6216, skipped 4/21, unit 162, guard 48/49) are RELAYED from both verdicts. Main's runs at 3a52f970 (48515457908 push, 48515458663 dynamic) were `in_progress` at 20:32, so main's total T is UNMEASURED. The kit has the seat read T and the other BASE numbers from that run, with `--total T+9`.
- **Other checks.** `matching-refs/heads/b2992` is 0 (control `heads/b2836` is 4). `<lane>` is absent. Briefs holds 0 `x436` names (control `x434`: 2). heavy-slots reads 2. dotnet is 10.0.404. The `<src>` sha256 first-16 values equal B2989A S6 (clone 6dc8394528ea9f94, heavy df9add82469efad0, hosted3 969fe376db2f8823, words 1863886bb7e2a421).
- **Model.** Opus: OXPd `CLAUDE.md` line 7 (C-56). `models_latest.json` gives opus = claude-opus-5-5.

## The fix list as drafted (each beside its verdict line in the kit)
1. **B m1.** No deterministic seam was found in `System.Xml.Linq`. `XElement.Name` is non-virtual, XName, XNamespace and XAttribute are sealed, and `CloneNode` is internal (verdict B's T1 measured that a subclass cannot survive the copy). Nothing user-callable runs between `OP:32` and `OP:37`. This is DERIVED from the API, not decompiled. So P05 is a bounded race. Its GREEN is deterministic: the checked copy is `Operation`'s own, and a reference write of a name is atomic. Its RED is proven by Step 2's 3-of-3 runs. The time bound is 1 s.
2. **A Minor 1.** Rule 2 wraps `TryVerify` and `IsDeviceClient` in the `EP:173` filter and answers the 500 Receiver fault, unsigned, with no addressing (the parse has not run yet). The cells sit in the one new file NF, with a private `ThrowingSignature`. F01 covers verify, F02 covers bind, and F03 is the cancellation control. In F03 the seam cancels the request's own source and then throws. This avoids the body read observing a cancelled token, and it follows N22's call shape at `ET:589-591`.
3. **B I4.** `Signed` gains a token parameter and the same filter. F04: a cancelled token propagates. F05: a token that is not cancelled gives the 500 fault.
4. **Words** are frozen in Rule 4 for `EP:49-52`, `OP:20-21`, `TY:122`, `RD:53-54` and `RD:18`, plus Q1.

PREDICTED red-first: F01, F02, F04 and P05; F03 and F05 green. Mutants: mSeamUnfiltered reds F03 only, mSignUnfiltered reds F04 only, mSignOceAlways reds F05 only. AGT goes 364 to 370.
NOT COMPILED: all frozen code. The kit says so, and a compile error is a STOP question. xUnit1051 is satisfied: every AnswerAsync call passes a token.

## Chain inputs
S2 BASE and S6 tools come from the stamp. Step 1 makes the lane, the clone, the rebase, the owned list and the message. Step 2 makes the cells, Step 3 the rules and mutants, Step 6 the commit. T comes from BASE's push run, which exists at BASE once its checks finish.

## Read list (wc -c, file text at d5a69f97, which equals rebased X434)
CLAUDE.md 12166 + EP 21044 + OP 3395 + PW 6717 + IOxpd1ActionSignature.cs 2467 = 45789 B whole. Ranges: TY 97-130 1513, RD 14-56 4262, AF 60-157 4105, ET 582-592 657, AR 63-86 1052 = 11589 B. **Total 57378 B** (under 60 KB). The kit itself is 10223 B more.

## D-decisions
- D1: NF is a new file. PW is the reply-write file; the seam cells are not about the write. The one added path costs RULES +1.
- D2: The kit owns no SG, SR or ET changes in X436. They are owned only as X434's.
- D3: P05's bound is 1 s. B measured about 18000 foreign accepts per second, so a red is expected almost immediately. The commission's Q2 is dropped to fit the 10 KB cap.
- D4: The pre-parse seam fault uses `Fault(null, null, ...)`, as `EP:88` does.

## Q-questions for Tuesday (each with a default)
- Q1 (in the kit): `EP:236`'s summary and `RD:21` ("a `Sign` that throws gives a 500") become false for the request's own cancellation under Rule 3, but they are not in the commission's list. Default (a): add "; the request's own cancellation propagates".
- Q2: Main's hosted T was not read (the run was still going at drafting). Default: the seat reads it, and the stamp S2 records T if Tuesday has it.
- Q3: The commission names R451 as beside; X434's kit named R450. Default: R451 as the commission says.

## UNMEASURED
Main's hosted totals at 3a52f970. Whether the guard counts move with PanelFont.cs (the kit takes BASE's values). Every local build and test (I hold no lock). The claim that the System.Xml.Linq API has no seam (DERIVED). The pane list.

## Outside the fences
None crossed. In the read-only clone `.tools/b2989a-x434/clone` I used only `show`, `log`, `ls-remote`, `rev-parse`, `grep` and `ls-tree`, each with `--no-optional-locks`. `gh api -X GET` ran under OXPd_2's GH_CONFIG_DIR. I ran one `dotnet --version`. One Bash call containing a `cd` was refused by the hook and ran nothing.

DRAFTER B2992: DONE
