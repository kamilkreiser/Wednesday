**HARD HOLD: NOT TO BE LAUNCHED until Tuesday writes Kam's confirmation into S-slot KAM-B11-AGREEMENT** (the owner's agreement covers HP's files, commit 5e36d8dca4; Kam confirms it covers Beta 11: B2873 section 7).

From Tuesday, Datasec / OXPd_2. **STATUS is the channel**; a question is a last line `STOPPED: NEEDS TUESDAY <one question>`. **Seat X394 (kit B2882B): the OXPd 2 contract inputs move from HP's Beta 10 to Beta 11; `Generated/` is regenerated (B2873 K1).** One commit. Gate **G1**. Model `claude-opus-5-5`. **The drafter compiled and ran nothing here.**

## WHY (MEASURED at main e1fca7a8 by tarball GET; `B11` = `/Volumes/DEV-Working/Datasec/WIP/OXPd2-SDK-Beta-11/OXPd2_SDK_Beta11_20261711/specifications`, READ-ONLY)
- `contracts/oxpd2/inputs.sha256` lists 37 inputs (Beta 10, RELAYED B2873). B11 holds 36 of the 37 paths (`hp/com.hp.ext.types.authentication/1/0/openapi.json` absent), all 36 with a new sha256; their `$ref`s reach no other file (DERIVED), so none is added.
- Pins: `tests/Datasec.Suite.Contracts.Tests/RegenerationTests.cs:106-142` (37 rows; `:129` is the dropped input), `:172` 16 clients, `:173` 201 operations; `InputsTests.cs:215` 37 lines, `:254-256` refs 3819 / 365 / 146.
- No writer in the repo: `Oxpd2Generator.Generate` (`contracts/oxpd2/generator/Oxpd2Generator.cs:27`, System.* only) is compiled into the Contracts tests, which only compare.

## THE RULES TO BUILD (CLOSED; else a STOP question)
1. **Inputs.** For each of the 36 paths: copy `B11/<path without hp/>` over `contracts/oxpd2/<path>`. Move `contracts/oxpd2/hp/com.hp.ext.types.authentication/` into `<lane>/_quarantine/`. `inputs.sha256` = for each BASE line except the dropped one, `<sha256 of the new file>  <path>`, same (ordinal) order, LF, final LF: 36 lines; its own sha256 `092ecc6ce80d154356d30c70a69395b6570697c267e5faec4b892daf971f11b0` (DERIVED from B11; another value: STOP).
2. **Regenerate.** `<lane>/scratch/regen/regen.csproj` (`Exe`, `net10.0`, ImplicitUsings and Nullable on, `<Compile Include="<clone>/contracts/oxpd2/generator/**/*.cs" />`) and `Program.cs`: call `Datasec.Suite.Contracts.Generator.Oxpd2Generator.Generate(args[0])`, write each `(Path, Text)` under `args[1]` as UTF-8, no BOM, print `WROTE <n>`. Generate into an empty `<lane>/scratch/gen-out`; move the clone's `src/Datasec.Suite.Adapters.Oxpd2/Generated/` to `<lane>/_quarantine/`; copy gen-out in, and `.gitattributes` back. Never commit the writer. A generator exception: STOP question.
3. **Counts.** `RegenerationTests.cs`: delete the `:129` row; change these rows (ops ~ schemas, old -> new, DERIVED; the replica reproduced all 37 BASE rows): application 30~207 -> 30~208; authentication bundle 8~88 -> 8~98; authentication serviceTarget 4~0 -> 4~15; copy 13~141 -> 13~150; jobStatistics bundle 6~146 -> 6~154; printJob 3~18 -> 4~20; scanJob bundle 15~226 -> 15~260; solutionManager 36~174 -> 38~229; usbAccessories bundle 23~138 -> 25~157; userPolicy bundle 15~111 -> 15~119; webHook 3~23 -> 3~71; types.actions 0~4 -> 0~5; commonTypes 0~25 -> 0~26; imaging 0~42 -> 0~49; job 0~11 -> 0~12; targetTypes 0~84 -> 0~92. `:173` 201 -> 206 (`:172` stays 16). `:100` `the 37 inputs` -> `the 36 inputs`. `InputsTests.cs:215` 37 -> 36; `:254` 3819 -> 4382, `:255` 365 -> 403, `:256` 146 -> 137 (DERIVED, same replica). A DERIVED number disproved: STOP question.
4. Nothing else. **CLARIFICATIONS.md: this seat adds NOTHING.**

## PLACES
**BASE** = S2's main. `<project>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2`; `<lane>` = `<project>/.tools/b2882b-x394`; `<clone>` = `<lane>/clone`; `<src>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s487/d2830/kit-tools-a` (READ-ONLY; copy `clone.py`, `heavy.py`, `hosted3.py`, `words.py`); `<briefs>` = `<project>/1_Project_Definition/Briefs`. Branch `b2882b/x394-contracts-b11`, push only it; Tuesday squash-lands. Never `cd`.

## OWNED PATHS AND PARTITION
`git diff --name-status --no-renames <BASE>` lists only: `contracts/oxpd2/hp/**` (36 `M`, 1 `D`), `contracts/oxpd2/inputs.sha256` `M`, `src/Datasec.Suite.Adapters.Oxpd2/Generated/**` (`M`/`A`/`D`), `tests/Datasec.Suite.Contracts.Tests/RegenerationTests.cs` `M`, `tests/Datasec.Suite.Contracts.Tests/InputsTests.cs` `M`, plus, under Q1 (a), `ClientTests.cs`, `TolerantReadingTests.cs`, `BodyReadTests.cs` in that folder (`<lane>/gate/owned_x394.txt`). Any other path: STOP. Kit B2882A (X393) owns only `tests/Datasec.Suite.Identity.Entra.Tests/EntraTests.cs`: disjoint; touching it is a STOP.

## REFUSE AT ONCE (Step 0, before `<lane>` exists)
S-slot KAM-B11-AGREEMENT empty or not quoting Kam; any other Stamp slot unfilled; the last line not `READ-WHOLE-BY-TUESDAY: DONE`; a `<src>` sha256 not as S6; `<lane>` exists; `matching-refs/heads/b2882b` by GET not 0 (control `heads/b2875a`: 1 at drafting); dotnet not 10.0.404; a pane S3 does not allow; `B11` absent or `ls B11 | wc -l` not 35.

## THE WORK
0. FIRST line of `<briefs>/2026-12-09_B2882B_X394_STATUS.md`: `PROGRESS B2882B-X394: PENDING`, within 5 minutes; REFUSE AT ONCE; `cp -n` this kit into `<briefs>`, `cmp`. Steps append `WORKING: Step <n> <clock>`.
1. **Setup, PRIOR WORK, BASE.** `<lane>/{logs,scratch,_quarantine/locks,dotnet-home,gate,keep}`; `cp` the tools; `gate/owned_x394.txt`, `gate/commit-message-x394.txt` (subject `OXPd 2 contracts: HP's Beta 11 specification inputs, regenerated clients and models`; one body line), sha256 in STATUS; `clone.py '<clone>' seat`; `switch -c` at S2. PRIOR WORK: open PRs (GET, with files) on an owned path: STOP (0 at drafting; PR 269 touches only Entra files); branches `b1993/fk-contract-runtime-follow-ups`, `b2014/ct-oxpd1-contracts-steps-2-4`, `b2185/x94-oxpd1-contracts-l1c` name contracts: print their last commit date. BASE (HEAVY): locked restore, build, whole solution; per-assembly Totals (0: STOP).
2. **Rule 1.** `shasum -a 256 contracts/oxpd2/inputs.sha256` as Rule 1.
3. **Rule 2.** `WROTE <n>`; Generated `git status --porcelain` counted by letter.
4. **Rule 3**, then build `0 Warning(s)`. Errors: each site (file:line, CS code) under FOLLOW-UPS, no fix, `STOPPED: NEEDS TUESDAY regenerated types break <n> sites: follow-up kit?`.
5. **Contracts and adapter tests.** `tests/Datasec.Suite.Contracts.Tests` and `tests/Datasec.Suite.Adapters.Oxpd2.Tests` whole: Failed 0. A red count line per Q1; any other red: STOP question naming the cell and message.
6. **Review the generated diff** (STATUS, each with its sites): (a) `solutionId` swap: the `SolutionId` lines of the `Generated/SolutionManager` diff; PREDICTED still `string` with the uuid pattern. (b) Media types: `Generated/Targets/Oxpd2InboundCatalogue.cs`, 10 entries each gain one `application/com.hp.ext.service.<svc>.version.1.type.<T>+json` (DERIVED); `Generated/Runtime/Oxpd2ClientCore.cs:36` still `application/json`; `Callbacks/Oxpd2CallbackHandler.cs:268` unchanged (K3). (c) License Manager (GUID -> 64-bit): 0 sites, no input reaches it (`licenseId` over `Generated` 0; control `SolutionId` above 0). (d) `Alternates` becomes a list (K2).
7. **Chain** (`CI=true`, `-p:NuGetAudit=false` on every restore/build/publish; restore `--locked-mode`): `git add -A` the owned paths only; OWNED PATHS; lock files equal BASE; whole solution `failed: 0` (`TIMEOUT=1800`), per-assembly Totals against Step 1; the four `ci.yml` publishes with `release_guard.py`; `unittest` 162; `repo_rules.py .`.
8. **CHECKS:** OWNED PATHS by program (plant `Callbacks/Oxpd2CallbackHandler.cs`: fires; quarantine); `gitleaks git --staged` clean (planted `ghp_` finds 1); `words.py` on the message and the two test files' added lines (`--control`: `CONTROL FIRED: 13 of 13`); non-ASCII ADDED outside `contracts/oxpd2/hp` 0; CodeQL NOT RUN.
9. **Commit, push, hosted.** ONE commit `-F` the message file, the repo's configured identity only (never `git -c user.*` or `GIT_AUTHOR_*`/`GIT_COMMITTER_*`); print `git log --format='%h %ae | %ce' -1`. Main moved (GET): STOP question `main moved to <sha40>: rebase?`. Push, no force. `hosted3.py <sha40> '<lane>/logs/hosted' --wait --total <S2 total + (Step 7 whole Total - Step 1 whole Total)> --rules <Step 7's count> --skipped-linux 4 --skipped-windows 21 --unit 162 --floor 162 --hardened-scan --guard-linux 48 --guard-windows 49`. Red: STOP, never re-run.
10. **CONTEXT:** ~70% no new step; ~75% stop, `<briefs>/2026-12-09_B2882B_X394_HANDOVER.md`, last line `HANDOVER B2882B-X394: next <step> | done <steps>`. STATUS: a section per step, PRIOR WORK, REVIEW, FOLLOW-UPS, 247, 204, DEVIATIONS, NOT RUN. **LAST LINE:** `READY B2882B-X394: <sha40>` | `STOPPED: NEEDS TUESDAY <q>` | `BLOCKED: <reason>` | the HANDOVER line.

## READ LIST (at BASE)
`<project>/CLAUDE.md`; `RegenerationTests.cs`; `InputsTests.cs` 200-260; `Oxpd2Generator.cs` 1-60.

## HEAVY, HOLDS
ONE OXPd slot via `<lane>/gate/heavy.py`, a new label per job; never move another lane's lock; a restore error but NU1900: STOP. RECORDED, never a STOP: 247 (a Server cell at its 120 s bound) and 204 (a lone red of `ContextTests.N08`/`.N14`, `ScanTests.S08`/`.S11`, `WriteTests.W05`, Lab `Oxpd1WriteTests.V04`); hosted red: STOP. No printer, simulator, Azure, deploy, relay, human message or Jira; never delete (quarantine); no B-number, seat id or name in the repo. A READY without `## PRIOR WORK` is returned. **No history.md entry.**

## Questions with defaults
Q1 other count pins go red (MEASURED pins, red PREDICTED: `ClientTests.cs:185`, `:337`, `:338`, `:396` (201), `TolerantReadingTests.cs:249`, `:334`, `:335`, `:692`, `:693`, `BodyReadTests.cs:164`, `:185`, `:211`): (a) the seat changes ONLY those count literals to the values the run printed (old -> new in STATUS) and adds the files to OWNED; (b) STOP question listing them. Q2 add B11's unreached `action`, `licenseManager`, `optionProfile`, `usb`: (a) no; (b) yes. Q3 a build break: (a) STOP with the list (Step 4); (b) none.

## Stamp
- (S1) STAMP: ____
- (S2) BASE (main sha40; hosted total; rules count): ____
- (S3) PANES AND SLOT: ____
- (S4) Q-ANSWERS: ____
- (S5) MODEL-AND-LEVEL: ____
- (S6) TOOLS-SHA (`<src>` files): ____
- (S7) HARD-STOP (start, push-by, READY-by, stop): ____
- (S8) KAM-B11-AGREEMENT (Kam's words, verbatim, with clock): ____

READ-WHOLE-BY-TUESDAY: ____
