STARTABLE: yes — after the stamp: one self-contained kit (no base kit), its tool selftested 32/32 and run check + build on the live files read-only, stamp_check 60/60 rc 0

# B2589A DRAFTER REPORT: seat R401, OXPd records v5 (commission B2589, lane A)

Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-04_B2589A_SEAT-R401_oxpd2-records-v5-prs-166-170.md`
- **63546 bytes**, 379 lines, 9 slot lines unstamped.
- Sidecar `.measured`: 60 claims, 60 measured, `stamp_check.py` rc 0.

**Seat reading total: about 110 KB**, made of:
- this kit, 64 KB;
- the project `CLAUDE.md`, 12 KB;
- the tool's prints, the Step-3 BACKLOG diff and the four Jira bodies, about 35 KB.

The kit tells the seat NOT to read `CLARIFICATIONS.md` (615 KB) whole, although the launch prompt (`brief_seat.sh` line 48) says to read it first. That read is the likely cause of R398 reaching 70% at Step 1. If context is wanted, the kit names three line ranges.

Drafter details:
- Read-only, Opus.
- First `date`: 20:15:27 AEDT. Last measurement before this report: 20:33:30.
- Scratch: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s385/d2589A/`.

## BLUF
- **Shape.** Copied from R398's kit, but R398 ran on a 226 KB base kit plus 24 amendments, about 330 KB of reading. This kit is self-contained. All mechanics live in one tool the drafter wrote and tested, `<d>/seat-tools/b2589a.py` (sha256 `70796dc9c0cda3d0eb464a94f7fa4b03d637f21c4d9a8913fb0935a6f5b3ad42`, S12). The seat copies it into `.tools/b2589a-r401/` and runs these commands in order:
  - `selftest`
  - `check`
  - `build`
  - `write CLAR`
  - `write BACK`
  - `jira`
  - `write HIST`
  - `manifest`
- **Scope.** It writes:
  - 8 C-entries, C-260 to C-267: his words, the card answer, the M577 runs, and PRs 166 to 170;
  - 3 BACKLOG notes, under items 11, 23 and 67;
  - 3 new owed items, 314 to 316;
  - 1 history entry;
  - under JIRA WRITE, 4 comments: OXPD2-1, -24, -25 and -81.

  It writes no ticks, does not touch the register, and makes no create or move.
- **Gate findings.** Every finding id from B2583, B2584, B2585, B2587 and B2588 is accounted for. Each is named in its landing's C-entry, filed as owed item N1 or N2, or named as taken by the next PR. Mapping:
  - B2584 I-1 to I-3 go to N1. I-4 and I-5 are named only.
  - B2583 M1 to M3 were taken by PR 169. I3 goes to N2. I1, I2, I4 and I5 are named.
  - B2585 F1, F2, F5 and F6 were taken by PR 170. F3, F4 and F7 are named.
  - B2587 m1 and I2 go to N2. I1, I3 and I4 are named.
  - B2588 F1 to F5 are named in C-L170. F1 is a process finding only (Q6).
- **His words.** Kam's words of 2026-12-04 that were absent from CLARIFICATIONS are now in C-WORDS, verbatim with their two-space gaps from `kam_msgs.sh`; `kam_rulings_today.sh` collapses the spaces. The rows are 12:35:22, 12:41:46, 13:04:25, 13:06:16, 13:32:40, 13:45:20, 13:52:09, 14:29:49 and 14:35:44. His card answer of 14:13:46 is C-CARD.
- **M577 runs.** The afternoon's M577 test is C-M577, taken from the two runs' STATUS files: X228, 12:36 to 13:08, and X233, 13:15 to 13:42. Both ran before PR 165. The two device records they kept (button `58ef5f78`, agent `33ece68e`, each with its undo owed) become owed item N3.
- **DELTA 1933 X242 follow-up rows.** These are already built on main by PR 169: K20 at `test_release_followups.py:445`, K21 at `:460`, and the Limits sentence at `release_guard.py:76`. They are recorded in C-L169 and not owed again.
- **Token custody.** The token-custody card is recorded only as open, through its two status lines, filtered by the tool. Its text is not read.

## Facts re-measured (instrument, control)
- **Main.** `f5cb3f899304f749adeaa15e7904663bbd000013`, read by GET at 20:16:08 and again at 20:32:05. Open PRs: 0. PR 171: 404 (the control). `compare a1c8eadc...f5cb3f89`: ahead 5, behind 0, 5 commits with 1 parent each.
- **PRs 166 to 170, by GET.** Each is merged by squash, with 1 parent and committer GitHub. Every head has 12 of 12 check-runs success, and its CodeQL title reads "No new alerts in code changed by this pull request".
  - Merge check-runs are 7 of 7 success, except PR 166's merge `a89f9ba5`. There, linux and windows read `cancelled`, completed at 06:01:35Z and 06:01:33Z; PR 167 merged at 06:01:16Z. C-L166 records this with the times and asserts no cause (Q9).
- **Records files.** All three equal R398's manifest by `shasum`: CLARIFICATIONS `de221cb1`, BACKLOG `aae29199`, history `46b86864`.
  - n = 259: headings 1 to 259, gapless.
  - m = 313, with 200 open and 113 ticked.
  - PRIOR WORK literals: 0 each. Controls: `a1c8eadc` 1, `pull request 165` 5.
  - The files were re-hashed after every prototype run and are unchanged.
- **Jira, by GET.** OXPD2-1 has 32 comments, last 41708. OXPD2-24 has 0. OXPD2-25 has 1, last 41454. OXPD2-81 has 0. All four are Backlog. Newest key: OXPD2-95, by JQL `project = OXPD2 AND (key >= OXPD2-93)`.
- **Cards** (`decision_queue.sh show <exact id>` at 20:17:35):
  - Microsoft sign-in card (entra-signin-live): ruled a, `ruled_ts=2026-12-04T14:14:15.222450+11:00`. It has no delivered mark: `deliver` reads 0, against a control of 2 on the s379 lab card print.
  - Token-custody card: `status:  open`, `choice=None`.
- **Scan.** The project's own scanner (`.tools/b1785/b1785.py`, sha `5e766b28`) checked 104 record lines with `scan_record` and 11 Jira paragraphs with `scan_jira`: 0 problems. Controls fired: `_by_kam_`, `gate`, and `datasec-oxpd-token`.
- **Tool.**
  - `selftest` printed `SELFTEST: 32 cases, 0 FAIL`, on the kit both unstamped and with simulated slots.
  - `check` printed `CHECK OK: n 259 m 313 X 113; sources 11 equal; quotes 9; P-G 5 equal; ...`.
  - `build` printed `BUILD OK: CLARIFICATIONS 4a1f31fe66a9 (C-260 to C-267); BACKLOG b4a062d170a1 ...`.
  - `write CLAR` printed `STOP: write refused: not the seat lane` (the prototype switch).
  - **End-to-end on copies** (harness `<d>/proto/e2e/harness.py`: tool constants pointed at copies, fake Jira transport):
    - writes CLAR, then BACK, then four POSTs read back EQUAL, then HIST, then manifest;
    - a second `write CLAR`, a HIST before Jira, and a second `jira` were each refused;
    - the prefix `cmp` returned rc 0.

## D-decisions (the drafter's)
- **D1.** One tool holds every check, proof and write, and the kit holds the frozen texts and table. This keeps the kit at 64 KB.
- **D2.** The tool STOPs if n, m or X differ from 259, 313 and 113, or if any pin moved. Re-measurement is by program; a moved file means another writer, which Tuesday must resolve.
- **D3.** No ticks. Items 11 and 23 keep shapes that the guard's own Limits name as unseen. Item 67's other parts are not read.
- **D4.** C-M577 takes its facts only from the runs' STATUS files. The photo readings are marked as the coordinator's.

## Q for Tuesday (defaults assumed in the kit)
- **Q1.** JIRA WRITE: 4 comments.
- **Q2.** His 14:29:49 and 14:35:44 token-management words are carried verbatim. They are his words, not the custody card's text; the alternative is to drop them.
- **Q3.** HP fonts: his words only. No owed item, and the 6 files are not read.
- **Q4.** No ticks.
- **Q5.** N3, the device records, is filed as an owed item with no Jira.
- **Q6.** B2588 F1 is a process finding named in C-L170 only.
- **Q7.** No comment on OXPD2-71.
- **Q8.** The photo readings are kept as the coordinator's.
- **Q9.** PR 166's cancelled main runs are recorded as fact with no cause.
- **Q10.** The DELTA 1933 rows are not owed (built by PR 169).
- **Q11.** If the token card is ruled before the stamp, REFUSE 5 applies.

## UNMEASURED
- The seat's pane name. It is the launch line's first argument, and no such pane existed at drafting.
- The real Jira POST and read-back. They ran only against a fake transport.
- The real `write` path on the live files. It was tested on byte copies through the harness.
- The C# and test claims inside the relayed reviews (totals, mutants). They are relayed, not re-run.
- What the server answered in either M577 run. The runs did not measure it either.
- The content of his attachments.
- No build or test of OXPd code was run.

## Frozen sentences and their sources (records-lane rule)
- **C-WORDS.** Board print S1, lines 41 to 99. Each quote is checked by the tool line by line.
- **C-CARD.** Card print S2, lines 1 to 13: title, option a with its detail, ruled_ts. "Owed item 225" and "0 Microsoft sign-in keys" are relayed from the card's bluf. C-228's subject is from history.md line 4.
- **C-M577.** Sources are the X228 STATUS and X233 STATUS lines below:

  | Claim | Source |
  |---|---|
  | CA already present (13 certificates) | X228 :64 |
  | Button registered, applied Yes, listed | X228 :73 |
  | Connection 13:03:51 to 13:04:50 | X228 :78 |
  | Button kept, undo owed | X228 :100 and :119, plus its last line |
  | Agent registration (one device write) | X233 :113 |
  | Store records | X233 :230 |
  | First press on the X228 page, reading of the 13:33:48 photo | X233 :149, :160 |
  | Sign In page with no connection, photos 13:35:50 and 13:37:29 | X233 :151, :152, :155 |
  | Agent chosen, connection 13:39:20 to 13:40:20, page titled with blank body | X233 :157, :161 |
  | Which route answered is unmeasured | X233 :162 |
  | Agent kept, undo owed 1 | X233 last line |
  | PR 165 effect | C-259 |
- **C-L166 to C-L170.** GitHub GETs (THE LANDINGS table), the PR bodies (`<d>/gh/pr_*.json`), and the VERDICTs' Findings and header lines (S7 to S11). Hosted totals and mutant counts are relayed from each VERDICT.
- **BL-NOTE-11, -23, -67 and BL-I1, BL-I2.** File:line pointers come from `grep -n` over main's files fetched by GET (`<d>/main/`):
  - `release_guard.py`: :67, :69, :76, :79, :139, :225, :369
  - `repo_rules.py`: :72, :74
  - `test_release_followups.py`: :432, :445, :460
  - `AutoReleaseConfirmPage.cs`: :21, :22, :27
  - `UniversalPrintStrings.cs`: :195, :210, :213
- **J-81.** "Not built by these three: U2, C1 to C3 and C9" is framed on the three PRs. Sources: the X240 and X241 kits' first lines (U2 waits on OXPD2-85; C1, C2, C3 and C9 are not built this round) and PR 166 and 168 file lists.
- **J-25.** The "comment of 2026-11-23" is the comment printed by `jira/j_OXPD2-25.txt`, id 41454.

## Outside the fences (disclosure)
- **Writes outside scratch:** the kit, its `.measured` sidecar and this report.
- **Scratch only:** prototype lanes `<d>/proto/lane_run1`, `<d>/proto/lane2` and `<d>/proto/e2e`. They hold copies of the three records files, the scanner copy, and the tool's `work/` and `facts/`.
- **`decision_queue.sh`:** only `show` of two exact ids. The token card print is in scratch, and the kit and tool read only its status lines.
- **Ran `kam_rulings_today.sh` and `kam_msgs.sh 30`,** as the commission says.
- **One `rm -rf` of my own scratch subfolder was refused by the hook** before it ran. Nothing was deleted.
- **No Jira POST, no `gh` write, no `az`, no device, no HTTP to a host, no mail, no board post.** Not touched: NexusAI (lane B), HPSM, X238 and X239, and the token-custody card's text.
