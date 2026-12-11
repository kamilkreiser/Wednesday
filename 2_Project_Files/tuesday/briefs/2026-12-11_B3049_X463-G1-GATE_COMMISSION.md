# COMMISSION B3049 (Tuesday s549, Fri 2026-12-11): G1 round 1, TWO readers, OXPd_2 X463 (lane UP4 re-cut, kit B3045A: cloud IPP client in a new library Datasec.Suite.UniversalPrint.Cloud, fakes only). Read only except your own verdict file.

You are ONE of two readers; your prompt says A or B. Output ONE file: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-11_B3049_verify/VERDICT-X463-<A|B>.md` (create the folder). Its last line is exactly `VERDICT B3049<A|B>: GO` or `VERDICT B3049<A|B>: NO GO <one line>`. Write a first line early and keep the file current. Reply to Tuesday in under 60 words.

## Subject
- Repo datasecau/OXPd_2. Main `7d93e45f3a7065f9b85b2c22959f22621ae9a37f`. Branch `b3045a/x463-oxpd-up-cloud-ipp-client` at `ef92d7d01f804c70964393527e34897852fd9a0b`: one commit on 7d93e45f (ahead 1, behind 0, by Tuesday's compare GET). Eleven files: A src/Datasec.Suite.UniversalPrint.Cloud/{CloudIppClient,CloudIppClientOptions,CloudIppError,CloudIppException}.cs, its .csproj and packages.lock.json, tests/Datasec.Suite.UniversalPrint.Tests/Cloud/{CloudIppClientTests,FakeCloudHandler}.cs; M Datasec.Suite.slnx, tests/Datasec.Suite.UniversalPrint.Tests/{Datasec.Suite.UniversalPrint.Tests.csproj,packages.lock.json}. Re-read the list by GET and print it; it must equal `<lane>/gate/owned_x463.txt`.
- Lane `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/.tools/b3045a-x463/` (clone at `clone/`, print its HEAD, expect ef92d7d0). `git --no-optional-locks` read verbs only; never fetch, checkout, commit or worktree. `logs/`, `gate/`, `keep/` read only. No dotnet runs: relay the seat's runs from STATUS and say so. GitHub: `gh api -X GET` under `GH_CONFIG_DIR='/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/4_Credentials/.gh-config'`.
- Read whole: the stamped kit `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-11_B3045A_SEAT-X463_oxpd-up-cloud-ipp-client.md` (its Stamp S1/S2 corrections are part of it: rules 1227, --total 6322); the drafter report `.../2026-12-11_B3045A_DRAFTER-REPORT.md`; the seat's STATUS `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/1_Project_Definition/Briefs/2026-12-11_B3045A_X463_STATUS.md`; the predecessor's HANDOVER `.../Briefs/2026-12-11_B3039C_X462_HANDOVER.md` (why the client left UniversalPrint: SurfaceTests L03); `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/CLAUDE.md`.
- Record lines Tuesday carries: the first UP4 kit (B3039C, seat X462) placed the client inside UniversalPrint and was stopped by L03, a fault of the drafter and of Tuesday's stamp; L03 was kept by Tuesday's ruling.

## Reader A (whole lane)
1. Diff 7d93e45f..ef92d7d0 against the kit's RULES 1-4 (E1-E3, F1-F3, P-lines, RESULT sha256) and the Stamp: any change the kit did not name is a finding.
2. Every comment and the commit message (M1-M7) must be TRUE at ef92d7d0 (cite file:line).
3. Do cells CX01-CX09 pin what they name? Relay red-first (STUB 26/25) and the five mutants from STATUS against the kit's predictions; does L03 still pass and still read the UniversalPrint library?
4. **PR body draft** under `## PR BODY`: what changed, why a new library, cells, mutants as measured (relayed), hosted numbers from STATUS (relayed), NOT RUN (the print service, any tenant, the printer), records line (backlog 191 in part). No seat ids, B-numbers or person names; ASCII only; no code fences.

## Reader B (adversarial, security surface: a bearer token and a host allow-list)
1. CloudIppClient: can a request ever reach a host not on the allow-list (case, trailing dot, port, userinfo, IDN, redirects followed by the handler)? Default options allow no host: prove it from code.
2. The token: can it reach a log, an exception message, a non-allowed host or a resend? Does 401/403 drop the held token on every path, and is nothing resent? Token bytes 0x21..0x7E enforced before use?
3. Does the new project reference anything that drags network code back into UniversalPrint (L03), or does UniversalPrint reference Cloud (it must not)? Read both csproj files and the slnx.
4. Hosted: check-runs on ef92d7d0 by GET, STATUS's hosted line (expect total 6322, rules 1227). Any seat id, B-number, person name or non-ASCII in the message or files.

## Rules
Model Opus. Never open `4_Credentials/` or `3_Access_Keys/` files (passing GH_CONFIG_DIR by path is fine). Never `cd`. Never type a clock (print `date`). No GitHub writes. No writes anywhere under `!CODING`. Severity: Blocker/Major/Minor/Info; GO = no Blocker or Major.
