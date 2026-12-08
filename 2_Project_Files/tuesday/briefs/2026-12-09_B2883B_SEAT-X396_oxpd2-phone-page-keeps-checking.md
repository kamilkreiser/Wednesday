From Tuesday, Datasec / OXPd_2. **STATUS is the channel**; a question is a last line `STOPPED: NEEDS TUESDAY <one question>`. **Seat X396 (kit B2883B): past its last poll the printer's phone page asks the host again (the phone page) instead of leaving for the start page, so a sign-in still in progress on the phone keeps its printer page, and the host's own ends still bound the screen (B2881 S5, second half). Tests first.** One commit, gate **G1**, model `claude-opus-5-5` (`<project>/CLAUDE.md:7`; the commission names Opus for this sign-in surface). Marks: MEASURED, DERIVED, RELAYED, PREDICTED. **No edit is frozen; the drafter compiled and ran nothing.**

## WHY (MEASURED at main e1fca7a8; `HB` = `src/Datasec.Suite.Panel/Hub`, `HT` = `tests/Datasec.Suite.Panel.Hub.Tests`)
- `HB/PhoneSignInPage.cs:137` WaitLife 5 min, `:140` PollInterval 3 s, `:143` PollMargin 15 s, `:149` MaxPolls 105: the script polls for 5 min 15 s from the page's load, then `:167` goes to `HubPaths.Prompt` (the start page) whatever the host says.
- The by-link sign-in keeps a spent link waiting up to 10 more minutes (`src/Datasec.Suite.Server/Oxpd1/PhoneLink.cs:73`, AwayLife) while the person signs in on the phone; at 5:15 the printer page leaves, so the sign-in loses its printer.
- The product owner's words (RELAYED from Tuesday's commission B2820, live board 2026-12-08 19:10:56, not yet in CLARIFICATIONS): "the phone login screen with QR code is still up.  while we do not want it to flicker, there should be a 5 min time out". His card `datasec-oxpd-m577-flicker-check-1208` = a "No flicker" (18:45:15). His card `datasec-oxpd-qr-ended-return-to-start-1208` = a "Yes, back to start after 10 seconds". The cap's target (`HubPaths.Prompt`) was Tuesday's ruling 2 of kit B2827A, not his.

## WHY THIS KEEPS HIS RULING (DERIVED; Q1)
The host is the timer. An unspent QR ends at the host's 5:00 (device code: `PanelPhoneSignIn.cs:95`; link: `PhoneLink.cs:70`); the state image then sends the page to `HubPaths.Phone`, which draws the end, whose `ReturnLine` (`HB/PhoneSignInPage.cs:195`) returns to the start after 10 s. That path is unchanged. Only the cap changes: at 5:15 the page asks the host again; a host still waiting (a spent link) draws the waiting page with a fresh count, an ended one draws the end. One page load per 5 min 15 s is not the 5-10 s flicker he ruled out.

## RULES (CLOSED; else a STOP question)
1. **`HB/PhoneSignInPage.cs` `Script`:** inside the cap branch, the load's target `HubPaths.Prompt` becomes `HubPaths.Phone`. Nothing else in the script; WaitLife, PollInterval, PollMargin and MaxPolls keep their values (5 min, 3 s, 15 s, 105); the count and cap still come before the reset call.
2. **Doc comments** that name the cap's target (`Script`'s summary `:151-159`; the class summary where it says so) say `HubPaths.Phone` and why (the host draws waiting again or the end). `ReturnLine` and `RenderEnded` unchanged.
3. **No public member** of `HB` added, removed, renamed or retyped (the Server compiles against it, at BASE and in X395's kit).
4. **`HB/README.md:31` only**, to the new cap target. Nothing else changes. **CLARIFICATIONS.md: this seat adds NOTHING.**

## CELLS (`HT/PhoneSignInPageTests.cs`)
- **P02** (`:96`): the exact script text, line `:126` becomes `"            window.location.href = '/panel/hub/phone';\n" +`. AMEND.
- **T04** (`:238`): renamed `T04_past_its_last_poll_the_script_goes_once_to_the_phone_page_before_any_reset`; `load` uses `HubPaths.Phone`; `Count(script, load)` is 2 (the cap and the image's load); the cap block literal with `load`; order check unchanged. REWRITE.
- **T05** NEW, after T04: `T05_the_script_never_names_the_start_page_and_every_ended_page_still_does`: `Count(script, HubPaths.Prompt)` 0; for every `PhoneSignInEnd` at Standard, `RenderEnded` holds `ReturnLine` once.
- CENSUS of every cell naming the cap or the start page (checklist rule 6), verdict in STATUS: P02 AMEND, T01 KEEP, T02 KEEP, T03 KEEP, T04 REWRITE; Server `ST/PanelPhoneSignInCellTests.cs` C07 compares the served script with `PhoneSignInPage.Script` by reference: KEEP (run in Step 5).
- **Mutants:** **mCapToStart** (`HubPaths.Phone` back to `HubPaths.Prompt` in the cap branch) red T04 T05 P02; **mCapStays** (the cap branch's load line removed, `return;` kept) red T04 P02; **mImageToStart** (the image's onload target to `HubPaths.Prompt`) red T05 P02. Reds PREDICTED.

## PLACES
**BASE** = S2's main. `<project>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2`; `<lane>` = `<project>/.tools/b2883b-x396`; `<clone>` = `<lane>/clone`; `<src>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s487/d2830/kit-tools-a` (READ-ONLY; copy `clone.py`, `heavy.py`, `hosted3.py`, `mutants_c3.py`, `words.py`); `<briefs>` = `<project>/1_Project_Definition/Briefs`. Branch `b2883b/x396-phone-page-keeps-checking`, push only it. Never `cd`.
**OWNED PATHS:** `git diff --name-status --no-renames <BASE>` = exactly `HB/PhoneSignInPage.cs`, `HB/README.md`, `HT/PhoneSignInPageTests.cs`, each `M` (`<lane>/gate/owned_x396.txt`). **X395 (kit B2883A) owns `src/Datasec.Suite.Server/` and `tests/Datasec.Suite.Server.Tests/` at the same time; the sets are disjoint. Any path outside `HB/` and `HT/`: STOP at once.**

## REFUSE AT ONCE (Step 0, before `<lane>` exists)
A Stamp slot unfilled or the last line not `READ-WHOLE-BY-TUESDAY: DONE`; a `<src>` sha256 not S6's; `<lane>` exists; `matching-refs/heads/b2883b` by GET not 0 (control `heads/b2836`: 4 at drafting); `<project>/.tools/dotnet/dotnet --version` not 10.0.404; a pane S3 does not allow; an `x396` name in `<briefs>` (your STATUS and kit copy aside).

## THE WORK
0. FIRST line of `<briefs>/2026-12-09_B2883B_X396_STATUS.md`: `PROGRESS B2883B-X396: PENDING`, within 5 minutes; REFUSE AT ONCE; `cp -n` this kit into `<briefs>`, `cmp`. Each step appends `WORKING: Step <n> <what> <clock>` (`date` in the same command).
1. **Setup.** `<lane>/{logs,scratch,_quarantine/locks,dotnet-home,gate,keep}`; tools; owned list; `commit-message-x396.txt` (subject `Phone sign-in page: past its last poll the page asks the host again, so a sign-in in progress keeps its printer page`; one body line naming T04, T05 and the host as the timer), sha256 in STATUS; `clone.py '<clone>' seat`; `switch -c` at S2. PRIOR WORK by GET: an open PR or another branch on an owned path: STOP; `git grep -n -F 'T05_' -- HT` empty (control `T04_`: one line). Re-print each WHY line by `grep -n`. BASE (HEAVY): locked restore, build, `HT` whole; Total (0: STOP).
2. **Tests first** (cells only; `HB` untouched): build `0 Warning(s)`; at BASE P02 RED, T04 RED, T05 RED (by its `HubPaths.Prompt` count), T01-T03 green; verdicts in STATUS. Any other red: STOP question.
3. **Rules 1-4.** Build `0 Warning(s)`; `HT` whole Total = Step 1 + 1, Failed 0; `git diff -U0 <BASE> -- HB/PhoneSignInPage.cs` shows the one script line changed plus comment lines only.
4. **Mutants** (`<lane>/scratch/mutants_x396.json`, sha256 in STATUS first; suite `hub`: project `HT/Datasec.Suite.Panel.Hub.Tests.csproj`, prefix `HB/`, cells every `PhoneSignInPageTests` label; path `HB/PhoneSignInPage.cs`; OLD from your tree, once each; NEW compiled once, an error a STOP question). ONE `run`, owner `'B2883B seat X396'`: 3 of 3 MATCH, undone equal; a DIFFER: STOP question.
5. **Chain** (`CI=true`, `-p:NuGetAudit=false` on every restore/build/publish; restore `--locked-mode`): `git add` the 3 by name; OWNED PATHS; lock files equal BASE; whole solution `failed: 0` (`TIMEOUT=1800`; it runs the Server cells against the new script); the four `ci.yml` publishes with `release_guard.py`; `unittest` 162; `repo_rules.py .` = S2's rules count.
6. **CHECKS:** OWNED PATHS by program (plant `src/Datasec.Suite.Server/README.md`: fires; quarantine); `gitleaks git --staged` clean (planted `ghp_` finds 1); `words.py` on added lines and message (`--control`: `CONTROL FIRED: 13 of 13`); non-ASCII bytes ADDED 0 (planted `\xc3\xbc` counts 1); CodeQL NOT RUN.
7. **Commit, push, hosted.** ONE commit `-F` the message file, configured identity only (no `git -c user.*`, no `GIT_*` identity); print `git log --format='%h %ae | %ce' -1`. GET main; moved with an owned path changed: STOP; else rebase (conflict: abort, STOP), Steps 3 and 5, then `STOPPED: NEEDS TUESDAY main moved to <sha40>: hosted numbers?`. Push by sha, no force. `hosted3.py <sha40> '<lane>/logs/hosted' --wait --total <S2 total + 1> --rules <Step 5's count> --skipped-linux 4 --skipped-windows 21 --unit 162 --floor 162 --hardened-scan --guard-linux 48 --guard-windows 49`. Red: STOP, never re-run.
8. **CONTEXT:** ~70% no new step; ~75% `<briefs>/2026-12-09_B2883B_X396_HANDOVER.md`, last line `HANDOVER B2883B-X396: next <step> | done <steps>`.
9. STATUS: per step, PRIOR WORK, READ LIST, CENSUS, 247, 204, DEVIATIONS, NOT RUN, FOR RECORDS (follow-ups: S5(a), the link's 12 minutes against the sign-in record's 10, `PhoneLink.cs:73,76` against `src/Datasec.Suite.Identity.Entra/EntraOptions.cs:94`, not built here; `src/Datasec.Suite.Server/README.md:307` names the old cap target until X395's Rule 8 or a records pass). **LAST LINE:** `READY B2883B-X396: <sha40>` | `STOPPED: NEEDS TUESDAY <q>` | `BLOCKED: <reason>` | the HANDOVER line.

## READ LIST, HEAVY, HOLDS
At BASE: `<project>/CLAUDE.md`; `HB/PhoneSignInPage.cs` whole; `HT/PhoneSignInPageTests.cs` 1-60, 90-260; `HB/README.md` 25-35; `HB/HubPaths.cs` 1-45; `<src>/mutants_c3.py` 1-40.
ONE OXPd slot via `<lane>/gate/heavy.py`. RECORDED, never a STOP: 247 (a Server cell at its 120 s bound), 204 (a lone red of `ContextTests.N08`/`.N14`, `ScanTests.S08`/`.S11`, `WriteTests.W05`, `Oxpd1WriteTests.V04`); a hosted red is a STOP. PR 269 may land (Identity.Entra only). No printer, Azure, deploy, relay or message to a human; never delete (quarantine); no B-number or seat id in the repo; STATUS via temp file and `os.replace`. **No history.md entry.**

## Questions with defaults
Q1 his 5-minute rule: (a) it bounds the QR nobody has used (the host's 5:00), and a spent link keeps the page while the person signs in, up to the host's AwayLife; this kit as written; (b) 5 minutes absolute whatever the phone does: this kit is not needed, STOP. Q2 a page that finds no entry at the cap draws 403 SignInAgain (no return line): (a) accept, the printer's own inactivity time-out takes it home since no reset runs; (b) STOP. Q3 a mutant compile error: (a) STOP question.

## Stamp
- (S1) STAMP: ____
- (S2) BASE (and hosted total and rules count if main moved): ____
- (S3) PANES AND SLOT: ____
- (S4) Q-ANSWERS: ____
- (S5) MODEL-AND-LEVEL: ____
- (S6) TOOLS-SHA (`<src>` files): ____
- (S7) HARD-STOP (start, push-by, READY-by, stop): ____

READ-WHOLE-BY-TUESDAY: ____
