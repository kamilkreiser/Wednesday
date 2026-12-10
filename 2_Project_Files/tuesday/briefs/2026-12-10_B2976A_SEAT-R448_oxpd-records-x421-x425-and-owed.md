From Tuesday, Datasec / OXPd_2, commission B2976. **STATUS is your channel and wrap** (no mail, no board). **What the product owner must do: a line `NEEDS KAM: <one sentence>`; never message him.** **MEASURED** = printed by drafter B2976; **NEVER RUN** = every write and Jira request.

# BRIEF B2976A | SEAT-R448 (records), OXPd 2: X421-X425 owed, B2968 tickets, C-382

**Outcome.** In order: CLARIFICATIONS (C-382), Jira (7 creates), BACKLOG (items 466-476; Notes on 303, 443, 462). **NO CODE, TEST, README, CONTRACT OR 02/03/05 BYTE, NO GIT VERB, GitHub write, printer, Azure, tenant or history.md entry.** Per file as R447: `cp -n` to `<lane>/before/`; build in `<lane>/work/`; prove with a copy of `<R447>/r447_prove.py`; temp file beside the target, `os.replace`; head compare in Python (not `cmp -n`); sha256 before/after to STATUS.

## PLACES
`<project>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2`; `<B>` = `<project>/1_Project_Definition/Briefs`; `<T>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs` (its tools in `<T>/../../tools`); `<lane>` = `<project>/.tools/b2976a-r448`; `<R447>` = `<project>/.tools/b2960c-r447`. CLARIFICATIONS = `<project>/1_Project_Definition/CLARIFICATIONS.md`; BACKLOG = `<project>/BACKLOG.md` (project root). STATUS `<B>/2026-12-10_B2976A_R448_STATUS.md`. `<KR>` = `<T>/../../tools/kam_rulings_today.sh` (ALWAYS `KAM_READ_MARKER='<lane>/tmp/marker'`); `<DQ>` = `<T>/../../tools/decision_queue.sh` (`show` ONLY). Main = `46522dcb28021c1a1ffbdf882fd57670449430db` (PR 286).

## MEASURED AT DRAFTING (sha256 first 16; re-measure; a move is not a STOP)
- CLARIFICATIONS `6005034d705222fc` 4394 lines, last C-381 (:4390); BACKLOG `fc1a5f3f31dd9d88` 3696 lines, top 465 (:3672): R447's after-hashes. 0 open PRs. `r447_prove.py` `d930ee38674759b7`, `r447_jira.py` `56e70d58df43e1fe`. Highest key in BACKLOG OXPD2-116.
- **Filed already (never twice):** 303 (Universal Print row Print and ticks, one form); 443 (shared printer; "an absolute panel lifetime"; OXPD2-100); 450 (bearer entry token; OXPD2-107); 462 (Server README 330 s; lines now 364, 377, 892-895, cited 343, 356, 871-873).
- **X425 gate** (`<T>/2026-12-10_B2973_verify/VERDICT-X425-B.md`, `-A.md`) at main: `PanelPhoneSignIn.cs` (PPS) :702 `RequestAborted`, :704 `catch (EntraException)` only, :722 `phone.Cancel`; `HubFrame.cs:43` script after content; `PanelAssets.cs` :29, :33 (space-only token test); PPS:483 130 chars, Panel `README.md:69` 124; `BrowserDisabled` at `PhoneSignInPageTests.cs:741`, `PanelPhoneMatchCellTests.cs:593`.
- **X424** (`<T>/2026-12-10_B2971_verify/`): X425 folded B M1, B m1, B m2, A m1 (method), A m2. Not: B m3 (`PhoneSignInPage.cs` :274 243 chars, :368 275; Hub `README.md:44` 217), A m1's rest (`formaction`, `formmethod`, `form=`). B M1 closed, B2973B try 1: "**M1 is closed** for taps made after the script has run."
- **FOR RECORDS:** X425 STATUS (i) Cancel live, (ii) aborted redeem, (iii) X424's (i), (iii) stand, (iv) back cache, (v) deny-list (= item 2, nothing new). X424 STATUS :62-64: (i) Universal Print, (ii) second tap (closed), (iii) no-`pick` POST ends Mismatch.
- **Universal Print** at main: `UniversalPrintLayout.cs:35` (`name="job"` on a submit button), read at `UniversalPrintRoutes.cs:163`; Server `README.md:63` "no job source is wired yet". **B2968** = `<T>/2026-12-10_B2968_PRINTER-SESSION-ANSWER.md` section 3; 02 = `1_Project_Definition/Design/02_architecture.md`.
- **X421** (`<B>/2026-12-10_B2966A_X421_STATUS.md` FOR TUESDAY): 1 answered by B2968; 2 fixed by PR 286; 3 "Datasec phone" at CLARIFICATIONS :4144; 4-6 operational. No item.
- **Card** `datasec-oxpd-test2-signin-clicks-1210`: `<DQ> show` rc 0, choice b, ruled_ts 2026-12-10T09:44:48; board row: no `note:`. CLARIFICATIONS: `test2` 0, `Authentication Policy` 0 (control `datasec-rd` 20).

## THE WORK
No `cd`. `python3 -I -B`; `gh` only as `GH_CONFIG_DIR='<project>/4_Credentials/.gh-config' gh api -X GET`. Clocks by `date`.
0. `date`; REFUSE AT ONCE; STATUS first line `RECORDS B2976A: PENDING` within 5 min; `cp -n` this kit to `<B>/2026-12-10_B2976A_R448_BRIEF.md`, `cmp`. Each step: `WORKING: <step> <clock>`.
1. **Read** `<project>/CLAUDE.md`, this kit, the sources above (ranges; never CLARIFICATIONS or BACKLOG whole). Re-measure each MEASURED line on raw GET at main.
2. **Partition (STOP-class).** `tmux list-panes -a -F '#{pane_id} #{pane_title}'` logged, again before each write; per S3.
3. **Board proof.** `<KR> 2026-12-10`, `<DQ> show <card>` into `<lane>/tmp/`. Python byte-compare: the 09:44 row's text after `: b`, space, U+2014, space = C-382's label, no `note:`; ruled_ts starts `2026-12-10T09:44:48`; option b's detail = C-382's quoted detail. Unequal: STOP.
4. **C-382** after C-381, verbatim (blank line between paragraphs):
   `## C-382` / `The product owner's tap on the lab test user's sign-in methods, on the live board on 2026-12-10 at 09:44:48, written by the records pass of 2026-12-10. He tapped b, "Give our OXPd login the right", on the card that told him the OXPd agent login could not change the lab tenant's sign-in methods (it holds no Graph permission; every policy read was refused, 403) and offered him six clicks in Entra. The option's detail: "You assign the Authentication Policy Administrator role or the Policy.ReadWrite.AuthenticationMethod permission to the OXPd agent login; a seat then makes the change. This widens what agents can do in the lab tenant". He added no note: the quoted words are the option's label, not typed text.` / `The coordinator's reading, nothing wider: the lab tenant only; it follows C-369 (the agent-held code). Whether the role or the permission has been assigned is not recorded here. Nothing is sent to any person.`
5. **Jira (WRITE).** `r448_jira.py` as `r447_jira.py`: login in-process BY NAME (`JIRA_BASE_URL`, `JIRA_EMAIL`, `JIRA_API_TOKEN`) from `<project>/4_Credentials/.env`, never printed or on argv; fake-Jira selftest first; every JQL `project = OXPD2 AND ( ... )`. Label search = exactly OXPD2-108 to OXPD2-116 (RELAYED from R447), phrase search per summary 0; else STOP. Create ONCE each for 466, 467, 468, 472, 474, 475, 476: Task, label `oxpd-gate-findings-2026-12`, nothing else; GET back EQUAL. Failure: no retry, `HANDOVER B2976A: jira <keys> | records <files done>`.
6. **BACKLOG**: ONE write after Jira, 463's sub-line form (Where at main; Symptom quotes the verdict line).
   - **466** Cancel during the redeem (X425 B m1, FOR RECORDS i-ii): PPS :722, :702, :704; a session may open behind the prompt, or an abort spends the code. Symptom records M1 closed (quote above). Fix: Cancel disabled with the numbers, or a redeem-aware `CancelAsync`; the abort catch of `UniversalPrintRoutes.cs:97`.
   - **467** a tap before the panel script runs is unguarded, every page (B m2). Fix: numbers drawn disabled, enabled by the script.
   - **468** no CI test executes the panel JavaScript (B i3; X425 iv). Fix: a JS-engine cell.
   - **469** `BrowserDisabled` reads class "a disabled b" as disabled (B i1); `formaction`, `formmethod`, `form=` ignored (X424 A m1). Jira none.
   - **470** tab-separated class tokens unmatched (B i2). Jira none.
   - **471** doc lines over 120 characters, the five above (X425 A m1; X424 B m3). Jira none.
   - **472** Universal Print row Print loses `job` the same way (X424 i): no tick gives 400, ticks release the ticked jobs; not 303; fix "before a job source is wired".
   - **473** a POST with no `pick` ends Mismatch (X424 iii); the product owner's call. Jira none.
   - **474** the panel cookie is not bound to the printer: a copy works from any client (B2968 gap 1, E16); see 443, 450.
   - **475** walk-away test row on the device (B2968 gap 3; 443 UNMEASURED).
   - **476** 02's drift, :372 "not cookies", :1321 "not built" (B2968 gap 6); a later docs lane.
   - Notes (`    - Note:`, not ticked): **443** gap 2 = its absolute lifetime (OXPD2-100); **462** README lines now 364, 377, 892-895; **303** see 472. **Tick nothing.**
7. **STATUS** (`os.replace`): Questions, BLUF, Step 0, PARTITION, MEASURED, RECORDS (M1 closed; X421), JIRA, OWED, NOT RUN, DEVIATIONS. **LAST LINE**: `READY B2976A-R448: C-382 | items 466 to 476 | notes 303 443 462 | jira <keys> | 0 code bytes | 0 GitHub writes` | `STOPPED: NEEDS TUESDAY <q>` | `BLOCKED: <why>` | `HANDOVER B2976A: ...`.
8. **Context** ~70%: no new step; ~75%: `<B>/2026-12-10_B2976A_R448_HANDOVER.md`, HANDOVER.

## REFUSE AT ONCE (before `<lane>` exists; `STOPPED: NEEDS TUESDAY <which>`)
- A Stamp slot unfilled, or last line not beginning `READ-WHOLE-BY-TUESDAY: DONE`; S6 or S7 neither HOLD nor WRITE.
- R447 STATUS last line not `READY B2960C-R447:`...; main not `46522dcb`; CLARIFICATIONS holds `## C-382`, or BACKLOG `466.`; `<lane>` exists; a `<B>` name with `B2976A`/`R448` or a `.tools` name with `b2976a` (case-blind); past S5's latest start; a pane S3 does not allow.

## PARTITION AND HOLDS
**Yours:** `<lane>/**`, `<B>/2026-12-10_B2976A_R448_*`, CLARIFICATIONS, BACKLOG (root; granted at the stamp), 7 Jira creates. **Not yours:** X419 (pane %2127, branch `b2960b/x419-oxpd1-soap-normaliser-namespaces`), X426 (lab redeploy), `src/`, `tests/`, READMEs, `1_Project_Definition/Design/**`, history.md, GitHub, board, mail, tenant. **Foreseeable breach: editing 02 or a README to "fix" 476 or 462. Any edit outside CLARIFICATIONS, BACKLOG, `<lane>` and STATUS: STOP.** Never open `3_Access_Keys/`; never delete `<lane>/_quarantine/`.

## Questions with defaults
- **Q-1** C-382: a = as frozen (a lab-tenant tap, like C-367, C-369); b = none (operational).
- **Q-2** gap 2: a = a Note on 443, no ticket; b = item and ticket.
- **Q-3** README 330 s: a = a Note on 462 (Jira none, as 462 chose); b = also in 476's ticket.
- **Q-4** history.md: a = none.

## Stamp
- (S1) STAMP: STAMP: STAMPED 14:32 AEDT 2026-12-10 by Tuesday s529; kit read whole with the Read tool, drafter report B2976 read (FOUND item 4). Records lane for the OXPd records owed from X421 to X425 and B2968; no code.
- (S2) Q-ANSWERS (Q-1 to Q-4): Q-ANSWERS (Q-1 to Q-4): Q-1 (a) C-382 as frozen: it records the product owner's own tap verbatim and says nothing about whether the role or permission was assigned; recording his ruling is not an agent seeking wider rights (workspace rule 4 stands: no seat requests, assigns or uses broader rights on this kit's authority). Q-2 (a) a Note on 443. Q-3 (a) a Note on 462. Q-4 (a) no history.md entry. All Tuesday s529's decisions (the drafter's defaults), not Kam's.
- (S3) PANES (live OXPd panes allowed beside): PANES (live OXPd panes allowed beside): at the stamp (tmux list-panes, read by Tuesday): %0 Tuesday, %2130 Datasec/OXPd2-X426 (lab redeploy: Azure writes through its tool, no repo writes; allowed beside), %1519 %1520 %2131 %2132 (no cockpit name, not seats; allowed). X419's pane %2127 is CLOSED (its branch b2960b/x419-oxpd1-soap-normaliser-namespaces is in gate; not yours). Any other OXPd pane appearing: STOP and ask.
- (S4) MODEL (`<project>/CLAUDE.md` line 7, C-56; level opus): MODEL (`<project>/CLAUDE.md` line 7, C-56; level opus): claude-opus-5-5, level opus.
- (S5) LATEST START AND HARD STOP (AEDT, absolute): LATEST START AND HARD STOP (AEDT, absolute): LATEST START 15:15 AEDT 2026-12-10; HARD STOP 16:45 AEDT 2026-12-10 (HANDOVER line).
- (S6) RECORDS (HOLD or WRITE): RECORDS (HOLD or WRITE): WRITE (CLARIFICATIONS C-382 and BACKLOG items 466-476 plus Notes on 303, 443, 462, as the kit says; tick nothing).
- (S7) JIRA (HOLD or WRITE): JIRA (HOLD or WRITE): WRITE (the seven creates for 466, 467, 468, 472, 474, 475, 476, once each, as the kit says).
- (S8) HASHES re-read at the stamp (CLARIFICATIONS, BACKLOG, `r447_prove.py`, `r447_jira.py`), main by GET: HASHES re-read at the stamp (CLARIFICATIONS, BACKLOG, `r447_prove.py`, `r447_jira.py`), main by GET: re-read by Tuesday at the stamp: CLARIFICATIONS 6005034d705222fc (4394 lines; C-382 0, C-381 1), BACKLOG fc1a5f3f31dd9d88 (3696 lines), r447_prove.py d930ee38674759b7, r447_jira.py 56e70d58df43e1fe: all equal to drafting. Main 46522dcb28021c1a1ffbdf882fd57670449430db by gh api -X GET. R447 STATUS last line begins READY B2960C-R447. If main moves AFTER your Step 0 (X419's gated branch may land), that is not a STOP: re-measure your cited lines at the new main and record the move.

READ-WHOLE-BY-TUESDAY: DONE 14:32 by Tuesday s529 (Read tool, whole kit)
