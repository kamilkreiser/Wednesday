# COMMISSION B3044 (Tuesday s548, Fri 2026-12-11): G1 round 1, TWO readers, OXPd_2 X457 (Lane A2, kit B3035C: BACKLOG 456 code + cell, 483 README, 196 README part). Read only except your own verdict file.

You are ONE of two readers; your prompt says A or B. Output ONE file: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-11_B3044_verify/VERDICT-X457-<A|B>.md` (create the folder), last line exactly `VERDICT B3044<A|B>: GO` or `VERDICT B3044<A|B>: NO GO <one line>`. Write a first line early and keep the file current. Reply to Tuesday under 60 words.

## Subject
- Repo datasecau/OXPd_2. Main `1b9ae8c5cff9b8c289bf857bc466c91c6c6a403f`. Branch `b3035c/x457-oxpd-agents-follow-ups` at `45c48268537becfd7e1d7917e432d8be31b9df68` (one commit, ahead 1 behind 0; five files, all modified: `src/Datasec.Suite.Adapters.Oxpd1.Agents/Action/Oxpd1ActionEndpoint.cs`, `src/Datasec.Suite.Adapters.Oxpd1.Agents/Callbacks/README.md`, `src/Datasec.Suite.Adapters.Oxpd1.Agents/Security/README.md`, `tests/Datasec.Suite.Adapters.Oxpd1.Agents.Tests/Action/ActionEndpointTests.cs`, `tests/Datasec.Suite.Adapters.Oxpd1.Agents.Tests/Action/ActionFakes.cs`), read by Tuesday s547 by gh GET compare; equal to the seat's `gate/owned_x457.txt`. Re-read both by GET and print them.
- Clone (read only; `git --no-optional-locks` read verbs only, never fetch/checkout/commit/worktree): `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/.tools/b3035c-x457/clone/` (print its HEAD, expect 45c48268). Its `../logs/` and `../gate/` are read only. No dotnet runs (the seat's runs are relayed from STATUS; say so). GitHub: `gh api -X GET` under `GH_CONFIG_DIR='/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/4_Credentials/.gh-config'`.
- Kit (read whole, it is stamped): `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-11_B3035C_SEAT-X457_oxpd-agents-follow-ups.md`; drafter report `.../2026-12-11_B3035C_DRAFTER-REPORT.md` if present; the seat's STATUS `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/1_Project_Definition/Briefs/2026-12-11_B3035C_X457_STATUS.md` (whole); BACKLOG items 456, 483, 196 in `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/BACKLOG.md`; `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/CLAUDE.md`. Read-only context the kit names (Oxpd1AuthenticationAgent.cs, Security/Oxpd1SoapBodyNormaliser.cs, ActionSeamFaultTests.cs, Server/Oxpd1/ActionRoute.cs, ServerHost.cs).

## The seat's three open points (Tuesday relays them; rule on each)
1. `ActionEndpointTests.cs` class summary near AT:11 still says "(N01 to N24)" with N25 added; the kit's Rule 3 froze everything but the new cell. Minor (stale text) or more?
2. One read-only grep in the seat's Step 1 began with a `cd` into its clone (it wrote nothing). Any effect on the result?
3. BASE at 1b9ae8c5 was read by the seat from main's own hosted run 48685603997 (total 6290, rules 1217, skipped 4/21, guards 48/49, unit/floor 168). Check that run by GET (it is main's push run for 1b9ae8c5) and say whether the seat's hosted figures for 45c48268 are consistent with it (rules 1217 with 0 files added).

## Reader A (whole lane)
1. The diff `1b9ae8c5..45c48268` against the kit's RULES 1-3 and frozen texts T1-T9 and the cell N25. Any change the kit did not name is a finding.
2. Every changed comment and README sentence is TRUE at 45c48268 (cite file:line): 483's two Security README lines against `Oxpd1SoapBodyNormaliser.cs`; 196's Callbacks README lines against the four files the kit names.
3. N25 goes red without what it pins (mutants relayed from STATUS: say which mutant moves the parse above the signature block and that N25 reds on it); its expected call list is right.
4. Each BACKLOG item met or open, quoting its words (196 stays open for its other points).
5. **PR body draft** under `## PR BODY` (what changed, cells, mutants as measured by the seat (relayed), hosted numbers from STATUS (relayed), NOT RUN, records line). No seat ids, B-numbers or person names; ASCII only; no code fences.

## Reader B (adversarial; this is an authentication path)
1. The product change in `Oxpd1ActionEndpoint.cs`: is the runtime behaviour at the host's one constructor call (`src/Datasec.Suite.Server/Oxpd1/ActionRoute.cs`, enumerate every constructor caller by grep at 45c48268) byte-for-byte the same as before (same parse, same order: signature check BEFORE parse, same 401 paths)? Can anything outside the test assembly set the new parse seam (visibility, `InternalsVisibleTo` list in the Agents csproj, reflection-free)? Could a default-null or mis-set seam make the endpoint skip the signature check or parse first?
2. Could N25 pass while the defect it names (parse moved above the signature block) is present: asserting on a helper copy, on a call list the seam does not own, or an order the fake records differently? Name the mutant that proves it.
3. Hosted: check-runs on 45c48268 by GET (expect rules, secret-scan, windows, linux success; CodeQL runs only on the PR) and STATUS's hosted line. Any seat id, B-number, person name or non-ASCII in the commit message or files.

## Rules
Model Opus. Never open `4_Credentials/` or `3_Access_Keys/` files (passing GH_CONFIG_DIR by path is fine); never `cd`; never type a clock (print `date`); no GitHub writes; no writes anywhere under `!CODING`. Severity: Blocker/Major/Minor/Info; GO = no Blocker or Major.
