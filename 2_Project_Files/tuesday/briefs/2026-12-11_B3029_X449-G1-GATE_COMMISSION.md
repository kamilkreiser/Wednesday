# COMMISSION B3029 (Tuesday s543, Fri 2026-12-11, after the 07:20:50 (main) and 07:21:45 GET): G1 round 1, TWO readers, OXPd_2 X449 (Lane S, Server panel routes: BACKLOG 173 key-usage point, 364 second half). Read only except your own verdict file.

You are ONE of two readers; your prompt says A or B. Output ONE file: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-11_B3029_verify/VERDICT-X449-<A|B>.md` (create the folder), last line exactly `VERDICT B3029<A|B>: GO` or `VERDICT B3029<A|B>: NO GO <one line>`. Write a first line early and keep the file current. Reply to Tuesday under 60 words.

## Subject
- Repo datasecau/OXPd_2. Main `244ec064bad2632746f70645023d2b939e1177c8`. Branch `b3019a/x449-oxpd-server-key-usage-list-id` at `fba2c5a752b2848ae2e16b64e5a1ff6b30f40ad9` (one commit, ahead 1 behind 0; 4 files, all modified: `src/Datasec.Suite.Server/Composition/StoreCertificate.cs` +15 -6, `src/Datasec.Suite.Server/Panel/ScanRoutes.cs` +3 -1, `src/Datasec.Suite.Server/README.md` +1 -1, `tests/Datasec.Suite.Server.Tests/CompositionCellTests.cs` +34 -0); check-runs linux, rules, secret-scan, windows all success. All read by Tuesday by gh GET compare and check-runs at the time above.
- Clone (read only; `git --no-optional-locks` read verbs only, never fetch/checkout/commit/worktree): the lane folder `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/.tools/b3019a-x449/` (find the clone in it; print its HEAD, expect fba2c5a7). Its `logs/` are read only. You may copy files into your OWN scratchpad. Do NOT run dotnet builds; reason from the code and the seat's logs. GitHub: `gh api -X GET` under `GH_CONFIG_DIR='/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/4_Credentials/.gh-config'`.
- Kit (read whole): `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-11_B3019A_SEAT-X449_oxpd-lane-s-server-panel-routes.md`; drafter report `.../2026-12-11_B3019_DRAFTER-REPORT.md`; the seat's STATUS `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/1_Project_Definition/Briefs/2026-12-11_B3019A_X449_STATUS.md` (read whole; its MUTANTS and FOR RECORDS sections); BACKLOG items 173 and 364 in `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/BACKLOG.md` (items start `^<n>\. - \[`; read each whole); `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/CLAUDE.md`; C-375 and C-376 in `1_Project_Definition/CLARIFICATIONS.md`.

## Reader A (whole lane)
1. The diff `244ec064..fba2c5a7`: print it and hold it against the kit's Rules, frozen texts and CELLS. Any change the kit did not name is a finding; any PRODUCT behaviour change beyond what a Rule names is at least Major.
2. Every new or changed comment, summary and README sentence is TRUE at fba2c5a7: cite file:line (SRM:726, the StoreCertificate summary, the ScanRoutes ListId summary against the factory it names).
3. Cell W12: calls the product (StoreCertificate.Load through the real composition), would go red without the catch (the seat's mutants mEkuCatch, mEkuKind in STATUS, relayed), and its control cell is meaningful. Is the certificate disposed before the throw on the refused path, and does a cell show it, or is it UNPINNED (say so)?
4. BACKLOG points met / open, quoting each item's words (STATUS FOR RECORDS: 173 key-usage point met, others open; 364 can close).
5. **PR body draft** under `## PR BODY` for the squash (what changed, cell, mutants as measured by the seat (relayed), hosted numbers from STATUS (relayed), NOT RUN, records line). No seat ids, B-numbers or names of people; ASCII only.

## Reader B (adversarial, security)
1. StoreCertificate: the catch of CryptographicException around the enhanced key usage read: can it swallow a failure that should be a different refusal, or let a certificate WITHOUT server-auth usage through on any path (absent extension, critical flag, multiple extensions, an any-purpose usage)? Who supplies the certificate (store, path, a value an operator or caller chooses)?
2. Is the certificate (and any private key handle) disposed on every refused path, including the new catch? Any exception type that escapes Load now that did not before, or vice versa?
3. ScanRoutes change (+3 -1): does it alter any route behaviour, or only a summary/comment? If behaviour, who can call it with a value they choose?
4. Hosted: check-runs on fba2c5a7 by GET (names, conclusions) and STATUS's hosted line against the kit's S2 (total 6282 + 1, rules 1217, unit 166 floor 166, skipped 4/21). Any seat id, B-number, person name or non-ASCII in the commit message or files.

## Rules
Model Opus. Never open `4_Credentials/` or `3_Access_Keys/` files (passing GH_CONFIG_DIR by path is fine); never `cd`; never type a clock (print `date`); no GitHub writes; no writes anywhere under `!CODING`. Severity: Blocker/Major/Minor/Info; GO = no Blocker or Major.
