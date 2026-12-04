# COMMISSION B2628 (Tuesday s405, 2026-12-05, after X264's READY `9fb1394ceca4c64973c90eee50532cdd0f9dbad3` and PR 187's opening by s405): G1 gate of OXPd seat X264 (lane F of B2620: a shape-only frame recorder behind the OXPd 1.x agent route, owed 270's code half; kit B2620F), round 1 of 2

**Read-only reviewer** on Opus 5.5 (the project's model line, `<project>/CLAUDE.md:7`). Row G1 (security class: the change reads the bytes of the sign-in agent's requests and writes a log line). Verdict form: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-04_B2599_verify/VERDICT.md` (form only). Method and limits: those of the sibling gate `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-05_B2625_G1-GATE-X262_COMMISSION.md` (read it; its **Limits** pointer to B2603's **Limits.** paragraph applies token for token), with these changes: your copy folder is `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s405/d2628/`; the tarballs are of the head `9fb1394ceca4c64973c90eee50532cdd0f9dbad3`, its base `bf950869242df2b24db9f81a3f798d2dbbc6d5a6`, and current main `d515a9714218d571949297e4dac5797b304b799c`; the seat's lane folder `<project>/.tools/b2620f-x264/` is READ-ONLY to you. No dotnet. Never `cd`. If a harness-saved large output lands under a `4_Credentials` path, do not open it; re-run narrower.

`<project>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2`. GitHub reads: `GH_CONFIG_DIR=/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/4_Credentials/.gh-config`, `gh api -X GET` only.

Write ONLY under `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-05_B2628_verify/` (create it; STOP if it already holds anything): `VERDICT.md`, whose LAST line is exactly `GATE B2628-X264: <GO|GO WITH FINDINGS|NO GO>`. GET `pulls/187`: grade any title or body claim the diff does not make true.

**Facts (Tuesday's GET just before this was written):** compare `main...9fb1394c`: ahead 1, **behind 1**, merge base bf950869, 3 files: `A src/Datasec.Suite.Server/Oxpd1/AgentFrameRecorder.cs` +446, `M src/Datasec.Suite.Server/Oxpd1/AgentRoute.cs` +8 -2, `A tests/Datasec.Suite.Server.Tests/AgentFrameRecorderCellTests.cs` +459. The one commit main gained after the seat's push is PR 186's squash d515a971 (lane G: `SV/Oxpd1/Oxpd1OnboardAgentVerb.cs`, `SV/README.md`, `ST/SecretPutEntraTests.cs`). The kit forbids a rebase after the first push; the PR is opened as is. STATUS reads `HOSTED 9fb1394c...: PASS`.

## Read whole
- The kit, stamped: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-05_B2620F_SEAT-X264_oxpd1-agent-frame-recorder.md` (D1 to D6, THE FILES, THE CELLS, THE MUTANTS, THE REQUIRED SECTION, OUTSIDE THE FRAME, FOR TUESDAY, the Stamp).
- STATUS `<project>/1_Project_Definition/Briefs/2026-12-05_B2620F_X264_STATUS.md`.
- The diff `bf950869..9fb1394c` whole (913 added lines predicted).
- The seat's compile-pass and mutant logs in its lane.

## The ask (the kit's FOR TUESDAY G1 brief, verbatim in substance, plus the behind-1 check)
1. Can ANY value of a request reach the line, a scope, an exception text or a buffer that outlives the request (D2)? Read `Describe`, `Counter.Add`, `Finish`, the capture stream's fields and its disposal yourself.
2. Is the recorder off for every switch value but the exact `on`, and off when `RequestServices` is null?
3. Is the route's answer unchanged on and off (FR04), and can a recorder failure (an exception inside it) ever change the answer or the status?
4. Does the reader ever ask for text inside the Header or the body's element?
5. Is the token question untouched (D1): no token is stored, logged or relayed by anything added?
6. Are the five mutants' red sets as predicted, each red for the reason its cell names? Do THE FILES' three AFTER hashes hold at the head?
7. **Behind 1:** confirm by GET that PR 186's three paths and this PR's three paths do not intersect, and that nothing in d515a971 changes a type, member or rig file these cells or `AgentRoute.cs` use (`ST/HostRig.cs`, `ST/AgentRig.cs`, `ST/CellBoundTests.cs`, `SV/ServerHost.cs`). If anything does, that is a Major (the squash would land an untested combination).
8. The hosted run and PR 187's checks and CodeQL (GET; if still running, say so and give what you have; never dismiss).

Grade each finding Blocker / Major / Minor / Info with its evidence line. A NO GO says exactly what a fix round must change. Finish with a reply under 120 words: the VERDICT line, counts by grade, each Blocker or Major in one line, the PR 187 check state you read.
