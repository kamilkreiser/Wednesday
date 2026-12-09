**HARD HOLD: NOT TO BE LAUNCHED until Tuesday fills S8 KAM-B11-AGREEMENT** (as B2882B).

From Tuesday, Datasec / OXPd_2. **STATUS is the channel**; a question is a last line `STOPPED: NEEDS TUESDAY <one question>`. **Seat X394R (kit B2890A; re-run of X394, which STOPPED at its Rule 2): the OXPd 2 contract inputs move from HP's Beta 10 to Beta 11, `Generated/` regenerated, on the main holding X397's generator fix.** One commit, gate **G1**, model `claude-opus-5-5`. **The drafter ran nothing: a failure traceable to this kit's wording is a STOP question.**

## WHY (MEASURED by GET at X397's head 17d249c1, stand-in for S2; each file below byte-equal at main 586ff295 but `GU`; `GU` = `contracts/oxpd2/generator/Oxpd2Unit.cs`, `CT` = `tests/Datasec.Suite.Contracts.Tests`, `B11` = `/Volumes/DEV-Working/Datasec/WIP/OXPd2-SDK-Beta-11/OXPd2_SDK_Beta11_20261711/specifications`, READ-ONLY)
- X394 STOPPED at f810c296 (RELAYED, its STATUS Step 3): its writer threw at `GU:524` on scanJob's target `POST_`, whose B11 body is a one-arm `anyOf`.
- X397 (head 17d249c1, hosted pending at drafting) reads the wrapper as its arm (`GU:274-282` R1/R3, `:474-477` R2). Its STATUS Step 4 (MEASURED) on the same 36 B11 inputs: rc 0, 85 files written, scanJob POST typed as its model; installRemote, installSolution bodies JsonElement (a LIMIT).
- Pins (17d249c1): `CT/RegenerationTests.cs:100` `the 37 inputs`, `:106-142` 37 rows (`:129` types.authentication), `:172` 16, `:173` 201, `:180-181` 12 / 10; `CT/InputsTests.cs:215` 37, `:254-256` 3819 / 365 / 146. `Oxpd2Generator.cs:52` Report counts from the documents, so X397 leaves Rule 3's numbers as they were. No Theory in either file: a deleted row moves no Total.

## RULES (CLOSED; else a STOP question)
1. **Inputs.** For each of the 36 paths: copy `B11/<path without hp/>` over `contracts/oxpd2/<path>`. Move `contracts/oxpd2/hp/com.hp.ext.types.authentication/` into `<lane>/_quarantine/`. `inputs.sha256` = each BASE line but the dropped one, `<sha256 of the new file>  <path>`, same order, LF, final LF: 36 lines; its own sha256 `092ecc6ce80d154356d30c70a69395b6570697c267e5faec4b892daf971f11b0` (MEASURED by X394 and X397; another: STOP).
2. **Regenerate.** `<lane>/scratch/regen/regen.csproj` (`Exe`, `net10.0`, ImplicitUsings and Nullable on, `<Compile Include="<clone>/contracts/oxpd2/generator/**/*.cs" />`) and `Program.cs`: `Oxpd2Generator.Generate(args[0])`, each `(Path, Text)` under `args[1]`, UTF-8 no BOM, print `WROTE <n>`. Into empty `<lane>/scratch/gen-out`; move the clone's `src/Datasec.Suite.Adapters.Oxpd2/Generated/` (86 files at 586ff295) to `<lane>/_quarantine/`; copy gen-out in, `.gitattributes` back. Never commit the writer. A generator exception: STOP question. `<n>` not 85 (X397 MEASURED): STOP question.
3. **Counts** (DERIVED, B2882B; a disproved one: STOP question). `RegenerationTests.cs`: delete the `:129` row; rows (ops ~ schemas): application 30~207 -> 30~208; authentication bundle 8~88 -> 8~98; authentication serviceTarget 4~0 -> 4~15; copy 13~141 -> 13~150; jobStatistics bundle 6~146 -> 6~154; printJob 3~18 -> 4~20; scanJob bundle 15~226 -> 15~260; solutionManager 36~174 -> 38~229; usbAccessories bundle 23~138 -> 25~157; userPolicy bundle 15~111 -> 15~119; webHook 3~23 -> 3~71; types.actions 0~4 -> 0~5; commonTypes 0~25 -> 0~26; imaging 0~42 -> 0~49; job 0~11 -> 0~12; targetTypes 0~84 -> 0~92. `:173` 201 -> 206; `:172` stays 16; `:180-181` stay 12 / 10 (PREDICTED). `:100` `the 37 inputs` -> `the 36 inputs`. `InputsTests.cs:215` 37 -> 36; `:254` 3819 -> 4382, `:255` 365 -> 403, `:256` 146 -> 137.
4. Nothing else. **CLARIFICATIONS.md: NOTHING.** `GU` and `CT/GeneratorShapeTests.cs` are X397's, never yours.

## PLACES
**BASE** = S2's main. `<project>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2`; `<lane>` = `<project>/.tools/b2890a-x394r`; `<clone>` = `<lane>/clone`; `<src>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s487/d2830/kit-tools-a` (READ-ONLY; copy `clone.py`, `heavy.py`, `hosted3.py`, `words.py`); `<briefs>` = `<project>/1_Project_Definition/Briefs`. Branch `b2890a/x394r-contracts-b11-refresh`, push only it; Tuesday squash-lands. Never `cd`, not in a subshell either. **The old lane `.tools/b2882b-x394` is not yours: never touch it.**
**OWNED PATHS** (`<lane>/gate/owned_x394r.txt`): `git diff --name-status --no-renames <BASE>` lists only `contracts/oxpd2/hp/**` (36 `M`, 1 `D`), `contracts/oxpd2/inputs.sha256` `M`, `src/Datasec.Suite.Adapters.Oxpd2/Generated/**` (`M`/`A`/`D`), `CT/RegenerationTests.cs` `M`, `CT/InputsTests.cs` `M`, plus under Q1 (a) `CT/ClientTests.cs`, `CT/TolerantReadingTests.cs`, `CT/BodyReadTests.cs`. Any other path: STOP.

## REFUSE AT ONCE (Step 0, before `<lane>` exists)
S8 empty or not quoting Kam; any other slot unfilled; the last line not `READ-WHOLE-BY-TUESDAY: DONE`; a `<src>` sha256 not S6's; `<lane>` exists; `matching-refs/heads/b2890a` by GET not 0 (control `heads/b2836`: 4); dotnet not 10.0.404; a pane S3 does not allow; an `x394r` name in `<briefs>` (your STATUS and kit copy aside); `B11` absent or `ls B11 | wc -l` not 35. **X397 not in S2's main:** `GU` blob sha at S2 (GET contents `.sha`) not `f2a28184de81ce9902a8b8bf625104adb60e3528` (X397's head) or `CT/GeneratorShapeTests.cs` absent at S2.

## THE WORK
0. FIRST line of `<briefs>/2026-12-09_B2890A_X394R_STATUS.md`: `PROGRESS B2890A-X394R: PENDING`, within 5 minutes; REFUSE AT ONCE; `cp -n` this kit into `<briefs>`, `cmp`. Each step appends `WORKING: Step <n> <what> <clock>` (`date` in that command).
1. **Setup, PRIOR WORK, BASE.** `<lane>/{logs,scratch,_quarantine/locks,dotnet-home,gate,keep}`; tools; owned list; `gate/commit-message-x394r.txt` (subject `OXPd 2 contracts: HP's Beta 11 specification inputs, regenerated clients and models`; one body line), sha256 in STATUS; `clone.py '<clone>' seat`; `switch -c` at S2. PRIOR WORK by GET: an open PR on an owned path: STOP. BASE (HEAVY): locked restore, build, whole solution Total (PREDICTED 5950 + 8), then `CT` and `tests/Datasec.Suite.Adapters.Oxpd2.Tests` run alone (PREDICTED 160, 89); 0: STOP.
2. **Rule 1.** `shasum -a 256 contracts/oxpd2/inputs.sha256` as Rule 1; each line re-hashed against its file: 0 bad.
3. **Rule 2.** `WROTE <n>`; Generated `git status --porcelain` counted by letter. Control (recorded, never a STOP): gen-out against X397's lane `scratch/b11-out-after` by `diff -rq`, read-only (PREDICTED identical).
4. **Rule 3**, then build `0 Warning(s)`. Errors: each site (file:line, CS code) under FOLLOW-UPS, `STOPPED: NEEDS TUESDAY regenerated types break <n> sites: follow-up kit?`.
5. **Contracts and adapter tests**, whole: Failed 0, each Total = Step 1's. A red count pin per Q1; any other red: STOP question naming the cell and message.
6. **Review the generated diff** (STATUS, each with its sites): (a) `SolutionId` in `Generated/SolutionManager`: PREDICTED `string`, uuid pattern. (b) `Oxpd2InboundCatalogue.cs`: 10 entries each gain one vendor `+json` type (DERIVED); `Oxpd2ClientCore.cs:36` still `application/json`. (c) `licenseId` over Generated 0 (control `SolutionId` above 0). (d) `Alternates` becomes a list. (e) initiateLaunch, exec, configurationManager import bodies typed as models. (f) installRemote, installSolution: JsonElement body (models in Beta 10; 0 hand-written callers): a LIMIT.
7. **Chain** (`CI=true`, `-p:NuGetAudit=false` on every restore/build/publish; restore `--locked-mode`): `git add -A` the owned paths only; OWNED PATHS; lock files equal BASE; whole solution `failed: 0` (`TIMEOUT=1800`), Total = Step 1's (PREDICTED); the four `ci.yml` publishes with `release_guard.py`; `unittest` 162; `repo_rules.py .`.
8. **CHECKS:** OWNED PATHS by program (plant `Callbacks/Oxpd2CallbackHandler.cs`: fires; quarantine); `gitleaks git --staged` clean (planted `ghp_` finds 1); `words.py` on the message and the test files' added lines (`--control`: `CONTROL FIRED: 13 of 13`); non-ASCII ADDED outside `contracts/oxpd2/hp` 0 (planted `\xc3\xbc` counts 1); CodeQL NOT RUN.
9. **Commit, push, hosted.** ONE commit `-F` the message file, configured identity only (no `git -c user.*`, no `GIT_*` identity); print `git log --format='%h %ae | %ce' -1`. GET main; moved: `STOPPED: NEEDS TUESDAY main moved to <sha40>: rebase?`. Push by sha, no force. `hosted3.py <sha40> '<lane>/logs/hosted' --wait --total <S2 total + (Step 7 - Step 1)> --rules <Step 7's count> --skipped-linux 4 --skipped-windows 21 --unit 162 --floor 162 --hardened-scan --guard-linux 48 --guard-windows 49`. Red: STOP, never re-run.
10. **CONTEXT:** ~70% no new step; ~75% `<briefs>/2026-12-09_B2890A_X394R_HANDOVER.md`, last line `HANDOVER B2890A-X394R: next <step> | done <steps>`. STATUS: per step, PRIOR WORK, REVIEW, FOLLOW-UPS, 247, 204, DEVIATIONS, NOT RUN (a READY without PRIOR WORK is returned). **LAST LINE:** `READY B2890A-X394R: <sha40>` | `STOPPED: NEEDS TUESDAY <q>` | `BLOCKED: <reason>` | the HANDOVER line.

## READ LIST, HEAVY, HOLDS
At BASE: `<project>/CLAUDE.md`; `CT/RegenerationTests.cs`; `CT/InputsTests.cs` 200-260; `Oxpd2Generator.cs` 1-62.
ONE OXPd slot via `<lane>/gate/heavy.py`, a new label per job; a restore error but NU1900: STOP. RECORDED, never a STOP: 247 (a Server cell at 120 s), 204 (a lone red of `ContextTests.N08`/`.N14`, `ScanTests.S08`/`.S11`, `WriteTests.W05`, `Oxpd1WriteTests.V04`); hosted red: STOP. No printer, Azure, deploy or human message; never delete (quarantine); no B-number or seat id in the repo; STATUS via temp file and `os.replace`. **No history.md entry.**

## Questions with defaults
Q1 other count pins go red (MEASURED at 17d249c1: `CT/ClientTests.cs:185`, `:337`, `:338`, `:396`; `CT/TolerantReadingTests.cs:249`, `:334`, `:335`, `:692`, `:693`; `CT/BodyReadTests.cs:164`, `:185`, `:211`; PREDICTED `:337` 1014 -> 1040, `:396` 201 -> 206): (a) the seat changes ONLY those literals to the printed values (old -> new in STATUS); (b) STOP listing them. Q2 add B11's unreached `action`, `licenseManager`, `optionProfile`, `usb`: (a) no; (b) yes. Q3 a build break: (a) STOP with the list (Step 4).

## Stamp
- (S1) STAMP: ____
- (S2) BASE (main sha40 holding X397; whole Total; rules count): ____
- (S3) PANES AND SLOT: ____
- (S4) Q-ANSWERS: ____
- (S5) MODEL-AND-LEVEL: ____
- (S6) TOOLS-SHA (`<src>` files): ____
- (S7) HARD-STOP (start, push-by, READY-by, stop): ____
- (S8) KAM-B11-AGREEMENT (Kam's words, verbatim, with clock; card b; Beta 11 coverage as TUESDAY'S READING): ____

READ-WHOLE-BY-TUESDAY: ____
