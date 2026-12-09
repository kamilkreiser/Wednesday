From Tuesday, Datasec / OXPd_2. **STATUS is the channel**; a question is a last line `STOPPED: NEEDS TUESDAY <one question>`. **Seat X405 (kit B2927A, lane L11 of plan read B2912): HP's OXPd 1.9 Action and Security service descriptions join `contracts/oxpd1/hp/` as byte copies from `OXPdLib-1.9.0.jar` (11 files per Q1), with the fingerprint list, C01's file count, the stub's port count and the README.** One commit, gate **G1**. No product code. The drafter ran no build: a failure traceable to this wording is a STOP question.

## WHY (MEASURED by the drafter 18:02-18:08 at main `898bfb32`, X401's head `18b63508` as BASE stand-in (X401 not landed; `ContractTests.cs` equal at both; X401 does not touch `SD`); `<zip>` = `/Volumes/DEV-Working/Datasec/WIP/OXpd1.9/hp-ext-XX-oxpd-1.9.0.x07.zip` (READ-ONLY, sha256 `03a2e397...5b95`); `<J>` = `META-INF/wsdls/` of its entry `OXPdLib/Java/lib/OXPdLib-1.9.0.jar` (sha256 `c900d787e534a1f2b2c8ef9620e95d349ba1c768ca9893e1f40e83c4cad02966`); `<hp>` = `http__www.hp.com_schemas_imaging_OXPd_`; `CR` = `contracts/oxpd1/README.md`; `OT` = `tests/Datasec.Suite.Adapters.Oxpd1.Tests`; `SD` = `OT/StubDevice.cs`)
- Who decided (RELAYED): card `datasec-oxpd-christmas-plan-19-1209` = b "Also build the 1.9 Action and Security services before Christmas" (C-371). The lane, file set, Q1's default and all wording are TUESDAY'S (B2912 LANES L11; X401 kit S4 Q2).
- **Files** (`find -type f` per folder): `<hp>service_action_2025_01_29/` 3 (`ActionSoap12Binding.wsdl`, `action.wsdl`, `action.xsd`), `<hp>service_actionagent_2025_01_29/` 3 (`ActionAgentSoap12Binding.wsdl`, `actionagent.wsdl`, `actionagent.xsd`), `<hp>service_security_2025_01_29/` 3 (`SecuritySoap12Binding.wsdl`, `security.wsdl`, `security.xsd`), `<hp>domain_action_2025_01_29/` 4 (`actiondomain.xsd` + 3 dummies), `<hp>faults_2010_04_14/` 4 (`faults.xsd` + 3 dummies). The 14 candidates (the 11 of Rule 1 and the 3 `domain_action` dummies): 0 CR, final LF, 0 BOM, 0 non-ASCII; manifest `SHA-256-Digest` equal 14 of 14 (planted byte: not equal). Non-dummy imports reach only `common.xsd` (listed), `actiondomain.xsd`, `faults.xsd`; no non-dummy file names a dummy.
- **Convention:** the 35-line list holds NO dummy (12 dummies of its own folders left out). Hence Q1.
- **Line ends:** X401 committed the jar's LF bytes (`tuesday/briefs/2026-12-09_B2925_verify/VERDICT-X401.md`: 35 of 35, 0 CR); `contracts/oxpd1/.gitattributes` = `* -text`. New files: jar bytes, LF.
- **The trap:** `SD:220-243` `AddressingNamespace` throws unless the `*Soap12Binding.wsdl` files hold exactly **11** ports (`:237`, message `:239`); `SD:287` calls it in `StartAsync` (77 calls in 12 `OT` files) and C07 calls it. The 3 new bindings add 1 port each: 14. **Byte copies alone turn `OT` red; Rule 4 changes 2 lines of `SD`.** `CR:28-31` already says the port count moves with this list.

## RULES (CLOSED; else a STOP question)
1. **Files (Q1 a).** Add exactly 11: the 9 of the three `service_*_2025_01_29` folders, `domain_action_2025_01_29/actiondomain.xsd`, `faults_2010_04_14/faults.xsd`; `cp <lane>/scratch/jar19/x/META-INF/wsdls/<p> <clone>/contracts/oxpd1/hp/<p>`. No dummy; no existing file changes; `.gitattributes` untouched.
2. **List.** `contracts/oxpd1/inputs.sha256` = BASE's 35 lines unchanged plus 11 `<sha256>  hp/<p>`, all sorted by path (`LC_ALL=C`), LF, final LF. Its sha256 MUST be `4ebad7d727f221d0adb808b2bf64c02e8bb385343e2b44ffd0792dd89034664b` (MEASURED); another: STOP. (Q1 b: 49 lines, `b80bd9e4677372a5b425333d564d290d90a4f91b7373c51a1f2ae15126a31ede`.)
3. **C01.** `OT/ContractTests.cs:66` `Assert.Equal(35, File.ReadAllText` -> `Assert.Equal(46, File.ReadAllText` (OLD once). Nothing else.
4. **Ports.** `SD:237` `if (ports != 11 || used.Count != 1)` -> `if (ports != 14 || used.Count != 1)`; `SD:239` `over eleven ports` -> `over fourteen ports` (each OLD once). Nothing else in `SD`.
5. **README.** `CR:5` `from: 35 files, byte for byte` -> `from: 46 files, byte for byte`; `CR:21` `(12 files; the bindings here now hold 11 ports in all)` -> `(12 files)`; after `CR:22` (ends `no work so far has needed it.`) insert exactly:
```
- **Which, for the 1.9 Action and Security services:** every file of the jar's 2025_01_29 `service_action`,
  `service_actionagent` and `service_security` folders, `actiondomain.xsd` of its `domain_action` folder, and
  `faults_2010_04_14/faults.xsd`, which `actionagent.xsd` imports: 11 files, as the jar holds them (LF). The bindings
  here now hold 14 ports in all. As in every other folder here, the jar's dummy files are not kept: no file here
  imports them.
```
   After (`/usr/bin/grep -o -c`): `46 files` 1, `35 files` 0, `14 ports` 1, `11 ports` 0 (control `/usr/bin/grep -i -c oxpd`, Step 1's print). Max column 119 (BASE's). **CLARIFICATIONS, BACKLOG, 02/03: NOTHING.**

## CENSUS (by program at the stand-in tarball: `grep -rn -i` of `contracts/oxpd1`, `Repo.Contracts`, `inputs.sha256`, `"oxpd1", "hp"`, `Soap12Binding`, `GetFiles(` over `src tests build .github`)
- CHANGED: list, `CR`, C01, `SD:237,239`.
- Folder globs, UNAFFECTED (DERIVED): C02 (`ContractTests.cs:70-94` plants 2; stays 2 once the 11 are listed); `SD:246-259` `NamespaceUse` (2004 namespace used 0 times in the 6 new `.wsdl`, MEASURED); `SD:262-280` `Bindings()`: 12 new soapActions, 0 collide with BASE's 106 (MEASURED); `OT/TestServiceTests.cs:28-61` T01/T02: no new non-Get name passes `IsReadName` (`src/Datasec.Suite.Adapters.Oxpd1/Oxpd1Read.cs:117-118`).
- By-name `.Single()` readers (12 sites in `OT`, Agents tests, `tests/Datasec.Suite.Server.Tests/SignInFakes.cs:300`): new basenames equal to one of the 35 (case-insensitive) 0 (control 35).
- Not readers: `tests/Datasec.Suite.Lab.Tests/StubDevice.cs`, `tests/Datasec.Suite.Onboarding.Tests/OnboardingStubDevice.cs` (0 contract reads); `build/repo_rules.py:111` R5 list is oxpd2; `ci.yml` reads no contract; no csproj includes them.
- `gitleaks` 8.30.1 (CI's, `ci.yml:138`) `dir` on the 14: 0 (planted: 1). R5 hash half: 14 vs 35210 Source_Documents files: 0 equal (planted control 2).
- PREDICTED: hosted cases +0; RULES +11 files.

## PLACES
**BASE** = S2's main. `<project>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2`; `<lane>` = `<project>/.tools/b2927a-x405`; `<clone>` = `<lane>/clone`; `<src>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s487/d2830/kit-tools-a` (READ-ONLY; copy `clone.py`, `heavy.py`, `hosted3.py`, `words.py`); `<briefs>` = `<project>/1_Project_Definition/Briefs`; `X395K` = `<briefs>/2026-12-09_B2887A_SEAT-X395_oxpd2-phone-entry-link-v2.md`. Branch `b2927a/x405-oxpd1-19-new-contracts`, push only it. Launch name `Datasec/OXPd2-X405`. Never `cd`.
**OWNED PATHS** (`<lane>/gate/owned_x405.txt`): `git diff --name-status --no-renames <BASE>` = exactly Rule 1's 11 `A` and 4 `M`: `contracts/oxpd1/inputs.sha256`, `CR`, `OT/ContractTests.cs`, `SD`. **Any other path (another test, `.gitattributes`, `src/**`, `contracts/oxpd2/**`, a dummy): STOP.** Disjoint by program (planted control per lane fired) from X399, X400, X402, X403, X404, R443/R444 and L14's commissioned paths; shares 2 paths with X401, which is BASE.

## REFUSE AT ONCE (Step 0, before `<lane>` exists)
A Stamp slot unfilled or the last line not `READ-WHOLE-BY-TUESDAY: DONE`; a `<src>` sha256 not S6's; `<lane>` exists; `matching-refs/heads/b2927a` not 0 (control `heads/b2836` 4); `<project>/.tools/dotnet/dotnet --version` not 10.0.404; a pane S3 does not allow; an `x405` name in `<briefs>` (STATUS, kit copy aside); `<zip>` sha256 not WHY's; **X401 not on BASE**: BASE's list sha256 not `2a4d97ff84bf011a5d8b2a3d6069eb62ae8f287c94b60731859f623e97f81359`, or any CR in BASE's `contracts/oxpd1/hp`; a `2025_01_29` or `faults` path already at BASE.

## THE WORK
0. FIRST line of `<briefs>/2026-12-09_B2927A_X405_STATUS.md`: `PROGRESS B2927A-X405: PENDING` within 5 minutes; REFUSE AT ONCE; `cp -n` this kit into `<briefs>`, `cmp`. Each step appends `WORKING: Step <n> <what> <clock>` (`date` in that command).
1. **Setup** as `X395K` Step 1 (names x405; subject `OXPd 1.x contracts: HP's SDK 1.9.0 Action and Security service descriptions, 11 files as the jar holds them`; body: WHY's MEASURED lines, Rule 4's reason) **WITHOUT** its `git grep -w FindLink/WaitEnd` line. PRIOR WORK by GET: an open PR on an owned path: STOP; an unlanded branch other than X401's touching `contracts/oxpd1`, `ContractTests.cs` or `SD`: STOP (drafting: 0 of the 9 others). Print which of X399 (PR 277), X403, X404 are on BASE (any: no STOP). Re-print each WHY/Rule citation by `grep -n`. BASE (HEAVY): locked restore, build, `OT` whole, whole solution Total; 0: STOP.
2. **MEASURE (REFUSE class).** `unzip -p '<zip>' OXPdLib/Java/lib/OXPdLib-1.9.0.jar > <lane>/scratch/jar19/OXPdLib-1.9.0.jar`; sha256 as WHY; `unzip -q <jar> 'META-INF/wsdls/*' 'META-INF/MANIFEST.MF' -d <lane>/scratch/jar19/x`. Print the per-folder counts (3,3,3,4,4); for the 11: CR 0 each; manifest digest equal 11 of 11 (planted byte: not equal); after Rule 1, every `schemaLocation`/`location` in them other than `http://localhost/Service` resolves, relative to its file, to a file in `<clone>` (planted missing name fires). Any other number: STOP.
3. **Tests first.** Rules 1-2 only, then `OT` whole: red MUST include C01 (46 vs 35) and C07; every red's message is C01's or `SD:239`'s text (print Failed and `grep -c 'over eleven ports'`); C02 green. Anything else: STOP.
4. **Rules 3-5.** Build `0 Warning(s)`; `OT` and `tests/Datasec.Suite.Adapters.Oxpd1.Agents.Tests` whole Failed 0, Totals = Step 1's. Rule 2's sha256; Rule 5's counts. After Step 5's `git add`: `git diff --cached --numstat -- contracts/oxpd1/hp` = 11 lines, added sum 3311 (MEASURED `wc -l`), deleted 0.
5. **Chain** as `X395K` Step 5 (`git add` the 15 by name); OWNED PATHS; lock files equal BASE; whole solution `failed: 0`, Total = Step 1's; four publishes with `release_guard.py`; `unittest` 162; `repo_rules.py .` = S2's count + `git diff --name-status <BASE> | grep -c '^A'` (11).
6. **CHECKS** as `X395K` Step 6 (plant `OT/EchoTests.cs`: fires; quarantine); `git check-attr text` on 2 new files: `unset`; `words.py` on message and README added lines; non-ASCII ADDED 0; Q2's R5 run.
7. **Commit, push, hosted** as `X395K` Step 7, `--total <BASE's hosted total> --rules <Step 5's count>`. Main moving (X399, X403, X404 may land) is EXPECTED: Q3 (a) wins over `X395K` Step 7's STOP: rebase, Step 1's BASE heavy at the moved main, Steps 4-5 again; `--total` = moved main's hosted total, `--rules` = moved main's RULES count + 11, both from main's ci job logs by GET. Conflict on an owned path: STOP. Red: STOP, never re-run.
8. **CONTEXT:** ~75% `<briefs>/2026-12-09_B2927A_X405_HANDOVER.md`, last line `HANDOVER B2927A-X405: next <step> | done <steps>`.
9. STATUS as `X395K` Step 9 (MEASURE, CENSUS, PRIOR WORK; FOR RECORDS: X404's Q6 and L14's contract read-back cells can now read these files; owed 140 can cite this commit). **LAST LINE:** `READY B2927A-X405: <sha40>` | `STOPPED: NEEDS TUESDAY <q>` | `BLOCKED: <reason>` | the HANDOVER line.

## SECURITY (provenance; into STATUS)
Bytes only from HP's zip by `unzip -p`, pinned by zip and jar sha256 and per-entry manifest digests. Jar signature: as VERDICT-X401 F1 (verifies only with `-purpose codesign`/`any`; timestamp, revocation unchecked): a LIMIT. Nothing reads these files at run time. `security.xsd` declares write-only `clientSecret`: a schema, no value (gitleaks 0).

## READ LIST, HEAVY, HOLDS
At BASE: `<project>/CLAUDE.md`; `CR` whole; `OT/ContractTests.cs` 1-95, 150-210; `SD` 215-290; `OT/TestServiceTests.cs` 25-45; `X395K` Steps 1, 5-7, 9. ONE OXPd slot via `heavy.py`. RECORDED, never a STOP: 247, 204 (as `X395K`). No printer, Azure, deploy or human message; never delete (quarantine); no B-number or seat id in the repo; STATUS via temp file and `os.replace`. **No history.md entry.**

## Questions with defaults
Q1 the `domain_action` dummies (`actiondomaindummy.wsdl`, `actiondomaindummy.xsd`, `ActionDomainDummySoap12Binding.wsdl`; faults' dummies are out either way): (a) not added (convention; B2912's "13 files" counted them); (b) added: 14 files, Rule 2's (b) hash, C01 49, ports 15, README `49 files`/`14 files`/`15 ports`, a `DummyService` stub route. Q2 R5 hash half against the real source: (a) once, `python3 -I build/repo_rules.py <clone> --source-documents <project>/1_Project_Definition/Source_Documents`, read-only; a finding on an owned path: STOP, elsewhere RECORDED; (b) skip, NOT RUN. Q3 main moves: (a) Step 7's words; (b) STOP. Q4 a cell compiling `action.xsd`, `actionagent.xsd`, `security.xsd` in one `XmlSchemaSet`: (a) none (Step 2 checks resolution; read-back cells are X404's and L14's); (b) add `C08` (+1 case, `--total` +1).

## Stamp
- (S1) STAMP: ____
- (S2) BASE (main sha40; hosted Total; rules count): ____
- (S3) PANES AND SLOT: ____
- (S4) Q-ANSWERS: ____
- (S5) MODEL-AND-LEVEL: ____
- (S6) TOOLS-SHA (`<src>` files): ____
- (S7) HARD-STOP (start, push-by, READY-by, stop): ____

READ-WHOLE-BY-TUESDAY: ____
