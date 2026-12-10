# COMMISSION B3008 (Tuesday s537, Thu 2026-12-10): G1 round 1, OXPd_2 X442 (Lane H part 2). Two readers, A and B. Read only except your own verdict file.

You are the QA gate. Reader **A**: the whole lane against its kit, plus the PR body draft. Reader **B**: adversarial (try to break each claim and each new cell; hunt what the kit's frame leaves out). Output ONE file each: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-10_B3008_verify/VERDICT-X442-<A|B>.md` (create the folder), last line exactly `VERDICT B3008<A|B>: GO` or `VERDICT B3008<A|B>: NO GO <one line>`. Reply to Tuesday under 60 words.

## Subject
- Repo datasecau/OXPd_2. Main `087be3f3ba9b8251d806ed97f546a18bd657afbf` (another PR, 292, may land on main meanwhile: Server/Entra paths only, disjoint; say if it changes anything you rely on). Branch `b3004a/x442-oxpd-graph-modules-h2` at `a47cf0a7a4cb124cbc39911b9b9d01ee27923ae2`, one commit on 087be3f3, 9 files.
- Clone (read only; `git --no-optional-locks` read verbs only, never fetch/checkout/commit/build in it): `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/.tools/b3004a-x442/clone`. GitHub: `gh api -X GET` under `GH_CONFIG_DIR='/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/4_Credentials/.gh-config'`.
- Read WHOLE: the kit `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-10_B3004A_SEAT-X442_oxpd-lane-h2-graph-modules.md` (its Stamp holds Tuesday's rulings: Q1 a, refuse a sizeless download, so the print path answers 503 TryLater for such an item; mResendAll wording); ANSWER-2 `.../2026-12-10_B3004A_X442_ANSWER-2.md`; the seat's STATUS `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/1_Project_Definition/Briefs/2026-12-10_B3004A_X442_STATUS.md`. The BACKLOG items it addresses: 169, 193, 132, 202, 203, 205, 191 in `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/BACKLOG.md` (read each item whole).

## Both readers answer (instrument and lines read for each)
1. Is the diff exactly the kit's Rules 1-5 and CELLS (print it): code only at `MyDriveFiles.cs` (size null -> MalformedItem before the bound; the plain compare), the comment at `SharePointBrowser.cs`, READMEs, cells F11 `nosize`, F12 `over` given size 5, E13 (429, 503), D12 (`plain`, `plus`)? Any other change: name it.
2. Is every new README sentence true at a47cf0a7 (open the code each cites)? Is any BACKLOG item claimed further than the code meets?
3. The cells: do they test what they claim (the seat's red-first and mutant lines in STATUS are RELAYED; check the cell code would fail under each mutant by reading it)?
4. The reply change: who reaches `DownloadAsync` with a sizeless item (all callers, not only `PanelRoutes.cs:525`), and is 503 TryLater the outcome on each? Anything that printed before and now cannot, beyond a sizeless item?
5. Hosted: `.tools/b3004a-x442/logs/` holds `HOSTED a47cf0a7...: PASS`; check-runs on a47cf0a7 (GET). Read, do not re-run.
6. **Reader A only: PR body** under `## PR BODY` (title line, then body; no seat ids, B-numbers, or names of people; ASCII), and a `## Which BACKLOG items` section: which items close, which are met in part, with file:line.

## Rules
Model Opus. Never open `4_Credentials/` or `3_Access_Keys/` files (passing GH_CONFIG_DIR by path is fine); never `cd`; never type a clock (print `date`); no GitHub writes. Severity: Blocker / Major / Minor / Info. GO = no Blocker or Major.
