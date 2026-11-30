STARTABLE: YES

# B2331 DRAFTER REPORT (lane O, OXPd_2, seat R359), drafter in session for Tuesday s349, read-only toward the project

Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-11-30_B2331_SEAT-R359_oxpd2-records-prs-91-93-ceremony.md` (470 lines, sha256 `1961d70c...` at 16:42, 0 bytes above 126; 12 lines hold `____`: 11 slots plus the READ-WHOLE line). Sidecar `.measured` beside it: 91 claims, 91 measured (31 of them marked as instructions, not match literals), `stamp_check.py` rc 0. Frozen Jira program: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s349/d2331/r359_jira.py` (sha256 `ae890b89...`, SOURCES row 18). Scratch: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s349/d2331/`.

## BLUF
- **Recorded through PR 90 / C-144 / owed item 226** (R358's READY manifest; the three record files equal it 3 of 3 at 16:21:14). Unrecorded and in scope: **PRs 91, 92, 93** (the only merges after 90, `pulls?state=closed`; main = cac36555; open PRs 0), the **mock server's first deploy** (B2301; R358 did NOT record it: `oxpd2-mock-server-b2278`, `X129`, `B2278` read 0 in all three files), the **CA ceremony** (X138 READY run 2), **X140** (the CA's certificate onto the VM, gate B2330), and his OXPd rulings and words of 10:28, 14:20 and 14:36.
- **The kit writes:** 1 Jira create (TK-CER, Task, label `oxpd-kamil-action`, assigned to the account of all 8 earlier tickets with that label; no attachment, no secret); C-145 to C-153 (3 of his: the 10:28 ruling, the 14:20 tap, the 14:36 words; 6 Tuesday's notes: deploy, PR 91, PR 92, PR 93, ceremony, the certificate); tick of owed item 170 with a `Closed:` line; evidence under 137, 161, 164, 166, 171, 219, 223; new owed items 227 to 232 (three landings, deploy, certificate, ceremony); one history entry. Order: Jira, CLARIFICATIONS, BACKLOG, history.
- **MAIN MOVES:** M must equal cac36555 exactly at Step 2 and before 4a and 4d; any move is a STOP (X139 and X141 are live).

## Facts re-measured with instruments (drafter's, 16:21 to 16:42 AEDT)
- GitHub GET (OXPd `GH_CONFIG_DIR`, `gh auth status` logged-in count 1): PRs 91/92/93 each 1 commit, merged, squash one parent: fc6910ab (22:49:48Z), e65aed7d (01:07:51Z), cac36555 (01:42:08Z); files 6/7/11 (`pulls/<n>/files`, statuses 6M; 6M+1A; 10A+1M), +185-21, +256-21, +1464-1. Check runs at the squash: fc6910ab 6 success + `linux` cancelled (push run 46319942231, attempt 1, never re-run); e65aed7d and cac36555 7 of 7 success. Open alerts on main 0; alerts 4 and 5 dismissed. compare b9f496d9...cac36555 ahead 3 behind 0, 24 files; control cac36555...e65aed7d behind 1.
- Pointers at cac36555 by `awk NR==n` over raw downloads: EntraTokenRefresher.cs:53, EntraTokenClient.cs:71, LabFiles.cs:64, Oxpd1EchoVerb.cs:288, Oxpd1Onboarder.cs:74 and :132.
- Records: n 144 (headings 1..144 no gap), m 226 (1..226 no gap); LOCATE 170, 171, 137, 164, 161, 166, 219, 223, each exactly 1 and open. PRIOR WORK: every PR 91-93 sha, `pull request 9[123]`, `oxpd2-mock-server-b2278`, `490B695D` read 0 lines in each file (control `pull request 90` 1/8/4 lines).
- Dry build (`tools/dry.py`, by position, over byte copies): CLARIFICATIONS LF 2040 -> 2128 (+88), C 1..153; BACKLOG LF 1703 -> 1753 (+50, changed 1), owed 1..232; history LF 489 -> 497 (+8), R358's heading to line 11. Project scanner copy (sha256 `5e766b28...`, `cmp` equal): `scan_record` problems 0, bytes above 126 0, doubled words 0, 12-char runs 0, controls 1,1,1,1,1; `scan_jira` codes [] over the ticket.
- Jira (GET only, in-process token, never printed): census 85 (OXPD2-1..85); label `oxpd-kamil-action` 8 keys (56-61, 63, 64), all one assignee; that account assignable; 17 phrase searches (`r359_jira.py precheck`, 16:34:52-57) = drafting, the new items' phrases 0 issues, controls `skeleton` 7, `azbridge` [OXPD2-1]. `r359_jira.py selftest` `SELFTEST PASS 23 checks` (fake transport). `dry` 139-char summary, 7 paragraphs, codes 0.
- Quotes: 14 of 14 fragments (card titles, labels, details, ruled_ts, his 14:36 words, the two board notes) once in their prints and present in their texts. P-T: card ids 0, the Mac owner's name 0 (control 1 in row 16), assignee id 0, tenant/subscription prefixes 0.

## Chain-step inputs (MEASURED LITERALS rule 4)
| step | inputs | produced by |
|---|---|---|
| 0 | kit, sidecar, SOURCES rows 18/19, record files | BASE |
| 1 | r359_jira.py, scanner copy, kit copy | Step 0 |
| 2 | live files, R358 STATUS/manifest, GitHub, at-frame downloads | BASE / Step 2 itself |
| 2 | facts/fills.json | Step 2 (n, m) |
| 3 | fills.json, kit copy, before/ copies | Step 2, Step 0 |
| 4a | fills.json, slot JIRA WRITE | Step 2, stamp |
| 4b/4c | facts/keys.json (KEY-CER), LOCATE numbers | 4a, Step 2 |
| 4d | BL-NEW8 | 4c |

## D-decisions (drafter's)
- D1 One Jira create only; no comment on OXPD2-1 (Q2). Jira first so the records name the key (R358's Q7 precedent).
- D2 The X138 ceremony card (ceremony-actions-1500-1130) is ruled a at 14:53:06 in the store, AFTER the ceremony ended 14:51, and today's board read (16:22:57, `TAPPED-BUT-OPEN: none`) holds no row of his naming it: recorded inside C-147 as the coordinator's entry, not his word (Q4).
- D3 The hosted linux hangs go as evidence under 137 and the capture finding under 164, no new item (the commission's "do not duplicate").
- D4 The argv-secret finding (B2330 F5, B2301 m7) is carried in owed items 230 (deploy) and 231 (certificate) (Q6).
- D5 Hosted test totals at the squashes are not in any frozen text (RELAYED from Tuesday's daily note only; the seat reads check runs by GET).

## Q-questions for Tuesday (defaults assumed in the kit)
- Q1 Ticket summary `The product owner's action: ...` (earlier tickets begin with his first name; the project `scan_jira` refuses it). Default: as written.
- Q2 No OXPD2-1 note, no other Jira write. Default: as written.
- Q3 His 14:20 free-text row ("the changes look good ... thanks giving ...") read as HPSM-POC, not OXPd: no C-entry. Default: as written.
- Q4 The 15:00 card as the coordinator's store entry, not his ruling. Default: as written.
- Q5 B2310's unfilled run counts not quoted. Default: as written.
- Q6 Argv secret not its own item. Default: as written.
- Q7 Jira first. Default: as written.

## Conflicts found
1. **B2310_DIAGNOSIS.md still holds its drafter's unfilled placeholders** (`__RUNS__` x3, `__RUNS_TABLE__`, `__LAST__`, `__PALLFAIL__`, `__XUNIT1069__`): its "not reproduced in N runs" has no number. Never quoted.
2. **Gate B2323 (PR 92) wrote no FOR-RECORDS.md**: its points come from its VERDICT.
3. The store prints the 15:00 card's option as `[a] Doing it at 15` with detail `00:you run ...` (the label split at a colon), so no text quotes that label.
4. PR 93's review held its landing (M1) until main read green. It landed after e65aed7d read green, under Tuesday's 12:01 decision (daily note line 144). PR 92 landed while fc6910ab's linux was red. Both are written as the coordinator's choices.
5. At 16:34 the pane list showed only X139 (`%846`), no X141 pane, though the commission calls X141 live.
6. fc6910ab's red push run was never re-run (B2310 Q2 default), so main's last red stays in the record as such.

## UNMEASURED
Anything inside Azure, the VM, the vault or the ceremony image (all RELAYED from seats and gates); whether he has done step 11 or the four confirmations since 14:51 (the ticket assumes not, and Tuesday checks at the stamp); hosted totals at the squashes; the seat's own records helper (it writes it at Step 1); HOLD R and R2 on the live files; the real Jira create (only the selftest on a fake and precheck/dry on the real board ran).

## Outside the fences (disclosure)
- `kam_rulings_today.sh` (run as the commission asks) advances Tuesday's board read marker (`fleet/state/kam_read_tuesday`) as a side effect of a full read. That is a write in Tuesday's tree outside d2331.
- I read Tuesday's daily note `0_Brain/daily_tuesday/2026-11-30.md` (landing context for PRs 91-93) and the lesson file the commission names. No forbidden tree was read (no briefs_staged, scoreboard, `_ledger.md`, WEDNESDAY or FRIDAY).
- The Jira assignable-user list and the census hold person names. They were read into scratch only (`jira/assignable.json`, `jira/census.json`) and appear in no kit text.
- One project-side read beyond the commission's list: the R358 tool's `r358_jira.py` and the scanner `b1785.py`, both read-only (a cp of the scanner into scratch).
- No project write, no Jira write, no PR, no mail, no board post, no git verb in any project checkout, no cd, nothing deleted.
