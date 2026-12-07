STARTABLE: YES - after the stamp (S1 to S7; Q-1 to Q-6 default-answerable). S3 must allow the live pane Datasec/OXPd2-X341 (MEASURED live at 04:27). Kit 13.1 KB; stamp_check 30 of 30 claims measured.

# B2789 drafter report: seat R440, OXPd records (pull request 233 and its gate's findings)

## Head
- PR 233 MERGED during drafting: 2026-12-07T17:22:37Z = 04:22 AEDT, squash 5b4da814, one parent 892c977a, tree 858206e4 = the reviewed head 4ef4c76c's tree (GET). Main is 5b4da814 (GET 04:27). Merge-commit checks at 04:25: 4 of 7 success, 3 not completed (Analyze (csharp), linux, windows); head 12 of 12. The seat reads both again and records what it reads.
- The set by program (GET, every page of closed PRs): merged after 232 = [233], count 1; control with 232 included 2.
- Partition against X341 (owned_x340.txt, 14 paths, sha256 f72bc110...): overlap 0 with BACKLOG.md and 5_Project_History/history.md; planted control (BACKLOG.md added to a copy of the list) 1. Not a STOP.
- For Tuesday: X341's kit S3 says a records seat "writes only 1_Project_Definition/ and 5_Project_History/"; R440 (like R439) also writes BACKLOG.md at the project ROOT. Not on X341's list (overlap 0), but the S3 wording does not cover it: adjust at stamp if it matters.
- For Tuesday: BACKLOG.md and history.md are NOT repository files (contents GET at main: 404; the repo root has no BACKLOG.md). R439's 03:22 edits are local project-folder edits and ride no PR; the daily note's "they reach main with a later lane's PR" does not hold. R440's tool requires R439's 14 item headers and its history entry present once, before and after, and adds lines only.

## Decisions
- Form of R439: frozen texts (texts_b2789r.txt, 8 blocks) beside a small tool (b2789r.py, selftest 67 of 67), 4 sha256-pinned sources (VERDICT-X339, VERDICT-X336, X339 STATUS, owned_x340.txt), 35 quotes each checked in source and texts, 28 lines read at 4ef4c76c and (LANDED) at main.
- Two branches decided at the seat's run by GET: LANDED (expected; MEASURED now) and OPEN (233 not merged: no landing record, items filed at the head). Anything else is STOPPED: NEEDS TUESDAY.
- New items F1 to F5 (410 to 414 at drafting, numbers read at source): F1 ON/Oxpd1PanelKeyEnrolment.cs:257-270 + verb :154-158; F2 :221 vs PE :112/124/138/164; F3 :206-221, ON README:116, SV README:697-699 (with the M577 --rotate note); F4 verb :187, Oxpd1Client.cs:390-402; F5 SV README:714/:709 vs verb :79/:85. Each line equal at main 5b4da814 (none fixed). F6, F7 history only.
- 389: evidence line, not a tick (built, not run; no device enrolled; exit-12 settling owed).
- VERDICT-X336 F1/F2: no BACKLOG item holds them (SO22, PD04 on 0 lines of the records, MEASURED), so nothing to tick. In LANDED the history records cells SO22 (SignInOnOpenCellTests.cs:560) and PD04 (PanelPhoneSignInCellTests.cs:543) read at main.
- No C-entry; no README or code edit; F3/F5 README wording are items.

## Questions (defaults in the kit)
Q-1 389 evidence not tick (alt tick). Q-2 five items, F6/F7 history only. Q-3 X336 F1/F2 nothing to tick, history line. Q-4 exit-12 settling not its own item (alt sixth item). Q-5 merge-commit checks recorded as read; a failure named in FOR TUESDAY, not a STOP. Q-6 no C-entry.

## Never run
- write against the real records and the seat's whole flow. Run: selftest 67 of 67 PASS; partition; gather (GET); check, build, write BACK/HIST + cmp + manifest on COPIES in <d>dry/. Real records sha256 equal before and after.

## Could not read / not done
- Nothing unreadable. The merge-commit check runs were incomplete at drafting (see Head).

## Files (scratch /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s479/d2789/)
- b2789r.py sha256 c4c8e02e6cd0f90856e3f87b2019c0e55ae4d627135fe2d028c9741b11e03b59
- texts_b2789r.txt sha256 d68ddeeb6b20f446e32d919bcbe086b6356ea8915ff079f0add24869fb581ac6
- Kit /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-08_B2789R_SEAT-R440_oxpd2-records-x339-gate.md, with .measured.
- GET copies head/, dry run dry/, logs gather.out, check.out, selftest.out; selftest temp folders left in tmp/ (never deleted).
