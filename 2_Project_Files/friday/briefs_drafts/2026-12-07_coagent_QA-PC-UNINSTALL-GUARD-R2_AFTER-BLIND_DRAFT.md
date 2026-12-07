AFTER-BLIND FILE for the QA-PC-UNINSTALL-GUARD-R2 delta check. Do NOT read before your BLIND LIST PCUG-R2 is in STATUS. Write in STATUS the clock time you first opened this file.

The round's head is `{{HEAD}}` (`H2`); `H1` = `030241f250db68050fb4b07cf606ac8e1ae12357`; BASE `f7a9381fe2dd04451c3d476aaf9653a6baabd085`. Names as in your brief (`hk`, `pk`, `dd`, `rc`; also `mn` = `crates/coagent-daemon/src/main.rs`).

Drafted for Friday on 2026-12-07 while the lane worked. Everything below is the drafter's or the second reader's: readings, none a finding until your run shows it. Line numbers are at `H1` [READ by `git show`/`diff`/`ls-remote`/`cat-file`, read verbs only; nothing built or run]. Because the round may touch only the two test files, `hk`, `dd` and `mn` at `H2` should be byte-identical to `H1` (your section S shows it); `pk` and `rc` lines past the round's edits will have moved.

**The order files, read now whole:** ADDENDUM-2 `<bd>/2026-12-07_coagent_PC-UNINSTALL-GUARD_ADDENDUM-2_tripwires.md` (the order as sent; it narrows the lane brief `<bd>/2026-12-07_coagent_PC-UNINSTALL-GUARD_brief.md` and ADDENDUM-1, which you need not re-read beyond what it cites); the second reader's findings on it `<bd>/2026-12-07_coagent_PC-UNINSTALL-GUARD_ADDENDUM-2_second-reader_findings.md` (its BLOCKER and five FIXes were applied to the order before sending; its NOTEs N1 and N3 were too).

## Facts (drafter's reads)
- At drafting `ls-remote origin` gave `pc-uninstall-guard` = `H1` and main = BASE. A local commit `6c81074` existed (`cat-file -t`: commit); `git diff --name-only H1..6c81074` listed exactly `apps/desktop/src-tauri/tests/pk_nsis_hooks.rs` and `crates/coagent-daemon/tests/redirect_check.rs`. Whether `H2` is `6c81074` is for your section 0.
- The lane STATUS's clock times are typed by the seat, not measured (Friday). None is evidence.
- **Naming trap in the full check's evidence:** the verdict's "D-1" (`dd:1235` blanked) was run there as `kX1` (`logs/K_diffs_after.txt`); its `logs/mut_D1.log` is a DIFFERENT mutant (`dd:1230` `symlink_metadata` → `metadata`, `K_diffs.txt`). Your M1 is `kX1`'s edit. Likewise D-6 = `kX6`, D-9 = `kX9`.

## 1. Readings: G5 (verdict C2)
- **The 14 lines.** Code lines of `hk` whose lower case holds `$coagentdata`, at `H1` (`grep -n -i coagentdata` on `git show`, drafter; second reader SIMULATED the same 14): `hk:45` `StrCpy $CoAgentData ""`, `:48` `StrCpy $CoAgentData "$CoAgentHome\data"`, `:57` `${If} $CoAgentData == ""`, `:61` the shutdown nsExec, `:68` the status nsExec, `:76` and `:82` the two stop-failure MessageBoxes, `:107` `${AndIf} $CoAgentData != ""`, `:109` the check's nsExec, `:161` `${AndIf} ${FileExists} "$CoAgentData\*.*"`, `:162` the MB_YESNO question, `:164` `RMDir /r "$CoAgentData"`, `:168` KL, `:171` KE.
- **Lines a reader may list that G5 does not hold, and are not faults:** `hk:31` `Var CoAgentData   ; $CoAgentHome\data, …` (no `$` before the name; the comment names `$CoAgentHome`); `hk:158` and `:200` (`CoAgentDataQuestion`, a macro name). No comment line names `$CoAgentData` (second reader).
- **Consts that already hold 10 of them** (`pk` at `H1`): `FOLDERS[2]` `pk:96` = hk:48; `SHUTDOWN` `pk:25` = hk:61; `STATUS` `pk:26` = hk:68; `GUARD_CHECK[2]` `pk:39` = hk:107; `GUARD` `pk:32-33` = hk:109; `QUESTION_HEAD[2]` `pk:142` = hk:161; `QUESTION_BOX` `pk:52` = hk:162; `THE_ONE_RECURSIVE` `pk:92` = hk:164; `info_box(KL)` `pk:55`,`:67-69` = hk:168; `info_box(KE)` `pk:57` = hk:171. Spelled new: hk:45, :57, :76, :82.
- **Placement.** G5 after G4 (`pk:380-389`), before `Ok(())` (`pk:390`), so G1-G4 fire first on their own controls.
- **Anchors.** Control 22: `${If} $UpdateMode <> 1\n    !insertmacro CoAgentFolders\n` (hk:193-194) occurs once; the bare `    !insertmacro CoAgentFolders\n` occurs twice (hk:56, :194). Control 23: `      Abort\n    ${EndIf}\n  ${EndIf}\n!macroend` (hk:83-86) once. Second reader SIMULATED both counts.
- **The count-row clash** (`pk:280-291`). The rows are `s.matches(v).count()` over the WHOLE text (`pk:285`): `ReadEnvStr ` 1 (hk:43), `StrCpy $CoAgentHome ` 1 (hk:47), `StrCpy $CoAgentData ` 2 (hk:45, :48). Widened (case and spacing ignored), the data row would count control 23's `StrCpy  $CoAgentData` as a third and fire its own message before G5 is reached, so 23 would not fail on `G5:`. Kept exact it does not see 23 (two spaces); G5 holds every `$CoAgentData` line, so keeping it exact loses nothing (REASONED; second reader SIMULATED).
- **Your M2-M4 against the controls.** M3 is the same edit, at the same place, as control 23 (full check's `kK6`, after hk:84); M4 the same as control 22 (`kX6`, after hk:194). On disk they show that the rule reads the real file, nothing more. M2 (`kK5`, lower-case `strcpy` after hk:199) has no control twin: the exact data row does not see lower case, so G5 is its only catcher (REASONED).

## 2. Readings: G6 (verdict Note C3) and control 11
- Control 11 (`pk:465`) adds `StrCpy \` + newline + `    $CoAgentOwner 1`; it asserts the owner-named rule's words `its two writes and its one read` (`pk:471-474`), which fire at `pk:350-360`. A G6 placed before that rule would fire first and turn control 11 red on its own assert, so G6 goes after `pk:360`; ADDENDUM-2 makes it the LAST rule. Controls 22 and 23 end in no `\`, so G5/G6 order does not matter for them.
- `code()` (`pk:185-190`) trims and drops lines starting with `;` or `#`, so G6 must scan raw lines; M5 (`kK7`) is a comment line. At `H1` no `hk` line ends in `\` after `trim_end` (second reader SIMULATED, positive control 2 on a sample); `hk` holds no CR (`.gitattributes` `eol=lf`).
- Control 24's anchor: `StrCmp $CoAgentGuard "0" 0 coagent_data_kept` occurs once (hk:163); `GUARD_LINES[2]` (`pk:63`) holds it.

## 3. Readings: the unreadable-entry test (verdict C1)
- The walk's entry arm: `dd:1230` `symlink_metadata`, `:1234-1236` `Err(_) => { unreadable.get_or_insert(p); }`; names sorted at `dd:1225`; the fault's text `dd:1066` `unreadable: {}`; printed on stdout by `mn:334-336` `println!("error: {e}")`, exit 3. The world (`rc:62-77`) holds `data/sub/own.txt`; with `sub/link` added and `sub` at 0o400 (listable, not enterable), `read_dir` succeeds and both lstats fail, so the first remembered is `<data>/sub/link` (`link` < `own.txt`) (REASONED on macOS search-bit rules; agrees with the full check's world w13, verdict:48).
- `check()` must not be used: `snapshot()` unwraps `symlink_metadata` at `rc:104` and would panic inside `sub`. Restore-before-assert pattern: `rc:340-342` (row 11), `rc:308-310`; the root skip `rc:334-338` restores, calls `remove_scratch`, then continues.
- The binary is `CARGO_BIN_EXE_coagentd` (`rc:137`); scratch lives under `CARGO_TARGET_TMPDIR/rc` (`rc:31-33`), so a failed run leaves its folder under `<target>/tmp/rc`: your section D looks there.
- Count: `rc` holds 14 `#[test]` at `H1` (drafter's grep; the full check ran 14), so 15 at `H2`.

## 4. The second reader's NOT TESTED list (as written)
Nothing compiled or run. Controls 6 and 7 REASONED only (its Python port left out the `OWNER_RUN` compare at `pk:322-325`; they change only `CoAgentOwnerRun` and fail there before G5). The unreadable-entry world on disk REASONED (agrees with w13). bsdtar `-C` on a missing folder REASONED. Whether `--locked` in a copy needs the network: not tested.

## 5. FRIDAY'S RULINGS ON RATING (hers; these bind you)
R-1. A path outside the two test files changed in `H1..H2` = NO GO.
R-2. A named mutant of section M (M1-M5) surviving = Major against the lane.
R-3. A blind-list survivor that the order did not ask the seat to cover = Minor or Note against the coordinator, never against the lane.
R-4. The Timeout and Disconnected arms of `mn` (`:338-345`) and D-7, D-8 are OUT of this round by order: not findings.
R-5. Nothing on Windows or in NSIS is in scope.

## 6. Drafter's findings on ADDENDUM-2 (against the code at `H1`; faults in the order are the coordinator's)
- **A2-1. The widened rows narrow as well as widen (REASONED).** Item 4 turns the `ReadEnvStr` and `StrCpy $CoAgentHome` rows into token counts over `code(s)` on the FIRST token(s). At `H1` they are substring counts over the whole text (`pk:285`), so they also see the instruction mid-line and in a comment. Widened, `${IfThen} 1 = 1 ${|} StrCpy $CoAgentHome "$TEMP" ${|}` (first token `${ifthen}`) is no longer counted; G5 does not see it (no `$coagentdata`), and no other rule does (NEVER list `pk:99-113`, Delete rule `pk:297-304`, recursive rule `pk:305-314`, G1-G4). Placed after hk:194 it would aim POSTUNINSTALL's two named `Delete` lines and three plain `RMDir` (hk:196-201) at another folder. Whether NSIS accepts it is UNVERIFIED. If your run shows it green at `H2` and red at `H1`: Minor against the coordinator (R-3), with the fix "keep the substring count beside the token count".
- **A2-2. Item 8(i) runs `rc` without `--nocapture`**, so a passing log cannot show that the new test did not take its root skip (its `SKIPPED` print is hidden). Your RC uses `--nocapture` and `id -u`. Note against the coordinator.
- **A2-3.** Item 3's red proof leaves its failed run's scratch folder under the lane's `B/tm/tmp/rc` (it removes only `B/mut`). Harmless if the mode was restored; your section D is the evidence.

## DRAFTER'S POINTS FOR FRIDAY TO RULE
1. RC alone, not the daemon suite: product code identical by S, only `rc` changed among daemon files, the full check ran the suite green at `H1`, and clippy `--all-targets` still compiles every target. Chosen; rule.
2. dn_help is not run (unchanged, product identical). Chosen.
3. Blind list closes no sooner than 10 minutes (model: 15), to fit a 30-minute aim.
4. STATUS every 15 minutes (model: 20), for the shorter bound.
5. A G5/G6 mutant red on an OLDER rule counts as surviving (model's own-rule rule), so Major under R-2. Rule whether an older-rule catch should be Note instead.
6. The M1-M5 edits sit in the check brief (as requirements, no expected outcome); the model put mutants in AFTER-BLIND. Kept so the brief is standalone; move them if you prefer.
7. The unreadable-entry test's safety (section D) has no rating in your rulings; proposed: a folder left without `u=rwx` = Major against the lane (ordered in item 3).
8. Controls 1-21's lines differing from the full check's `T2.log:300-320`: proposed Minor against the lane unless the order explains it (`hk` unchanged, so the drafter expects byte-equal lines).
9. NOT determined: whether `H2` = `6c81074`; how the seat formed G5/G6 (not read).
10. Fault A2-1 (widening narrows): yours; it may warrant a one-line next-round order.
11. The brief names AFTER-BLIND without `_DRAFT`; rename on sending.
12. No `RULED BY FRIDAY` process section is written into the brief; add yours.
