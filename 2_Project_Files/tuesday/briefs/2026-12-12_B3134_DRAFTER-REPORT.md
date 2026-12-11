STARTABLE: YES once Tuesday fills S1 to S8 (S1 now also carries the 10:24 email text, 51 bytes, from its message record) and answers Q-5; the merged state is written in, so landing lane A before the seat runs no longer forces a re-draft.

# DRAFTER REPORT B3134: kit B3134A (re-draft of B3118A), seat R461, HPSM-POC records for layout lane A

Written 2026-12-12 10:34:43 +1100 (clock by `date` in the writing command). Re-measured 10:29:12 to 10:33:12 AEDT.

## RE-MEASURED (moves first)
- **MOVES since 02:42: none in any repository or records file.** The only move is a non-HPSM pane id: the OXPd pane was %2333 at 02:31 and is %2360 now (Datasec/OXPd2-X498); the harness shells are now %2361 and %2362. There is still no HPSM pane (case-blind count 0; control: the %0 Tuesday line is printed). Two trivial changes in where things print: kam_msgs.sh 60 now prints the 15:24:49 row at line 75 (was 91) because the window scrolled; its text is unchanged.
- Records main is 13d5ab45394274c3a34205d094dedda086a63038 (parents 2ea19503,13fda205, PR 215). Open analysis PRs: 0 (control: state=all lists 215 closed). records/b3118 refs: 0 (control: records/ gives 226).
- Code main is 3422c69befe54847bb46d155812a963bc96d3c4e (#339). Open code PRs: 0 (control: state=all lists 339/338/337, merged). PRs with head b3053a/x467-hpsmpoc-layout-lane-a (state all): 0. The branch ref reads a8839552b84fa4fa90bffe25af61d9b08d6302b1. compare 3422c69b...a8839552: ahead 3, behind 0, 29 files.
- CLARIFICATIONS raw: 2233318 B, 6578 lines, sha256 ed30d3d208e4ba00, ends in LF, 4786 bytes over 126. 393 headings; the last is `### C-393` at line 6569. `### C-394`: 0 (control `### C-393`: 1).
- SETUP_RUNBOOK: 3934 B, 15 lines, sha256 9a4501b905ba37c7, 53 bytes over 126. Row 11 is at line 15; `| 12. ` gives 0.
- BACKLOG: 611067 B, 3672 lines, sha256 f5621904215e075a.
- design-system.md: lines 13 and 113 hold their PROBES spans.
- PRIOR WORK greps: all as at 02:42, plus `b3134` 0/0/0/0. Controls: font 14, HPSMPOC-510 8, qqzzxx9 0.
- README.md: equal at CM and LH (cmp), 14177 B; line 172 is the AD-06 row.
- Every code PROBE line was re-read at its sha and holds its span: brand.css 22 at CM; brand.css 3/24/25, fonts.ts 2/3/4, PageHeader.test.tsx 69/72 and visual-round.spec.ts 356 at LH.
- The tree at LH is not truncated: 1867 entries, 1 licence path (the reporting OFL file), 8 .ttf.
- The six blob shas equal the attached files (6/6 True). Sizes and sha256 prefixes are as in A1. Name-table records 0 and 13 hold A1's two quotes on all six.
- Builder's record: 127 lines, sha256 86f5c98698b66b3c, last line READY ... a8839552...
- Read-list wc -c: 4947 / 13551 / 11006 / 7028.
- The hold says until=2027-01-15.
- kam_rulings_today.sh 2026-12-11: line 12 is 15:24, line 13 is 15:50 (the plan card).
- kam_rulings_today.sh 2026-12-04: line 6 is 12:41. The README two-space form is found once.
- VERDICT spans: 1 and 1.
- Lane/brief names matching r461|b3118|b3134 in .tools and in Briefs: 0 and 0 (controls b1723 1, b3107 3).
- Sidecar: `...-approved.md.measured`, 29 of 29 claims measured; stamp_check.py rc 0 (launch mode). Read list: 70615 B (kit 34083 B).

## CHANGES (26 replacements, each asserted found exactly once in B3118A; everything else byte-equal; kit 30351 -> 34083 B, 131 -> 135 lines)
1. **Line 1, provenance.**
   - Old: `commission B3118 (records for layout lane A).`
   - New: `commission B3134 (re-draft of kit B3118A, records for layout lane A, after the product owner's email of 2026-12-12 10:24 AEDT; the seat's lane, STATUS, BRIEF copy and record lines keep the name B3118A).`
   - The MEASURED clause adds `every line re-measured by drafter B3134 at 10:29-10:33 AEDT 2026-12-12`.
   - Forced: the kit's identity, and the commission's "same seat id, same lane folder".
2. **Header.**
   - Old: `# BRIEF B3118A | ... 15:24:49 request into CLARIFICATIONS`
   - New: `# BRIEF B3134A | ... 15:24:49 request and his 2026-12-12 10:24 email approving the layout into CLARIFICATIONS`
3. **SOURCES.** A new line `S-K3: the product owner's email of 2026-12-12 10:24 AEDT (his reply to the mail that sent him the layout's before and after screens), RELAYED through S1 (the mail is Tuesday's, not yours).` (item 5)
4. **MEASURED.**
   - The code line adds `pull requests with head <LH> (state all) 0`.
   - The Board line adds that B3134 re-ran kam_msgs.sh at 10:30 with the same result.
   - A new Email line (RELAYED; drafters read no mail): the text is 51 bytes; SPF/DKIM/DMARC each pass; the card is open (`choice=None`).
   - The Panes line is replaced with the 10:29:53 values; the old %2333 is named as a non-HPSM move. (item 6)
5. **Step 1 exceptions.**
   - Old: `EXCEPT: a pull request opened with head <LH> (fills <<PRSTATE>>, below). Records main moving, code main moving, or the branch ref moving is a STOP.`
   - New: also allows that PR merged. In that state only, code main may read its `merge_commit_sha` when that commit's parents are exactly CM then LH, and the branch ref may be absent. Compare, cmp, tree and blob checks stay at the fixed CM/LH. Any other code main move is a STOP.
   - Forced by item 2: the merged state moves code main, which B3118A made a STOP.
6. **Step 3, quotes.**
   - Old: `A1's two board quotes equal S1's texts byte for byte;`
   - New: `A1's two board quotes and its email quote equal S1's texts byte for byte (the email quote is 51 bytes, two spaces after its first full stop);` (item 5)
7. **Step 3, PRSTATE table.**
   - Old: two states (`no pull request is open` / `pull request <n> is open with that head, not merged`).
   - New, three states, with the main-reads sentence moved into the state:
     - none: `no pull request is open for it, so nothing of it is merged and code main still reads the system stack at brand.css line 22`
     - open: `pull request <n> is open with that head, not merged, so code main still reads the system stack at brand.css line 22`
     - merged: `pull request <n> merged that head into code main as merge commit <first 8 of merge_commit_sha>, so on main the superseded reading no longer stands` (one closed PR, merged_at set, head sha LH, code main = its merge_commit_sha with parents CM,LH)
   - Any other state is a STOP. (item 2)
8. **Step 4a.**
   - Old: `6590 lines`. New: `6591 lines`.
   - The C-394 heading stays at line 6580. Measured by sim in all three states: 394 headings, C-393 1, prefix True, +7405..7415 B. Runbook: 16 lines, row 12 at line 16, +974 B.
9. **A1 count.** `11 lines` -> `12 lines`.
10. **A1 title (item 3).**
    - Old: `the six self-hosted font files of the v2.7 design are on the layout branch only, held to UAT, their licence not settled; nothing merged, nothing deployed`
    - New: `the six self-hosted font files of the v2.7 design come with the layout change his email of 2026-12-12 approved, held to UAT, their licence not settled; nothing deployed`
    - "on the layout branch only" also went: it is false in the merged state.
11. **A1 line 2 (mandated record line).** Adds `his email reply of 2026-12-12 10:24 AEDT as relayed from the mail service's message record,` to the source list. Forced: the entry now quotes it.
12. **A1 new bullet (item 1), after the request bullet:** `- **The approval of the layout (verbatim; email, 2026-12-12 10:24 AEDT, the product owner's reply to the email that sent him the before and after screens of the layout change; not the live board).** "Thank you for the screens.  Go ahead with the build" Its authorship was checked by the mail service's SPF, DKIM and DMARC results, each a pass. This entry reads it as approval of the layout as shown in those screens; it is not read as approval of a deploy, and it is not a ruling on the font licence.` It holds no message id, address or header value.
13. **A1 "Where it stands" (item 2).**
    - Old: `On the layout branch only: head a8839552, 3 commits ahead of code main 3422c69b and 0 behind; <<PRSTATE>>. Main still reads the system stack at brand.css line 22. Nothing is merged and nothing is deployed by this entry; on main the superseded reading stays in force until that branch merges, and a merge waits for the product owner's decision.`
    - New: `The layout change is the layout branch, head a8839552, 3 commits ahead of code main 3422c69b and 0 behind; <<PRSTATE>>. The product owner's email of 2026-12-12 10:24 AEDT approved the layout as shown in the screens; a merge into code main follows its checks and is never made by this entry. Nothing is deployed: this entry deploys nothing, and the email is not read as approval of a deploy.`
14. **A2 (item 4, forced, Q-5 default a).**
    - Old: `(on the layout branch head a8839552 only; not on code main 3422c69b)`
    - New: `(on the layout branch head a8839552; not on code main 3422c69b)`
    - "only" is false in the merged state. The licence hold text is untouched.
15. **A3 BLUF.** `(head a8839552, not merged)` -> `(head a8839552)`. Forced: false in the merged state. A3 is STATUS-only text.
16. **PROBES.** Adds `S1 (the email) | A1's email quote, whole (51 bytes);` (item 5)
17. **SCAN note.** Adds B3134's run: three PRSTATE states, 0 hits, controls as listed.
18. **Foreseeable breach.**
    - Old: `a sentence that says the change is merged or deployed.`
    - New: `a sentence that says the change is deployed, or that it is merged when <<PRSTATE>> is not the merged state.`
19. **Questions.** Adds **Q-5** (forced, with default a = drop "only" from A2; b = keep it, so the merged state STOPs at Step 3). Q-1 to Q-4 are byte-equal.
20. **LAUNCH LINE.** The kit path now points to the B3134A file.
21. **Stamp.**
    - S1's label adds `the 2026-12-12 10:24 AEDT email's text verbatim from its message record, 51 bytes with two spaces after the first full stop, with its time and its SPF, DKIM and DMARC results`.
    - S2 reads `Q-1 to Q-5`.
    - S8 adds `pull requests with head <LH> state all, and so the <<PRSTATE>> state`.
- Slots are left `____` (9 occurrences). The last line is `READ-WHOLE-BY-TUESDAY: ____`.

## SCAN (B3134's own implementation of the kit's SCAN rule, python, over A1 and A2 filled with the drafting values in each PRSTATE state; double-quoted fragments removed; A1 line 2, A1 last line and A2's closing sentence exempt)
- **none / open / merged: 0 hits each.** The email bullet alone gives 0 hits.
- Every byte is ASCII 32-126 or LF: True. The kit itself was encoded as strict ASCII by the build.
- **Fire controls, 19 of 19 fired:** Tuesday, gate, seat, lane, brief, kit, B3109, R461, X488, _by_Kam_, Terry, C-393, "a prose HP word", a@b.c, shared secret, https://x, 22 hex, an e-acute, and "DKIM D123" (the R|H|D|X-digits rule).
- **Quiet controls, 8 of 8 stayed quiet:** C-394, HPFormaDJROffice-Regular.ttf, kamera, HPSMPOC-21, QA-027, "HP Forma fonts", SPF, DKIM and DMARC, and the quoted email.
- The email quote is found once in A1 and is byte-equal to the commission's relayed text (51 B).

## UNMEASURED
- **The email itself.** Its text, time, sender and SPF/DKIM/DMARC results are RELAYED from the commission; drafters read no mail. The seat proves A1's quote only against S1.
- **The merged-state path was never run on a real merge.** Its STOP rules (parents CM,LH; merge_commit_sha = code main) are checked only by reading. If the merge is a squash or rebase, or main has moved past the merge commit, the seat STOPs by design.
- **The STAMP-mode read-list check** (STAMP_CHECK_REPO unset) was not run.
- **Jira** was not searched (no Jira).

## FOR TUESDAY
- **Q-5 needs an answer in S2.** If the layout PR merges before the seat runs, B3118A's A2 "a8839552 only" would be false; default a drops the word.
- **If you merge lane A first:** use a merge commit (`gh pr merge --merge`), not squash or rebase, and land the records before any other code-main commit. Otherwise the seat's Step 1/3 STOPs: code main must equal that PR's merge commit, with parents 3422c69b then a8839552.
- **The build-go card `datasec-hpsmpoc-layout-build-go-1212` was still open at 10:30** (`choice=None`). Its BLUF says "Tuesday lands lane A now: the records entry ... then the pull request and the merge". This kit does not depend on the ruling.
- **Naming.** The seat keeps B3118A for its lane (.tools/b3118a-r461), STATUS, BRIEF copy (`2026-12-12_B3118A_R461_BRIEF.md`), records branch name in Q-1, and the record lines ("Recorded by B3118A SEAT-R461"), as the commission says (same seat, same lane). Only the kit file and header say B3134A. If you want B3134A in the records, that is a re-draft.
- **S1 must carry the email text exactly:** "Thank you for the screens.  Go ahead with the build" (two spaces after "screens.", no final full stop).

## OUTSIDE THE FENCES (disclosure)
- **Wrote:**
  - The kit (python build script, temp + os.replace).
  - Its sidecar (stamp_check.py --init, then filled by python temp + os.replace).
  - This report (heredoc to temp, mv).
  - Scratch files under /private/tmp/claude-501/s/763807671397/scratchpad/b3134/ (raw GETs, sims, scripts).
- **Read:**
  - gh api -X GET only, under the HPSM-POC GH_CONFIG_DIR.
  - The project's Briefs/.tools listings and builder record (ls, wc, shasum).
  - The attached font files.
  - kam_msgs.sh 60, kam_rulings_today.sh for 2026-12-11, 2026-12-12 and 2026-12-04, and decision_queue.sh show on the build-go card (read only).
  - tmux list-panes.
- No git verb, no GitHub write, no Jira, no mail, no board write, no write under !CODING, no cd, no secret opened or printed.

DRAFT B3134: DONE
