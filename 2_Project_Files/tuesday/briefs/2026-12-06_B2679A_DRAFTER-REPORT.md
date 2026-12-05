STARTABLE: YES — kit B2679A (seat R424) writes C-311 and C-312, ticks 287 297 311 331 332 333 347 362, notes 280, files owed items 368 to 372 and writes one history entry; NO Jira request (JIRA NONE: neither landing moves a half of OXPD2-92); selftest 119/0 in 3 prototype lanes; stamp_check 76/76, rc 0.
SEAT READ LIST: 76654 bytes in all = `<project>/CLAUDE.md` 12166 + the kit 64488 (`wc -c`). Nothing else is read whole. Optional: C-310 by range (9 lines). A STOP can send the seat to a source; THE SOURCES gives each file's bytes and the line range to read.

# B2679A DRAFTER REPORT (commission B2679, Tuesday s436)

Drafted on 2026-12-06 from 04:25:06 to about 04:41 AEDT by an in-session read-only drafter (Opus). Scratch: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s436/d2679a/` (`<d>`).

## BLUF
- Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-06_B2679A_SEAT-R424_oxpd2-records-prs-202-203.md`. 64488 bytes, 339 lines, sha256 `69e7d01e6f2249c9c6382b1199f22cdf1e36c6fa2e273dfdccd880e1df75edc9`. Last line `READ-WHOLE-BY-TUESDAY: ____`. `grep -c -E '_{4}'` = 10 (nine slots and the READ-WHOLE line). The sidecar `<kit>.measured` sits beside it (76 lines).
- Tool: `<d>seat-tools/b2679a.py`, 1238 lines, sha256 `a0433338f8149c04e85a29b17520d9bb944b417477d68e9d5e267cc43682cebf`. Built from R423's b2675a.py (copied to `<d>gen/b2675a.orig-copy.py`, sha256 61a34f13..., the original untouched) by `<d>gen/splice.py` plus a new head and selftest. Changes:
  - **All Jira code removed** (fence, transport, `.env` login, `jira-check`, `jira`). The slot JIRA accepts only NONE; `write JIRA` is refused; a selftest case proves no Jira name is defined.
  - The pull-request check now reads the squash check-runs **by conclusion** (202: 6 success + 1 cancelled; 203: 7 success) and adds the two push runs by GET (47546177058 `cancelled` at 4cf4b2e7, 47546751145 `success` at f00bb7f2). A 202 read as 7/7 green, or with a failure in place of the cancel, is a STOP.
  - Last lines of the target items are pinned by sha256 (three of them share their first 150 characters).
  - 23 line facts and 13 counts over 15 repository files at f00bb7f2.
- Order: CLAR (C-311 PR 202, C-312 PR 203), then BACK (8 ticks with Closed lines; note under 280; new 368 to 372), then HIST (one entry, one bullet per PR). No Jira step.
- Size: one seat (no split). R423 ran the larger B2675A shape with its four writes in 13 seconds; my whole prototype sequence ran in about a minute.

## Facts re-measured (instrument, at the time)
- **Records pins** (`shasum -a 256` at 04:25:11): CLAR `7792d2bd...`, BACKLOG `c0f31bee...`, history `f10deafd...`. Each equals R423's after-hash (its STATUS Manifest). Sizes 757365, 1012276 and 274021 bytes, modified 03:43:42, :45 and :47. n 310, m 367, X 169 (the tool), so **C-311 and C-312 are free** (`grep -c -i -F C-311` 0 in all three files).
- **PR 202** (GET 04:25:41): merged 2026-12-06 04:09:27 AEDT as `4cf4b2e7`, head `2c5c0d5f`, one parent `dea675b3`, tree `247563cf` = head tree, 4 files +38 -41.
  - Check-runs 7: Analyze x3, secret-scan, rules and linux success; **windows completed cancelled**.
  - Push run 47546177058: `completed cancelled`, created 17:09:32Z, updated 17:15:38Z. `ci.yml` lines 14 to 16 set `concurrency: group: ci-${{ github.ref }}, cancel-in-progress: true`.
  - **So the run was cancelled, not failed.** C-311 and H-202 say so and never call it green.
  - B2677: GO WITH FINDINGS. Minor F1; Info F2 to F6.
- **PR 203**: merged 04:15:18 as `f00bb7f2`, head `10b20ba6` (made on dea675b3), parent `4cf4b2e7`. Tree `53aa5c02` ≠ head tree `f8cd20bb`. 9 files +54 -25.
  - 7/7 check-runs success; push run 47546751145 success.
  - B2678: GO WITH FINDINGS. Minor F1 and F2; Info F3 to F7.
  - main = `f00bb7f2`; open pull requests 0.
- **Sources** (`shasum`): ST286 `11ff1849...` (READY 2c5c0d5f; FOR RECORDS 180-186, OUTSIDE 163-166, as reported); ST287 `88796a56...` (READY 10b20ba6; FOR RECORDS 141-148, OUTSIDE 86-91); ST423 `153114cd...`; V2677 `3d51bc1f...`; V2678 `aa916543...`. Every reported handover fact matched the source.
- **At f00bb7f2** (gh raw):
  - **347**: panel module README lines 6 to 9 name the SharePoint scan page (7), the Teams scan page and the new-email form (8) as served. Not built (95 to 97) names no served route (`host routes of the SharePoint` 0). This matches ServerHost.cs 208 to 217, so **every sentence holds: TICK**.
  - Module README `switch` 0 (control: OneDrive README `switches it off` 1), so 297's half is still owed. Line 90 `no page writes it yet` is stale. Lines 95 and 96 now hold (PR 202 fixed them; B2678 F6 agrees).
  - **362**: SharePoint README lines 5 to 7 say the host serves the scan page (S6) with its form post. `no route of the host` 0 (Teams and Mailflow 0 each). Not built no longer names the route. So **362 is ticked by PR 203**. The S5 and S6 restyle items (column chooser, file-name field, preview) remain at lines 76 and 77.
  - **361**: the Server README is byte-equal to its dea675b3 read (`e219aace...`), with `sharepoint/scan` 0. **Neither PR touched it**: it stays open and is named in C-312 and history.
  - `SharePointStrings.cs` `AllSites` 0 (control `AllLibraries` 2).
  - `SharePointPageTests.cs:248` `Assert.Equal(14, keys.Length);`.
  - `JobSpool.cs:235` `The host calls it.`.
  - Hub README line 6 names `HubPaths.Prompt` and not `oxpd1/signin`. `SignInRoutes.cs:35` defines `/oxpd1/signin`, `:140` renders the SignInPrompt, and `ServerHost.cs:193` maps it.
  - `SharePointRoutes.cs:529` holds the 15+15 digit pattern.
- **OXPD2-92** (GET 04:26:21): Backlog 10052; comments 41663, 41715 and 41771 (R423's).
  - Its Done-when needs the routes served once each app's pages are restyled into v2, plus the profile per printer, plus cells.
  - Neither PR serves a route or restyles one of its three apps' pages; OneDrive is not one of its apps.
  - So **no half moves: JIRA NONE**.
  - Control: OXPD2-99999 answered 404.
- **BACKLOG searches** (case-blind, control `OXPd` 718):
  - `StartPath` 0; `oxpd1/signin` 4 (items 225, 313 and 341, other subjects).
  - `no page writes it yet` 0; `switch-off` 4 (item 297 itself).
  - `fraction` 0; `15 digits` 1 (item 363, the code limit, not the README sentence).
  - `SP11` 0; `AllSites` 3 (items 327 and 333).
  - `JobSpool.cs` 0; `host calls it` 0.
  - **None of the five new items is already held.**

## What I ran
- Prototype lanes, each with `B2679A_PROTO` set and run against copies of the live records:
  - **proto0** (WRITE): selftest, check (real GitHub GETs), build, then write CLAR/BACK/HIST, each followed by check and build again ("BUILD AGAIN: EQUAL"). Then the prefix cmp and both probe cmps (rc 0), `write HIST` again (refused), `write JIRA` (refused) and manifest.
  - **proto-hold** (HOLD): selftest, check and build OK; `write CLAR` refused with `slot RECORDS is HOLD`.
  - **proto-final** (the placed kit): the full sequence. Its CHECK and BUILD lines are equal to proto0's (`grep -F -x` 1 each). Its BACKLOG and CLAR are cmp-equal to proto0's.
- Every lane printed `SELFTEST: 119 cases, 0 FAIL`.
- Build results:
  - CLAR probe `27523487832d`, BACK `1d5cb87f4308`, history probe `31780517fd76`. 69 record lines scanned, 0 problems, by the project's `scan_record` (copy of `b1785.py`, sha 5e766b28) plus the card-id and IPv4 rules.
  - Headings at 3808 (C-311) and 3818 (C-312).
- STOP-class checks fired on prototype output in the selftest:
  - the frozen table;
  - slot JIRA WRITE;
  - source plants, plus 8 repository-line and count plants (including 361 touched and a switch-off already present);
  - wrong parent, tree (both ways), head, 202 read as green, a failure instead of the cancel, 6 runs, and each push run's conclusion;
  - misplaced Closed lines (8) and the misplaced note; ticks not made; 280 ticked; 361, 363 and 289 ticked; new items ticked; already ticked;
  - each of the 10 last lines;
  - the BACKLOG search plants; PRIOR plants;
  - card id, IPv4, coordinator path, a name with underscores;
  - state, order, `write JIRA`, the atomic write, BASE, and the date/lane/HOLD refusal.
- `stamp_check.py --init`, then I filled the sidecar, then `stamp_check.py <kit>`: **76 claims, 76 measured, rc 0**.
- A name scan of the kit (underscore-aware, control `_by_kam_` fired 1): 0 names, 0 card ids.
- Reads, in bounded form:
  - The commission, B2675, B2665, B2656 and DRAFTER_RULES whole. B2665 and B2656 were read after the kit was placed; neither adds a limit the kit breaks. The kit writes nothing in the project; it uses `decision_queue.sh` in no form, and the sidecar sits beside the kit.
  - The model kit B2675A whole (the stamped copy, 79515 B, required as THE FORM), its drafter report, the tool b2675a.py whole (to adapt it) and R423's STATUS whole (12 KB).
  - X286 STATUS: lines 1-14, 24-33, 48-145 and 157-194. X287 STATUS: lines 1-13, 20-67 and 80-157.
  - V2677: lines 15-24 and 52-99. V2678: lines 1-8 and 18-158.
  - BACKLOG items 280, 287, 297, 311, 331, 332, 333, 347, 361 and 362 by an item-range program.

## What I did NOT run
- No Jira POST and no Jira code in the tool. No az, no build, no test of OXPd code, no git verb in a project repository.
- No write in the project, GitHub or Jira. No `decision_queue.sh` and no `kam_rulings_today.sh` (RULINGS-NEW is a stamp slot).
- No lane opened under `<project>/.tools/`. No tmux seat command; the drafter only listed panes.

## D-decisions
- D1: JIRA NONE, and the Jira code removed rather than left dormant. A tool with no Jira path cannot write by mistake. A WRITE needs a re-draft with R423's fence (Q7).
- D2: one C-entry per landing (C-311, C-312) and one history entry with one bullet per PR (R423's Q1 form, as the commission says).
- D3: ticks follow the items' own texts:
  - 347, 362 and 333 by what now holds.
  - 332 with F1 carried to 368, and 311 with F2 named (R423's 342/361 form).
  - 297 for its app part, its module half into 369 (R423's 301/367 form).
  - 331 on the form built (R423's 345 form).
  - 287 whole: both of its parts have landed.
- D4: one item per README file:
  - Hub README → 368 (B2677 F1).
  - Panel module README → 369 (297's half and lines 89 to 91; 95 and 96 hold).
  - SharePoint README → 370 (B2678 F2).
  - The SP11 cell → 371 (B2678 F1).
  - `JobSpool.cs:235` → 372 (code text).
- D5: Info rows are notes in the C-entries, plus the Closed lines of 311 (B2677 F2) and 287 (B2678 F3).
- D6: the selftest reads my saved raw reads (sha-checked), while `check` re-reads the same files by GET (the model's practice).

## Q-questions for Tuesday (each default assumed in the kit; the kit's Q1 to Q8)
- Q1: 347. Default: TICK (every named sentence holds at f00bb7f2).
- Q2: 297. Default: TICK for its app part; the module sentence goes into 369.
- Q3: 331. Default: TICK on the form built (its prescribed wording was overtaken by PR 200); F2 goes into 370, `JobSpool.cs:235` into 372.
- Q4: 287. Default: TICK (the list part by 203 with 193's shell rule; the reading part by 191).
- Q5: 332 and 311. Default: TICK each; F1 goes into 368, and F2 is named in 311's Closed line.
- Q6: Info rows. Default: notes. Candidates for items: B2677 F3 and B2678 F5.
- Q7: Jira. Default: NONE, with no comment on OXPD2-71, -78 or -90, the keys of the ticked items 311, 287 and 331.
- Q8: 280. Default: a note.

**8 Qs (none STOP-class).** The closed list fits one seat, so there is no split Q.

## The closed list, verdicts
1. Ticks:
   - **347 TICK**, **332 TICK**, **311 TICK** (PR 202).
   - **333 TICK**, **331 TICK** (form built), **297 TICK** (app part), **287 TICK** (PR 203).
   - **362 TICK** (measured true at f00bb7f2).
   - **280 open, with a note.**
2. History and C-entries: **one entry, two PR bullets**; **C-311 (202), C-312 (203)** (n = 310). C-311 records the cancelled run 47546177058 as cancelled, not failed.
3. Gate findings:
   - B2677 F1 → **368**.
   - B2678 F1 → **371**; F2 → **370**.
   - B2677 F2 to F6 and B2678 F3 to F7 are notes.
4. READMEs and code text: module README **369**, Hub README **368**, SharePoint README **370**, `JobSpool.cs:235` **372**. 361 is untouched by both PRs and stays open.
5. Jira: **NONE**.

## UNMEASURED
- The seat's pane and `$TMUX_PANE`.
- Whether main moves before R424 runs. That gives a NOTE, not a STOP; the repository lines are pinned to f00bb7f2 by ref.
- That the windows cancel of run 47546177058 was caused by f00bb7f2's push. The timing (updated 17:15:38Z, 20 s after the 17:15:18Z merge) and ci.yml's `cancel-in-progress` support it, but I did not read the run's cancel event itself.

## Candidates (outside the closed list; not in the kit)
- X287 OUTSIDE (ii): at Large, the name's 420 px right edge (`PanelStyle.cs:174`) stays. It was part of item 287's Where (line 173), but not of its owed change.
- X287 OUTSIDE (iii): the SharePoint, Teams and Mailflow lists write no `lst` class.
- B2677 F3: no cell checks that the 14 hub pages per profile differ.
- B2678 F5: the OneDrive README's `lst-full` sentence can be read as applying at Large only.
- B2678's inferred note: PR 203's own pull_request run tested a merge with dea675b3, not 4cf4b2e7. Main's f00bb7f2 run (7/7) covers both changes together.

## Outside-the-fences disclosure
- I placed the kit with `cp -n` from `<d>gen/kit_final.md` (cmp rc 0), not with the Write tool, because it was assembled by `gen/assemble.sh` with its frozen table generated.
- The sidecar was written by `stamp_check.py --init` and then by my own `<d>gen/sidecar.py` (temp file + `os.replace`, twice: the second pass corrected three lines to exact measured counts).
- I wrote this report with Write.
- The project `.env` was read only in-process by key name (`<d>jira_get.py`, copied from `<d>`'s s435 sibling). No credential was printed.
- Hooks refused two Bash calls before they ran: a `======` separator, and one call that held a stray `cd`. Neither wrote anything.
- One count helper crashed (TypeError) before printing and wrote nothing; I re-ran it fixed.
- GitHub reads were `gh api -X GET` under OXPd's own `GH_CONFIG_DIR`: PRs 202 and 203, 4 commits, 2 check-run lists, 2 runs, ci.yml, main, open pulls and 15 raw files.
