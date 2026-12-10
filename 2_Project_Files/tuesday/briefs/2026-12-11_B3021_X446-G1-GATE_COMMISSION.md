# COMMISSION B3021 (Tuesday s540, Fri 2026-12-11, after the 01:25:24 GET): G1 round 1, TWO readers, OXPd_2 X446 (Lane A, Action + Security agents: BACKLOG 461, 490, 491, 492, 493, 494, 495; cells and comments, no route wiring per C-376). Read only except your own verdict file.

You are ONE of two readers; your prompt says A or B. Output ONE file: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-11_B3021_verify/VERDICT-X446-<A|B>.md` (create the folder), last line exactly `VERDICT B3021<A|B>: GO` or `VERDICT B3021<A|B>: NO GO <one line>`. Reply to Tuesday under 60 words.

## Subject
- Repo datasecau/OXPd_2. Main `6ca09c66f07b1ead1bec3a23fc2910fdea10f589`. Branch `b3012a/x446-oxpd1-action-security-cells-2` at `1a561f2fe3712aa29e9d01458d3a25aa9d5ef016` (one commit, ahead 1 behind 0; 7 files, all modified: `src/Datasec.Suite.Adapters.Oxpd1.Agents/Action/{IOxpd1ActionSignature.cs,Oxpd1ActionEndpoint.cs,README.md}`, `src/Datasec.Suite.Adapters.Oxpd1.Agents/Security/Oxpd1ResponseSigner.cs`, `tests/Datasec.Suite.Adapters.Oxpd1.Agents.Tests/Action/{ActionPayloadWriteTests.cs,ActionSeamFaultTests.cs}`, `tests/Datasec.Suite.Adapters.Oxpd1.Agents.Tests/Security/SecurityCoreTests.cs`); check-runs linux, windows, rules, secret-scan all success. All read by Tuesday by gh GET at the time above.
- Clone (read only; `git --no-optional-locks` read verbs only, never fetch/checkout/commit/worktree): find it under `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/.tools/` (the b3012a lane folder; print its HEAD, expect 1a561f2f). Its `logs/` are read only. You may copy files into your OWN scratchpad. Do NOT run dotnet builds; reason from the code and the seat's logs. GitHub: `gh api -X GET` under `GH_CONFIG_DIR='/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/4_Credentials/.gh-config'`.
- Kit (read whole): `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-11_B3012A_SEAT-X446_oxpd-lane-a-action-security-cells.md`; its ANSWER-1 `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-11_B3012A_X446_ANSWER-1.md` (mutant mFlipIdle, a kit-prediction fault of Tuesday's stamp); drafter report `.../2026-12-11_B3012_DRAFTER-REPORT.md`; the seat's STATUS `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/1_Project_Definition/Briefs/2026-12-11_B3012A_X446_STATUS.md` (read whole); BACKLOG items 461, 490-495 in `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/BACKLOG.md` (items start `^<n>\. - \[`; read each whole); `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/CLAUDE.md`; C-375 and C-376 in `1_Project_Definition/CLARIFICATIONS.md`.

## Reader A (whole lane)
1. The diff `6ca09c66..1a561f2f`: print it and hold it against the kit's Rules, frozen texts and CELLS. Any change the kit did not name is a finding; any PRODUCT behaviour change beyond what a Rule names is at least Major (this lane is cells and comments, C-376).
2. Every new or changed comment and README sentence is TRUE at 1a561f2f: cite file:line.
3. Cells: each calls the product (the real endpoint, signer, signature seam), and would go red without what it pins; check the seat's mutant results in STATUS against the kit's prediction as amended by ANSWER-1 (including mWriteNoHalf, reported as an equivalent mutant: is it really equivalent?).
4. BACKLOG points met / open, quoting each item's words (STATUS FOR RECORDS says 491-495 met; 490 partly; 461 part 3).
5. **PR body draft** under `## PR BODY` for the squash (what changed, cells, mutants as measured by the seat (relayed), hosted numbers from STATUS (relayed), NOT RUN, records line). No seat ids, B-numbers or names of people; ASCII only.

## Reader B (adversarial, security)
1. Signer and signature seam: does any change alter what is signed, which key or algorithm is used, or the comparison (constant time?) on any path? Can a caller supply a value that reaches a new or changed branch (who else can call this with a value they choose)?
2. Action endpoint: idle/time-out and cancellation paths the cells pin: race or ordering a cell does not catch; a seam fault that leaves a half-written payload; is 'equivalent mutant' mWriteNoHalf truly unobservable, or only unobserved by these cells?
3. Timing cells (461, mLinear 1801 ms / 1306 ms): flaky on a slow hosted runner? Bound and margin.
4. Hosted: check-runs on 1a561f2f by GET (names, conclusions) and STATUS line 29's totals against the kit's S2 (total 6263, rules 1217, unit 162 floor 162). Any seat id, B-number, person name or non-ASCII in the commit or files.

## Rules
Model Opus. Never open `4_Credentials/` or `3_Access_Keys/` files (passing GH_CONFIG_DIR by path is fine); never `cd`; never type a clock (print `date`); no GitHub writes; no writes anywhere under `!CODING`. Severity: Blocker/Major/Minor/Info; GO = no Blocker or Major.
