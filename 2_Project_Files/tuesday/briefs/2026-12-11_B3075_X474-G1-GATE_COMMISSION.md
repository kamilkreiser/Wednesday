# COMMISSION B3075 (Tuesday s557, Fri 2026-12-11 evening): G1 round 1, TWO readers, OXPd_2 X474 (kit B3065A, flow-2 phone-badge core: new `PhoneBadge/` folder in the unwired `Datasec.Suite.SignIn` library, setting `Suite:PhoneBadge:Proximity` off / nfc / nfc-or-phone). Read only except your own verdict file.

You are ONE of two readers; your prompt says A or B. Output ONE file: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-11_B3075_verify/VERDICT-X474-<A|B>.md` (create the folder). Its last line is exactly `VERDICT B3075<A|B>: GO` or `VERDICT B3075<A|B>: NO GO <one line>`. Write a first line early and keep the file current. Reply to Tuesday in under 60 words.

## Subject
- Repo datasecau/OXPd_2. Main `111a61569bf4e4625b97947ef26a22d304795754`. Branch `b3065a/x474-oxpd-flow2-phone-badge-core` at `e0db58777ec0a7599b3c74affa1fd7fde1181fc5`: ahead 1, behind 0, 6 files; check-runs linux, windows, rules, secret-scan all completed success (Tuesday s557, GETs at about 19:02). Re-read by GET and print the file list; compare it with the kit's owned paths.
- Lane `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/.tools/b3065a-x474/`. `git --no-optional-locks` read verbs only; never fetch, checkout, commit or worktree. Read its `gate/`, `scratch/`, `logs/` only. No test or build runs: relay the seat's runs from STATUS and say so. GitHub: `gh api -X GET` under `GH_CONFIG_DIR='/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/4_Credentials/.gh-config'`.
- Read whole: the stamped kit `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-11_B3065A_SEAT-X474_oxpd-flow2-phone-badge-core.md`; `.../2026-12-11_B3065A_TUESDAY-RULINGS.md` (its S4); `.../2026-12-11_B3065A_X474_ANSWER-1.md` (amends the kit: the BG08 mutant); `.../2026-12-11_B3065_DRAFTER-REPORT.md`; the seat's STATUS `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/1_Project_Definition/Briefs/2026-12-11_B3065A_X474_STATUS.md`; `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/CLAUDE.md`. The product owner's words (2026-12-11 17:49:43, verbatim): "please build the second phone app (our oxpd path) proximity works. It has multiple levels. NFC is absolute, authentication is not bad alternative. Admin chooses whether to enforce one or the other."

## Reader A (whole lane)
1. Diff main..e0db5877 against the kit, the rulings and ANSWER-1: any change none of them names is a finding.
2. Every comment, README line and the commit message TRUE at the head (file:line). No seat ids, B-numbers, person names; ASCII only.
3. Relay the gates from STATUS (whole run 6370 = 6339 + 31, failed 0; RULES 1234; mutant reds incl. BG12/BG13) against the kit's predictions and ANSWER-1.
4. **PR BODY draft** under `## PR BODY`: what changed, why, measured results (relayed), NOT RUN (no route, no phone, no reader, no tenant), the FOR RECORDS items from STATUS, and 'not deployed; not wired'.

## Reader B (adversarial, security)
1. The setting's three levels: can `off` or `nfc` ever be satisfied by a phone proof, by a missing or malformed setting value, by case or white space, or by a default? Name the code path for each (the product owner: NFC is absolute; the admin chooses).
2. Every new input: who can call it with a value they choose (badge id, token, ObjectId, timestamps)? Non-canonical ObjectId must give outcome NotVerified with no throw and nothing stored (S4 P4). Any secret, token or badge id in a log, exception message or ToString.
3. Tests: every expected value and assertion: does each cell fail on the defect it names (relay the mutant runs; flag any cell no mutant reds)?
4. The branch's check-runs by GET.

## Rules
Model Opus. Never open `4_Credentials/` or `3_Access_Keys/` files (passing GH_CONFIG_DIR by path is fine). Never `cd`. Never type a clock (print `date`). No GitHub writes. No writes anywhere under `!CODING`. Severity: Blocker/Major/Minor/Info; GO = no Blocker or Major.
