STARTABLE: YES - after the stamp (S1 to S7; Q-1 to Q-5 default-answerable), and once the squash's checks complete (the seat waits up to 45 minutes). Kit 11.7 KB; stamp_check 29 of 29 claims measured. S3: no OXPd2 pane at drafting (21:51).

# B2766 drafter report: seat R437, OXPd records (pull request 226 landing, gate findings)

## Decisions
- Form of R435: frozen texts beside a small tool (b2766r.py, texts_b2766r.txt), 2 sha256-pinned sources (X329 STATUS, gate verdict B2765), 20 quotes each checked in source and texts, 2 premises (items 324, 393), 16 lines read at the squash by GET.
- PR 226 facts frozen and re-read by GET: squash 3db58c93 (one parent bd13ab89, tree 84ee8523 = reviewed head d511cf50's tree), merged 10:44:34Z = 21:44:34 AEDT, 28 files +810 -27, head checks 12 of 12 over 8.
- The squash's checks are NOT frozen: at 21:49 they were 4 of 7 success (3 in progress), at 21:51 6 of 7 (windows running). The tool reads them and STOPs unless 7 of 7 success; the seat waits (rc 3, 3-minute loop, 45 minutes max). The dry run planted [7, 7, 0] in its own copy of the facts, said in the kit.
- BACKLOG: 393 ticked (README line 18 reads the new sentence at the squash); 324 evidence line, not ticked (part P1 only); three new items worded from the verdict with file:line at the squash: M1 (SV05/TV05 allowances, SharePointV2Tests.cs:122, TeamsV2Tests.cs:249), M2 (P17 name, SR01/TP02 names and summaries, with lines), I2 (Universal Print links, HeldJobsPage.cs:76 and :130, UniversalPrintRoutes.cs:105 and :213). I1 and I3 carried in the history entry only.
- Finding for Tuesday: the seat's STATUS says SV05/TV05 now accept the two links "on the first page only"; the lines at the squash show a page-independent set (the gate's M1 reading). M1 states both.
- No C-entry (commission: product owner said nothing); history has one entry with the case-blind line marked NOT measured on a landed route.
- Real records untouched: sha256 before and after the dry run equal.

## Questions (defaults in the kit)
Q-1 tick 393 / evidence only on 324. Q-2 three items, I1 and I3 not filed (alt: one item for M1 and M2). Q-3 M1 states both readings. Q-4 no C-entry (alt: one entry for the landing). Q-5 case-blind line in the history.

## Never run
- write against the real records and the seat's whole flow. Run: selftest 39 of 39 PASS (last run, after the final tool edit; an earlier run caught a quote-form fault, fixed), gather (GET), check, build, write BACK/HIST + cmp + manifest on COPIES in <d>dry/.

## Files (scratch /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s470/d2766/)
- b2766r.py sha256 4b2d2b893d2bbce08beab22dfb23d576594374c3f4e1528e0f5beb382210985b
- texts_b2766r.txt sha256 a4dbb58c0c06187495425004621d4adeb47b7ba21cd67bbf4aa9d85490434608
- Kit /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-07_B2766R_SEAT-R437_oxpd2-records-pr226-cp1-landing.md, with .measured.
- Quarantined, not deleted: old.py and pycache copies under <d>_quarantine/.
