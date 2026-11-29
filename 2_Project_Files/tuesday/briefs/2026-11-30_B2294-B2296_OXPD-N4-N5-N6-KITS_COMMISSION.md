# B2294-B2296 DRAFTER COMMISSION (three in-session READ-ONLY drafters, Opus) -- Datasec/OXPd_2: kit X135 (lane N4, onboarding v1 against fakes), kit X136 (lane N5, Entra round 2: owed 170 and 171), kit X137 (lane N6, hygiene: owed 161 and 163)

Commissioned by Tuesday s345 from the lane plan `tuesday/briefs/2026-11-29_B2258_OXPD-NEXT-LANES.md` (READ WHOLE: its §1, §3 rows 4 to 6, §4, §5, §6). The SHARED section of `tuesday/briefs/2026-11-29_B2259-B2261_OXPD-N1-N2-N3-KITS_COMMISSION.md` binds you unchanged (project, CLAUDE.md and CLARIFICATIONS reads, form, launch line with `BRIEF_SEAT_LEVEL=opus` and `CLAUDE_CONFIG_DIR=/Volumes/Datasec_DEV/TUESDAY/4_Credentials/.claude`, PRIOR-WORK CHECK, gate, partition, fences): read it whole. `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/DRAFTER_RULES.md` binds whole. Authority: Kam's standing word for OXPd (Tuesday terminal 2026-11-27): *"please keep prioritising OXPd as I would like a working copy before chistmas"*, *"use as many agents as possible."*

## What changed since the plan (re-measure each; never copy)
- Main moved from `e0419ca0` to `ca735b72` (PRs 82 to 87 landed: Mailflow slice 2, Teams file post, scan cancel, server VM template, panel pages, VM boot round 2). Re-read main; the kit's BASE rule covers a later main.
- OPEN and NOT LANDED: pull request 89 (N1 sign-in, rounds 1 and 2, head `338f49e8`, owns `src/Datasec.Suite.Server/**`, `tests/Datasec.Suite.Server.Tests/**`, the agent-answer file in `Adapters.Oxpd1.Agents`) and seat X134 (kit B2286, live now: `tests/Datasec.Suite.Server.Tests/{HostRig,SignInFakes,SignInCellTests,HostCellTests}.cs`, `.github/workflows/ci.yml`, `build/tests/test_pipeline_controls.py`). Both are the OTHER SIDE of your partition: name them in THE OWNED PATHS' partition section. They will likely land as ONE squash while you draft or soon after; your kit's moved-main rule handles that main.
- **N5 must use only Identity.Entra's own paths; X134's and PR 89's paths are never touched.** Whether PR 89 calls `Identity.Entra` (it adds the Identity.Entra ProjectReference to the Server; ledger s343) is a fact to read: an Entra API change N5 makes that PR 89's code calls is a STOP-CLASS question.
- The records are current through PR 85 (R355); PRs 86 and 87 are being recorded (B2292); read BACKLOG.md items 159 to 171 and any later owed items that name your paths, from the live file.

## Section N4 -- B2294, seat X135 (onboarding v1, library against fakes)
Owns `src/Datasec.Suite.Onboarding/**`, `tests/Datasec.Suite.Onboarding.Tests/**`. Plan L7's design is the source (find it: the design documents 02/03 and plan r2 named in the B2258 plan); nothing is written to a device; the device-write design gets a G1. Cut to what one seat and two gate rounds can close. Output: `tuesday/briefs/2026-11-30_B2294_SEAT-X135_oxpd2-n4-onboarding-v1.md` + `.measured` + `2026-11-30_B2294_DRAFTER-REPORT.md`; scratch `fleet/state/s345/d2294/`.

## Section N5 -- B2295, seat X136 (Entra round 2)
Owns `src/Datasec.Suite.Identity.Entra/**`, `tests/Datasec.Suite.Identity.Entra.Tests/**`. Owed 170: **Tuesday's ruling (the plan's Q6 default, taken as coordinator): FAIL CLOSED** — a refresh that returns a grant naming another subject ends the session. Owed 171's credential failure path as the BACKLOG states it. Output: `tuesday/briefs/2026-11-30_B2295_SEAT-X136_oxpd2-n5-entra-round2.md` + `.measured` + `2026-11-30_B2295_DRAFTER-REPORT.md`; scratch `fleet/state/s345/d2295/`.

## Section N6 -- B2296, seat X137 (hygiene)
Owns `src/Datasec.Suite.Lab/Commands/Oxpd1/**`, `tests/Datasec.Suite.Lab.Tests/**`, `tests/Datasec.Suite.UniversalPrint.Tests/**`. Owed 161 (the Universal Print test seam can hang: bound it the way kit B2286 bounds the raw helpers, red first with a planted silent server) and 163 (the lab `oxpd1 echo` opens the credentials file twice: read it once). Gate G2 (row 109). Output: `tuesday/briefs/2026-11-30_B2296_SEAT-X137_oxpd2-n6-hygiene.md` + `.measured` + `2026-11-30_B2296_DRAFTER-REPORT.md`; scratch `fleet/state/s345/d2296/`.

## Heavy slots
Two heavy slots (runner v3, `.tools/heavy-slots` = 2) are shared with X134 and with each other: a drafter may run builds and tests only through the runner and only if B2259-B2261's form allowed its drafter to (read it); if a slot is held, wait under the runner's rule, never break a lock. Prefer prototypes that need one build.

Final message, under 3000 characters: the kit path, STARTABLE YES/NO, byte count, open questions with defaults (STOP-CLASS marked); detail in the report file.
written_by_s345_at: 2026-11-30 07:13:38 +1100
