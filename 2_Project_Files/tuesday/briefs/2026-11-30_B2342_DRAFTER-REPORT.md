STARTABLE: YES

# B2342 DRAFTER REPORT (OXPd_2 records RE-COMMISSION of B2331; seat R363), drafter in session for Tuesday s350, read-only toward the project

Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-11-30_B2342_SEAT-R363_oxpd2-records-prs-91-95-ceremony-s4.md` (631 lines, 147082 bytes, sha256 `be32eeeb...` at 18:42; 0 bytes above 126; 12 lines hold `____`: 11 slots plus the READ-WHOLE line). Sidecar `.measured` beside it: 104 claims, 104 measured (29 of them marked as instructions, not match literals), `stamp_check.py` rc 0. Frozen Jira program: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s350/d2342/r363_jira.py` (sha256 `b61f8338...`, SOURCES row 18). Scratch: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s350/d2342/`.

## BLUF
- **B2331 is superseded and must never be launched.** Checked: no `.pre-stamp` beside it (`ls` rc 1), no `.tools/b2331-r359`, no B2331 STATUS in the project (`ls` rc 1 each). The kit makes either one a REFUSE 4, and Stamp slot PREDECESSOR asks Tuesday to confirm both are absent.
- **Recorded through PR 90 / C-144 / owed item 226**, read from the live files at 18:26:07. All three record files are equal to R358's READY manifest (3 of 3). B2331's "through 90" pointer still holds: nothing was written after R358.
- **In scope:** PRs 91 to 95, the only merges after 90 (`pulls?state=closed`, merged_at set). **Main is ee89ecfd** (one parent 0fd92a55). Open PRs: 0. Also in scope: the mock server deploy (B2301) and its certificate (X140, gate B2330), the CA ceremony and its step 11 second copy, and the S4 work of X142 and X143, which no gate has reviewed. Also his OXPd board rows of 10:28, 14:20 and 14:36, 17:57 to 18:07, and the two taps of 18:08.
- **What the kit writes:**
  - **Jira:** 1 create, TK-CER (Task, label `oxpd-kamil-action`, assigned to the account of all 8 earlier tickets with that label). It now reports step 11 done and asks only for the 3 Terminal lines and the passphrase check.
  - **CLARIFICATIONS:** C-145 to C-159. Six are his: the 10:28 ruling, the 14:20 tap, the 14:36 words, the 17:57 to 18:07 words, and the 18:08 taps lab a and key b. Nine are Tuesday's notes: the deploy, PRs 91, 92 and 93, the ceremony, the TLS change, PRs 94 and 95, and S4.
  - **BACKLOG ticks:** **2 ticks**, items 170 and **163**. Item 163 is new: PR 92 ended it, and B2331 left it open.
  - **BACKLOG evidence:** 8 evidence lines, under 137, 161, 164, 166, 171, **174**, 219 and 223.
  - **BACKLOG new items:** 227 to 235 (5 landings, the deploy, TLS, the ceremony, S4).
  - **History:** 1 entry.
  - **Order of writes:** Jira, then CLARIFICATIONS, BACKLOG, history.
- **MAIN MOVES:** M must equal ee89ecfd exactly at Step 2, before 4a and before 4d.

## Facts re-measured with instruments (drafter's, 18:26 to 18:42 AEDT)
- **GitHub GET** under the OXPd `GH_CONFIG_DIR` (logged-in count 1):
  - PRs 94 and 95 are 1 commit each, squashed with one parent: 0fd92a55 (05:46:29Z) and ee89ecfd (06:08:09Z).
  - Files: PR 94 has 5 (2M 3A, +92 -10); PR 95 has 2 (2M, +32 -2).
  - Check runs: 7 of 7 success at 0fd92a55 and at ee89ecfd. 91 to 93 are as B2331 had them (fc6910ab linux cancelled).
  - `compare b9f496d9...ee89ecfd`: ahead 5, behind 0, 31 files. Control `ee89ecfd...0fd92a55` reads behind 1.
  - Open alerts 0; alerts 4 and 5 dismissed.
- **Pointers at ee89ecfd (F-1 to F-14), by `awk`:** 14 of 14 fragments are inside their lines; 0 of 14 controls match. F-1 to F-6 sit in files byte-equal to B2331's cac36555 copies (5 of 5 `cmp`). Pinned hashes: main.bicep `a9dc3f6a` (the S4 pin), ci.yml `86efade3` (B2338's AFTER).
- **Records:**
  - n = 144 and m = 226.
  - LOCATE: 10 of 10 prefixes match exactly 1 open item each.
  - PRIOR WORK patterns (PRs 91 to 95, the 5 squash shas, the deploy names, `azbridge-config`, `OXPDKEYS`): 0 in each file. The `pull request 90` control reads 1, 8 and 4.
- **Dry build** (`tools/dry2.py`, by position):
  - CLARIFICATIONS: LF 2040 to 2200 (+160), C 1 to 159.
  - BACKLOG: LF 1703 to 1776 (+73, 2 changed), owed 1 to 235.
  - history: LF 489 to 497.
  - Project scanner copy (`cmp`-equal, `5e766b28`): problems 0, bytes above 126 0, doubled 0, run12 0. `scan_jira` codes [].
- **Jira** (GET only): census 85; the label reads 8 keys with one assignee.
  - `r363_jira.py precheck`: 25 phrases, `new_since_drafting []`, rc 0.
  - `selftest`: `SELFTEST PASS 23 checks`, rc 0.
  - `dry`: 138-character summary, 7 paragraphs, codes 0.
- **Quotes:** 33 of 33 fragments (titles, labels, details, recommendations, ruled_ts, his rows) appear once in their prints.
- **P-T:** 0 hits for each of 13 forbidden values (card prefix, the Mac owner's name, the assignee id, tenant, subscription, app and object id prefixes, address fragments). Controls: 13 of 13.
- **P-COPY:** the coordinator's NAS line (14:54) and OXPDKEYS line (18:08) each read 1 time with sha256 `719ac6d3...`. Controls read 0.

## Chain-step inputs
| step | inputs | produced by |
|---|---|---|
| 0 | kit, sidecar, SOURCES rows 18/19, record files | BASE |
| 1 | r363_jira.py, scanner copy, kit copy | Step 0 |
| 2 | live files, R358 STATUS/manifest, GitHub, at-frame, row 32 | BASE / Step 2 |
| 2 | facts/fills.json (C-1, C-4, C-11, N6) | Step 2 |
| 3 | fills.json, kit copy, before/ | Step 2, Step 0 |
| 4a | fills.json, slot JIRA WRITE | Step 2, stamp |
| 4b/4c | facts/keys.json, LOCATE numbers | 4a, Step 2 |
| 4d | BL-NEW8 | 4c |

## D-decisions
- **D1 (B2331's D1, D3, D4 and D5 stand).** Jira first; one create.
- **D2 (changed by a new fact).** The 15:00 card is still the coordinator's entry, not his word. But the daily note's 14:53 line says it was "ENTERED FROM KAM'S TERMINAL WORDS", so C-W1436 now says that.
- **D3 (new).** Item 163 is ticked. PR 92's title and review show the echo now reads its credentials file once.
- **D4 (new).** S4 is recorded from the seats' STATUS, marked "no review at this pass", with the review owed in item 235 (Q8).
- **D5 (new).** The program was rebuilt from B2331's template copy. The 48-line diff covers only names, the tools folder, fills (C-1, C-4, C-11, N6), FROZEN and PHRASES (25).

## Q-questions for Tuesday (defaults assumed in the kit)
Q1 to Q7 are as in B2331, adapted. Defaults are as written.
- **Q1:** the ticket still files the 3 Terminal lines and the passphrase check. Alternative: no ticket if you hold those as answered.
- **Q8:** record S4 before its gate. Default: yes.
- **Q9:** his 17:57 to 18:07 words get one C-entry, with your acts as relayed context. His 14:57 terminal words are paraphrased, not quoted. Default: as written.
- **Q10:** item 163 is ticked rather than given evidence only. Default: tick.

## Conflicts found
1. B2331 missed item 163, which PR 92 ended.
2. B2331's ticket assumed step 11 was not done. In fact the NAS copy was hashed at 14:54 and he said "skip the USB" at 14:57, both before B2331 was drafted. The stick copy followed at 18:08.
3. Kits B2337 and B2339 each asked for one G1 gate. None exists: `grep -l` rc 1, with control X141 found in 2 verdicts.
4. Your daily note quotes his 18:03 row with two spaces after "inserted."; the board print has one. The text follows the print.
5. His key tap (b) went against your recommendation (a). The text says so.
6. B2310 still holds its unfilled placeholders (3 `__RUNS__`).

## UNMEASURED
- Anything inside Azure, the VM, the vault, the NAS or the stick (relayed).
- Whether he has since sent the 3 Terminal lines.
- Any ruled OXPd card newer than 14:53 other than the two read: `list` is forbidden to me, and slot RULINGS-NEW is yours.
- The seat's own helper.
- The real Jira create.

## Outside the fences (disclosure)
- I ran `kam_rulings_today.sh` with `KAM_READ_MARKER` pointed at my scratch, so your read marker was not advanced.
- I read your daily note: the PR 94/95, X142, X143, ceremony and 17:59 to 18:26 lines.
- I read X142's and X143's STATUS files, which print tenant, subscription, app and object ids and addresses. None is copied into any text.
- I read only `BOARD.md` and `ledger.json` from their lanes.
- I wrote the kit by `cp -n` of my scratch build (`cmp`-equal), not with the Write tool. The sidecar was written by `stamp_check --init` and my `sidecar2.py`.
- I did not touch fleet/state/s350/d2341 or any B2341 file.
- No project, Jira, board, mail or PR write. No git verb in any checkout. No `cd`, nothing deleted.
