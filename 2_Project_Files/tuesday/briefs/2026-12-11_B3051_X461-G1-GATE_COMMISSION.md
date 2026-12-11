# COMMISSION B3051 (Tuesday s550, Fri 2026-12-11): G1 round 1, TWO readers, OXPd_2 X461 (lane UP2, kit B3039B: a Universal Print LAB held-jobs source behind configuration, OFF by default). Read only except your own verdict file.

You are ONE of two readers; your prompt says A or B. Output ONE file: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-11_B3051_verify/VERDICT-X461-<A|B>.md` (create the folder). Its last line is exactly `VERDICT B3051<A|B>: GO` or `VERDICT B3051<A|B>: NO GO <one line>`. Write a first line early and keep the file current. Reply to Tuesday in under 60 words.

## Subject
- Repo datasecau/OXPd_2. Main `b5569e9207b003ee2bddff3e8378fe98344934c3`. Branch `b3039b/x461-oxpd-up-lab-held-jobs` at `a107346e8a653f9c2ab8e4bdf5914fbe95daa5c7`: one commit on b5569e92 (ahead 1, behind 0, by Tuesday's compare GET). Five files: A src/Datasec.Suite.Server/Panel/LabHeldJobs.cs, A tests/Datasec.Suite.Server.Tests/PanelLabHeldJobsCellTests.cs; M src/Datasec.Suite.Server/Panel/{PanelHeldJobs,UniversalPrintRoutes}.cs, M src/Datasec.Suite.Server/ServerHost.cs. Re-read the list by GET and print it; it must equal `<lane>/gate/owned_x461.txt`.
- Lane `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/.tools/b3039b-x461/` (clone at `clone/`, print its HEAD, expect a107346e). `git --no-optional-locks` read verbs only; never fetch, checkout, commit or worktree. `logs/`, `gate/`, `keep/` read only. No dotnet runs: relay the seat's runs from STATUS and say so. GitHub: `gh api -X GET` under `GH_CONFIG_DIR='/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/4_Credentials/.gh-config'`.
- Read whole: the stamped kit `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-11_B3039B_SEAT-X461_oxpd-up-lab-held-jobs.md` (its Stamp S1/S2 corrections are part of it: rules 1229, --total 6338); the drafter report `.../2026-12-11_B3039B_DRAFTER-REPORT.md`; the seat's STATUS `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/1_Project_Definition/Briefs/2026-12-11_B3039B_X461_STATUS.md` (its 'Open' items 1-3 are deviations to judge); `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/CLAUDE.md`.
- The design is Tuesday's (inside the product owner's 2026-12-11 instruction to build Universal Print for a Sunday test), never the product owner's own design.

## Reader A (whole lane)
1. Diff b5569e92..a107346e against the kit's RULES 1-3 (the two types, T1-T9, T-PDF, M1-M5) and the Stamp: any change the kit did not name is a finding.
2. Every comment and the commit message must be TRUE at a107346e (cite file:line).
3. Do cells LB01-LB08 pin what they name? Relay red-first and the four mutants (mDefaultOn, mNoPrint, mUnknownSent, mLenient) from STATUS against the kit's predicted reds (mDefaultOn must red UP05 and UP17 too). Judge the seat's three 'Open' deviations (no branch CodeQL; the undo check done by cmp instead of git diff --quiet; TestPage sha read by reflection).
4. **PR body draft** under `## PR BODY`: what changed, why off by default, cells, mutants as measured (relayed), hosted numbers from STATUS (relayed), NOT RUN (the printer, the lab image's setting, any cloud service), records line (backlog 400). No seat ids, B-numbers or person names; ASCII only; no code fences.

## Reader B (adversarial: a configuration gate and a print path)
1. The default: prove from code that every configuration a shipped or packaged host can have (absent, empty, off, and any packaged json or env in `packaging/` and `*.json`) selects NotWiredHeldJobs; that an unknown value refuses the build by its key; and that no case-folding, whitespace or list value turns the lab on.
2. With the lab on: can a release print on a device other than the session's own, print more than once per listed job id, print for an id that is not one of the three, or swallow a cancellation? Does an unknown device refuse before any print? Is TestPage() a fresh array each call (no shared mutable bytes)?
3. Anything that reaches a network, a Microsoft endpoint, a log of user data, or a file; anything that changes the 503 behaviour with the lab off.
4. Hosted: check-runs on a107346e by GET; STATUS's hosted line (expect total 6338, rules 1229). Any seat id, B-number, person name or non-ASCII in the message or files.

## Rules
Model Opus. Never open `4_Credentials/` or `3_Access_Keys/` files (passing GH_CONFIG_DIR by path is fine). Never `cd`. Never type a clock (print `date`). No GitHub writes. No writes anywhere under `!CODING`. Severity: Blocker/Major/Minor/Info; GO = no Blocker or Major.
