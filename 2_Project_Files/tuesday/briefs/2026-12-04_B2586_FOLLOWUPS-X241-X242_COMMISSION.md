# COMMISSION B2586 (Tuesday s382, 2026-12-04, written after the 18:03 note line): two follow-up kits from today's landed OXPd lanes. TWO DRAFTERS share this file, and each writes ONLY its own lane.

**You are a read-only drafter** (Opus). Read `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/DRAFTER_RULES.md` whole first; it binds you. Your launch message names YOUR lane letter. Write ONLY:
- your lane's kit, `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-04_B2586<letter>_SEAT-<seat>_<slug>.md`;
- its REQUIRED `.measured` sidecar (`python3 -I -B /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/stamp_check.py --init <kit>`, then filled, exit 0);
- your report, `..._B2586<letter>_DRAFTER-REPORT.md`, whose first line is `STARTABLE: ...`;
- scratch files under `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s382/d2586<letter>/`.

**The form for every lane:** the parent kit of your lane (below), landed today. Follow its section order, marks, HEAVY, STANDING LINES, HOLDS, REFUSE AT ONCE and Stamp form; re-measure every fact at source on today's main. **BASE is OXPd origin main `2e0ddcb1a8efd1f08dc30cc43045848838fe1450`** (PR 168's squash; read it again by `gh api -X GET commits/main` and pin what you read). Main's push run 47285264533: total 4850 both legs, skipped 4/21, UNIT-TEST FLOOR ran 152 floor 152, RULES clean 1112 (read by Tuesday from its job logs; re-read them yourself). GitHub GETs only, under `GH_CONFIG_DIR='/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/4_Credentials/.gh-config'`.

| lane | letter | seat (assigned) | parent kit | the findings this lane closes | owns |
|---|---|---|---|---|---|
| Common pages follow-up | A | X243 | `tuesday/briefs/2026-12-04_B2581B_SEAT-X241_oxpd2-common-pages.md` (stamped) | gate B2585's two Minors, `tuesday/briefs/2026-12-04_B2585_verify/VERDICT.md` F1 (the guide names Refresh for Mailflow and Universal Print at every profile; the link is hidden on Compact, `.p-c .no-c`) and F2 (an all-NotConfirmed result with 0 uploaded is tagged Error and says "0 of N uploaded" though the outcome is unknown). Read the whole VERDICT; any Info item that is a one-line fix in the same files may ride, named. | `src/Datasec.Suite.Panel/Apps/Common/**` and `tests/Datasec.Suite.Panel.Common.Tests/**` (the landed X241 files) only. Panel root files READ-ONLY. One heavy slot. |
| Release guard follow-up | B | X244 | `tuesday/briefs/2026-12-04_B2581C_SEAT-X242_oxpd2-release-guard-g3-formats.md` | gate B2583's three Minors, `tuesday/briefs/2026-12-04_B2583_verify/VERDICT.md`: (1) K17 rows pinning the zlib text set (0x80-0xFF must NOT count as text; tab and CR), FCHECK and the CINFO bound; (2) a cell for the lzma-alone length guard (empty and 1-byte files); (3) one Limits sentence that the list of formats is not closed. FLOOR moves by the count of new cells. | `build/**` and the `FLOOR` line of `.github/workflows/ci.yml` only. No heavy slot (python only). |

## Lines added to the parent form
- **Partition.** The two lanes are path-disjoint (A: panel Common files; B: build/ and one ci.yml line). Seats share one inbox and one process table; each works in its own clone; a STATUS or brief naming another seat is not yours.
- **Known false positive (ANSWER-1 of X240 and X241 today):** the "no `"""` in any added file" check must count only a `"""` that OPENS a raw string literal (a verbatim string `@"...""..."` may close with `"""`). Write the check that way in your kit.
- **Changing frozen behaviour (lane A):** F1 and F2 change answers the landed cells pin (P12, P03, the mutant rows). Carry the by-program census of every landed cell and mutant pinning the OLD answer, and state the new answer each must give. F2's new wording is Tuesday's choice: propose it as a Question with a default (the default must not claim the files were or were not saved).
- **Not in scope:** any host route, any device run, az, Jira, any records file, any other lane's paths. No HPSM.
- **Report** (`STARTABLE: yes|no — <why>` first line): what you measured and how, every Question with its default, and what you did NOT run.
