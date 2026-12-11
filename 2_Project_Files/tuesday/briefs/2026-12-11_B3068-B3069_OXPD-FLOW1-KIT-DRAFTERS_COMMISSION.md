# COMMISSION B3068 + B3069 (Tuesday s556, Fri 2026-12-11): TWO kit drafters for OXPd sign-in FLOW 1 (card tap). Datasec / OXPd_2. Read only, except your own output files.

You are ONE of two drafters started from this file. Your prompt names your id (B3068 or B3069) and your lanes. The other drafter's lanes are NOT yours; its outputs share this folder, so name every file with your own id.

## Why (Kam's words, live board, view=tuesday, verbatim, 2026-12-11)
- The three flows: whole text in `/Volumes/Datasec_DEV/TUESDAY/0_Brain/reference/2026-12-11_kam-oxpd-three-flows/kam_1725_verbatim.txt` (READ WHOLE). Flow 1 = a proximity card tap; an unregistered card starts registration; a registered card's user (their email) shortcuts straight to MFA. "First of all, we need to build the first two options. Please build these whenever you're ready."
- Kam's standing OXPd grant (to 2026-12-25 or his word): as many agents as the code partition, heavy slots and load allow.

## Read WHOLE
1. `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-11_B3063_FLOWS-1-2-GAP-AND-LANES.md` (section 4 is the lane table; its line refs were taken at 894acec6: RE-MEASURE at today's main).
2. The kit shape and drafter rules exactly as the B3057 drafters followed them: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-11_B3057_OXPD-UP-BUILD-OUT-FOUR-KIT-DRAFTERS_COMMISSION.md`, and one finished, stamped kit as the example: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-11_B3065A_SEAT-X474_oxpd-flow2-phone-badge-core.md` (its Stamp section is Tuesday's; leave yours as `____`).
3. The OXPd project rules: `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/CLAUDE.md`; the CLARIFICATIONS.md entries the B3063 doc cites.

## Lanes
- **B3068**: lane **F1-A Card blob codec** -> kit `B3068A`, seat **X477**; lane **F1-E Card pages** -> kit `B3068B`, seat **X478**.
- **B3069**: lane **F1-C 1.9 card trigger handler, seam on** -> kit `B3069A`, seat **X479**; lane **F1-D 1.9 device registration** -> kit `B3069B`, seat **X480**.
- NOT drafted now: F1-B (it owns `src/Datasec.Suite.SignIn/**`, which live seat X474 shares) and F1-F/F2-B (they need lanes A-D and PH landed).

## Job
Draft each of your two lanes as a stampable kit, against FAKES only, every new switch OFF by default. Each kit is disjoint by directory from: the live seats X468 (kit B3057A), X470 (kit B3057C), X474 (kit B3065A); the queued lanes B X469 (B3057B), D X471 (B3057D), PH X455 (B3035A); and the other drafter's two lanes. Their OWNED and PARTITION lists are in their kits under `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/`; carry the partition into each kit by program (compare their path lists with yours), with a planted control that fires. A lane that cannot be made disjoint: draft no kit for it; say why in the report.
- PRIOR-WORK CHECK in every kit: what already exists for the lane on main (B3063 section 7 is a start; check main yourself: e.g. `AG/Accessories/` holds card files that are unwired) and why; keep what works, remove only with a stated reason.
- A key, a device run, HP payload frames or anything that needs Kam: a Question with a default, never a design fact. F1-A builds with a TEST key only.
- Step 6 of each kit (CHECKS) carries both id regexes over the commit message and added lines, in python `re`, 0 hits: `(?i)(?<![A-Za-z0-9])X4[0-9]{2}(?![0-9])` and `(?i)(?<![A-Za-z0-9])B3[0-9]{3}(?![0-9])` (controls fire on the kit's own ids; `0x401` and `0xB3065` do not).
- Run `python3 -I <kit-tools>/words.py` on each kit's frozen commit subject (tools path as in the X474 kit's S6) and say rc in the report.

## Outputs (beside this commission, in `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/`)
Each kit `2026-12-11_<kit id>_SEAT-<X>_oxpd-flow1-<slug>.md` (<= 18 KB, ASCII, last line `READ-WHOLE-BY-TUESDAY: ____`) + its `.measured` sidecar (run `python3 -I /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/stamp_check.py <kit>`, rc 0), and ONE report `2026-12-11_<your id>_DRAFTER-REPORT.md` (PRIOR WORK, the partition against every lane named above with its control, Questions with defaults, what you did NOT measure), last line `DRAFT <your id>: DONE`. Write the report's first line within your first ten minutes and update it as you go: Tuesday watches its change time, and a report unchanged for 20 minutes is treated as stalled.

## Holds
No code written in the project; no git write verb in any project checkout (read with `gh api -X GET`, project GH_CONFIG_DIR `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/4_Credentials/.gh-config`, or a tarball into your own scratch); no device, tenant, Azure, HP or human contact; no Jira write. Every behaviour sentence cites file:line at the main sha you measured. No seat id or person name in product text. Never `cd`; never type a clock: print it with `date` in the same command.
