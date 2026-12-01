# B2413 COMMISSION (one in-session drafter, READ-ONLY, a PLAN and up to two kits) -- Datasec / OXPd_2: the Server and Lab lanes that plan B2388D section 4 held "after X162 / X164 / X165", now that all three have landed (seats X176, X177)

Commissioned by Tuesday s357 on Kam's words in the Tuesday terminal on 2026-11-27, verbatim: "please keep prioritising OXPd as I would like a working copy before chistmas". `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/DRAFTER_RULES.md` binds whole.

## WHY
Plan B2388D (`/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-01_B2388D_OXPD-NEXT-APP-LANES.md`, read WHOLE) section 4 held these until lanes landed. Tuesday's read (`gh api -X GET pulls?state=all`, after the 04:11 note line): **X162 = PR 110 merged 2026-12-01T11:08:12Z, X164 = PR 108 merged 09:57:33Z, X165 = PR 109 merged 10:40:00Z** (UTC). The rows now open, by that plan's own table:
1. **N7c: the Server calls `EndUserSession` at sign-out** (needs X165 and X162: both landed).
2. **A caller that issues the callback credential and runs the onboarding** (owed item 245's list; Server, or `src/Datasec.Suite.Lab/**`). **Fence: review B2392 F5 restates the product owner's ruling C-84: the first caller wired to a REAL device needs his word.** A caller may be built and proved against the stub only; any path that would reach the printer is a STOP, and the plan says which shape keeps it unreachable by construction.
3. **Owed item 247 (the hosted Server.Tests stall at the 120 s bound, CELL-WATCH 'step start | sync')**: a DIAGNOSIS lane first (read BACKLOG item 247 whole and every evidence line under it; the latest are main 89d64c90's P13, job 142758014529, and S23 local X170): what the stall is, measured, before any fix is kitted.
4. **The OXPd 2 build switch** (the product owner's answer 2 in C-143: "a build switch and a release check prove it"): touches the Server csproj and the shared `.github/workflows/ci.yml` / `build/**`, so it runs ALONE on the shared set.

## PR 117 IS OPEN ON SERVER PATHS
PR 117 (branch `b2403/x171-server-followup`, head e1dae070, nine Server files: four Panel product files, README, four test files) is green and lands after main a8a07d6a's hosted verdict. **Every kit you write is BASED ON MAIN AFTER PR 117** (its Step 1 reads main and refuses unless PR 117 is merged; its predicted totals start from PR 117's: whole solution 3956, rules 972 per s356's arithmetic, which the drafter re-derives). Disjoint-from-117 is not required; disjoint between your kits and from lanes A-C of B2412 (Teams, card path, Mailflow libraries and their test projects) IS, by program over main's tree.

## OUTPUT
1. A plan `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-02_B2413_OXPD-SERVER-LANES.md`: the four rows above, each with owned paths, what it needs, the gate tier, and an order (which pair can run in parallel; the build switch's place).
2. **Up to TWO kits**, the two the plan ranks first that can run in parallel (diagnosis 247 may be one): `..._B2413A_SEAT-X176_oxpd2-<short>.md` and `..._B2413B_SEAT-X177_oxpd2-<short>.md`, each with its `.measured` sidecar (`stamp_check.py --init`, then filled, UNCONDITIONALLY), and a report `..._B2413_DRAFTER-REPORT.md` (first line `STARTABLE: YES|NO` per kit). Form: kit X165 (`..._B2388D2_SEAT-X165_...`, landed PR 109) and kit X171 (`..._B2403_SEAT-X171_...`, PR 117), with their ANSWERs folded in.

## KIT-FORM LINES (binding)
- Red handling names BOTH live classes by signature: 247 (Server.Tests at 120 s, CELL-WATCH 'step start') and 204 (client/Lab timing cell alone, Assert.Single empty or TimedOut; after PR 116's clock seam a 204-class red is NEWS: record and report). A lane whose job IS 247 treats a 247 red as its data, never as noise. Anything else red is a STOP.
- Compile frozen files and each mutant's NEW text once before the green run; a compile error is a STOP question (s356: two compile stops).
- "No history.md entry, even at wrap: STATUS only." Every WORKING clock from `date` in the same command.
- Launch through `launch_when_cool.sh` with `CLAUDE_CONFIG_DIR=/Volumes/Datasec_DEV/TUESDAY/4_Credentials/.claude` and `BRIEF_SEAT_LEVEL=opus`. Seat ids X176 and X177 were free at commissioning. Each kit ends with a Stamp section of `____` slots and `READ-WHOLE-BY-TUESDAY: ____`.

## FENCES
READ-ONLY toward the OXPd project and repository (`gh api -X GET` and a scratch clone only), Jira, Azure, the printer, the board and mail; no heavy build or test run; never read `3_Access_Keys/`, `4_Credentials/` (beyond `GH_CONFIG_DIR=/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/4_Credentials/.gh-config`) or `Source_Documents/`; never cd; never delete. Scratch `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s357/d2413/`. Final message under 1500 characters, first line `STARTABLE: YES|NO`, then the output paths and what Tuesday decides at the stamp.
