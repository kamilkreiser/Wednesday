From Tuesday, Datasec / OXPd_2. **STATUS is the channel**; a question is a last line `STOPPED: NEEDS TUESDAY <one question>`. **Seat X401 (kit B2909A, lane L2 of plan read B2908): the 35 OXPd 1.x contract files move from HP's SDK 1.8.4.1 to the same paths of SDK 1.9.0's `OXPdLib-1.9.0.jar` (bytes differ only CR LF -> LF), with a new `inputs.sha256` and three READMEs.** One commit, gate **G1**, level opus. **No code and no test changes. The drafter ran no build: a failure traceable to this kit's wording is a STOP question.**

## WHY (read at main `23369c11` = BASE stand-in; `<zip>` = `/Volumes/DEV-Working/Datasec/WIP/OXpd1.9/hp-ext-XX-oxpd-1.9.0.x07.zip`, READ-ONLY; `AR` = `src/Datasec.Suite.Adapters.Oxpd1/README.md`, `LR` = `src/Datasec.Suite.Lab/Commands/Oxpd1/README.md`, `CR` = `contracts/oxpd1/README.md`, `OT` = `tests/Datasec.Suite.Adapters.Oxpd1.Tests`)
- Who decided (RELAYED): the product owner's tap of 2026-11-25 10:52:14, "a, Target HP's 1.9", detail "H7 asks HP for the 1.9 SDK; design updated once it arrives" (`<project>/1_Project_Definition/CLARIFICATIONS.md` C-85, :1132-1146; owed 140, `<project>/BACKLOG.md:1070`); his board note of 2026-12-09 15:36:51: "Lets focus on 1.8 and 1.9. if you can test yourself, lets do so after the initial 1.9 build". This lane, its size and the README wording are TUESDAY'S design calls (B2908 LANES L2), not his words.
- Today: `CR:8-11` pins `OXPdLib-1.8.4.jar` of SDK 1.8.4.1, jar `f2bb325f...`; `CR:24` `.gitattributes` `* -text` keeps HP's bytes; `AR:216,222,268` and `LR:316,325` say "SDK 1.8.4.1". Landed by PR 37 (d804de5e, 14 files), PR 43 (c5b103ee, +9), PR 63 (e1802e24, +12 = 35).
- **MEASURED by the drafter 15:53** (jar = `<zip>` entry `OXPdLib/Java/lib/OXPdLib-1.9.0.jar`, sha256 `c900d787e534a1f2b2c8ef9620e95d349ba1c768ca9893e1f40e83c4cad02966`; zip sha256 `03a2e39735259a3759cab6b551d6b52f118f8a667148c88395fb1bcd47465b95`): 35 list paths vs BASE blobs: raw sha256 equal **0 of 35**; BASE `tr -d '\r'` then `cmp`: **equal 35 of 35**; `diff | grep -c '^[<>]'` 0 each. BASE files CR LF (27449 CRs = lines; 1442198 -> 1414749 B), 1.9 files 0 CR; the same 7 start with a BOM in both; line counts equal (cited HP line numbers hold). Jar manifest `SHA-256-Digest`: 35 of 35 equal. **Control:** BASE authentication.xsd vs 1.9 scan.xsd, CR-stripped: **7761** (B2908's 7713 = `diff -B`; this number wins); planted extra line: 1.

## RULES (CLOSED; else a STOP question)
1. **Files.** For each path `hp/<p>` of BASE `contracts/oxpd1/inputs.sha256`: `cp <jar19>/<p> <clone>/contracts/oxpd1/hp/<p>`. No file added, none removed: the 1.9-only folders (action, actionagent, security, domain_action 2025_01_29, pushprintcontrol(agent)_dev) and the Test callback pair stay out (Q1, Q2). `contracts/oxpd1/.gitattributes` untouched.
2. **List.** `inputs.sha256` = BASE's 35 paths, same order, each `<sha256 of the new file>  <path>`, LF, final LF, no CR. Its sha256 MUST be `2a4d97ff84bf011a5d8b2a3d6069eb62ae8f287c94b60731859f623e97f81359` (MEASURED; BASE's is `6b6759ef...`); another: STOP.
3. **`CR:8-11`** (the bullet from `- **Where they come from:**` to `imports resolve.`) becomes exactly:
```
- **Where they come from:** the entries `META-INF/wsdls/<folder>/<file>` of `OXPdLib-1.9.0.jar` in HP's SDK 1.9.0
  package (the services used are unchanged from 1.8.4.1 apart from line endings), the jar whose SHA-256 is
  `c900d787e534a1f2b2c8ef9620e95d349ba1c768ca9893e1f40e83c4cad02966`; each file's SHA-256 is its entry's digest in the
  jar's manifest. The files of the 1.8.4.1 package (jar SHA-256
  `f2bb325f801cc2d6ef8e253abda54280129f5c9090bcc6342eb2a63109c3d341`) end their lines in CR LF and these in LF; with
  every CR removed the 35 pairs are byte-equal. The folder names under `hp/` are the jar's, so the files' relative
  imports resolve.
```
4. **`AR`**: `:216` (the whole line `  UNMEASURED. These calls are built from HP's SDK 1.8.4.1 descriptions.`, once) `HP's SDK 1.8.4.1 descriptions.` -> `HP's SDK 1.9.0 descriptions (the services used are unchanged from 1.8.4.1 apart from line endings).`; `:222` and `:268` `SDK 1.8.4.1` -> `SDK 1.9.0`. **`LR`**: `:316` `HP's SDK 1.8.4.1 descriptions committed under` -> `HP's SDK 1.9.0 descriptions (the services used are unchanged from 1.8.4.1 apart from line endings) committed under`; `:325` `SDK 1.8.4.1` -> `SDK 1.9.0`. No re-wrap (both files already exceed 190 columns).
5. **Counts after** (`/usr/bin/grep -o -c`): `SDK 1\.8\.4\.1` = 0 in `CR`, `AR`, `LR` (BASE 1, 3, 2; control `OXPd` BASE 10, 47, 37); `apart from line endings` = 1 in each; `1\.8\.4\.1` = 2, 1, 1. **CLARIFICATIONS.md, BACKLOG.md, 02/03: NOTHING** (records seat R443 owns them).

## CENSUS (by program at BASE: `git grep` of `contracts/oxpd1`, `"oxpd1", "hp"`, `Repo.Contracts`, `inputs.sha256`, `1\.8\.4`, `OXPdLib-1\.8`, the 35 old hash prefixes; `.gitattributes`; `ci.yml`)
- CHANGED: `CR`, `AR`, `LR`, the list. KEEP: `OT/ContractTests.cs:17,43` (hash from the list), `:66` (35), C02 `:75-88`.
- UNAFFECTED, XML parsed (XML 1.0 sec. 2.11 reads CR LF as LF): `OT/ContractTests.cs:150-162`, `CaStoreTests.cs:38`, `EndUserSessionTests.cs:57`, `RecordFieldTests.cs:99`, `ScanTests.cs:150,160,168`, `TopLevelButtonTests.cs:39`, `StubDevice.cs:225` (11 ports), `:250`, `:267`; Agents tests `Accessories/AccessoriesCallbackTests.cs:416-429`, `AuthenticationAgentTests.cs:587-604`; `tests/Datasec.Suite.Server.Tests/SignInFakes.cs:300` (not owned). Text: `OT/EchoTests.cs:17` `Contains` of one one-line attribute.
- Names only: src doc comments, Agents READMEs, root `README.md:58`; `build/` "oxpd1" = edition; `ci.yml:85,87,118,120` publish, no step reads contracts; no csproj includes them (`CR:25`).
- Old hash prefixes outside the folder 0 (control inside 35). `contracts/oxpd1/.gitattributes` `* -text`, no root file. `repo_rules.py`: R5 list oxpd2 only, hash half needs a supplied-source folder (absent in lane and CI); new hashes vs the 334 `.wsdl`/`.xsd` in `<project>/1_Project_Definition/Source_Documents`: 0 equal (other files not hashed: Q3); R7: 0 NUL. Rules +0, tests +0.
- NOT OWNED: `src/Datasec.Suite.Server/README.md:232` cites HP's 1.8.4.1 documentation XML (another file; true as written): FOR RECORDS.
- **CRLF dependence: none found**; the list's hash is the one instrument that sees line ends.

## PLACES
**BASE** = S2's main. `<project>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2`; `<lane>` = `<project>/.tools/b2909a-x401`; `<clone>` = `<lane>/clone`; `<jar19>` = `<lane>/scratch/jar19/x/META-INF/wsdls`; `<src>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s487/d2830/kit-tools-a` (READ-ONLY; copy `clone.py`, `heavy.py`, `hosted3.py`, `words.py`); `<briefs>` = `<project>/1_Project_Definition/Briefs`; `X395K` = `<briefs>/2026-12-09_B2887A_SEAT-X395_oxpd2-phone-entry-link-v2.md`. Branch `b2909a/x401-oxpd1-repin-1-9`, push only it. Launch name `Datasec/OXPd2-X401`. Never `cd`.
**OWNED PATHS** (`<lane>/gate/owned_x401.txt`): `git diff --name-status --no-renames <BASE>` = exactly 39 `M`: the 35 `contracts/oxpd1/hp/**` list paths, `contracts/oxpd1/inputs.sha256`, `CR`, `AR`, `LR`. **Any other path (any test file, `.gitattributes`, `src/Datasec.Suite.Server/**`, `src/Datasec.Suite.Panel/**`, `contracts/oxpd2/**`): STOP.** Disjoint by program (drafter, planted control fired): X398, X399, X400, R443, X402.

## REFUSE AT ONCE (Step 0, before `<lane>` exists)
A Stamp slot unfilled or the last line not DONE; a `<src>` sha256 not S6's; `<lane>` exists; `matching-refs/heads/b2909a` by GET not 0 (control `heads/b2836`: 4 at drafting); `<project>/.tools/dotnet/dotnet --version` not 10.0.404; a pane S3 does not allow; an `x401` name in `<briefs>` (STATUS and kit copy aside); `<zip>` sha256 not `03a2e397...5b95` (above).

## THE WORK
0. FIRST line of `<briefs>/2026-12-09_B2909A_X401_STATUS.md`: `PROGRESS B2909A-X401: PENDING` within 5 minutes; REFUSE AT ONCE; `cp -n` this kit into `<briefs>`, `cmp`. Each step appends `WORKING: Step <n> <what> <clock>` (`date` in that command).
1. **Setup** as `X395K` Step 1 (names x401; subject `OXPd 1.x contracts: HP's SDK 1.9.0 service descriptions, the same 35 files with LF line ends`; body: the MEASURED line). PRIOR WORK by GET: an open PR on an owned path: STOP; branches touching `contracts/oxpd1` are landed or STOP, recorded by name and head. Re-print each WHY citation by `grep -n`. BASE (HEAVY): locked restore, build, `OT` and the Agents tests whole, then whole solution Total; 0: STOP.
2. **MEASURE (REFUSE AT ONCE class).** `unzip -p '<zip>' OXPdLib/Java/lib/OXPdLib-1.9.0.jar > <lane>/scratch/jar19/OXPdLib-1.9.0.jar`; sha256 as WHY; `unzip -q <jar> 'META-INF/wsdls/*' -d <lane>/scratch/jar19/x`. For each list path: raw sha256 equal count (0), `git -C <clone> show <BASE>:contracts/oxpd1/<path> | tr -d '\r' | cmp -s - <jar19>/<p>` equal count (35); control as WHY (7761) and a planted extra line (1). Any other number: STOP.
3. **Tests first.** Rule 1 only, then `OT` whole: red = exactly `ContractTests.C01` and `ContractTests.C02` (stale list); print each. Any other red, or either green: STOP.
4. **Rules 2-5.** `shasum -a 256 contracts/oxpd1/inputs.sha256` as Rule 2; Rule 5 counts. Build `0 Warning(s)`; `OT` and `tests/Datasec.Suite.Adapters.Oxpd1.Agents.Tests` whole Failed 0, Totals = Step 1's. Second instrument (after Step 5's `git add`): `git diff --cached --ignore-cr-at-eol --numstat -- contracts/oxpd1/hp` prints nothing, while plain `--numstat` sums 27449 / 27449 over 35 files (MEASURED on a scratch copy; a planted word gave 6 / 6).
5. **Chain** as `X395K` Step 5 (`git add` the 39 by name); OWNED PATHS; lock files equal BASE; whole solution `failed: 0`, Total = Step 1's; the four publishes with `release_guard.py`; `unittest` 162; `repo_rules.py .` = S2's count + 0.
6. **CHECKS** as `X395K` Step 6 (plant `OT/ContractTests.cs`: fires; quarantine); `words.py` on the message and the README added lines only; non-ASCII ADDED outside `contracts/oxpd1/hp` 0 (the 35 new files hold 220 non-ASCII bytes in 15 files, HP's own, as BASE); Q3's R5 run.
7. **Commit, push, hosted** as `X395K` Step 7, with `--total <S2's total + 0> --rules <Step 5's count>`. Main moved: S4 answers. Red: STOP, never re-run.
8. **CONTEXT:** ~75% `<briefs>/2026-12-09_B2909A_X401_HANDOVER.md`, last line `HANDOVER B2909A-X401: next <step> | done <steps>`.
9. STATUS as `X395K` Step 9 (MEASURE, CENSUS, PRIOR WORK, FOR RECORDS: owed 140 can cite this commit; `src/Datasec.Suite.Server/README.md:232`; C-192's OXPdLib check was 1.8.4, the 1.9 library untried). **LAST LINE:** `READY B2909A-X401: <sha40>` | `STOPPED: NEEDS TUESDAY <q>` | `BLOCKED: <reason>` | the HANDOVER line.

## SECURITY (provenance; into STATUS)
Bytes come only from HP's zip by `unzip -p`, pinned by zip and jar sha256 and by the jar manifest's per-entry digests (35 of 35). The manifest's signature and signer chain are NOT checked (as PR 63's reader noted for 1.8.4.1): a LIMIT. No code path changes; the library reads none of these files at run time.

## READ LIST, HEAVY, HOLDS
At BASE: `<project>/CLAUDE.md`; `CR` whole; `OT/ContractTests.cs` 1-70; `AR` 210-225, 265-270; `LR` 310-330; `X395K` Steps 1, 5-7, 9. ONE OXPd slot via `heavy.py`. RECORDED, never a STOP: 247, 204 (as `X395K`); a hosted red is a STOP. No printer, Azure, deploy or human message; never delete (quarantine); no B-number or seat id in the repo; STATUS via temp file and `os.replace`. **No history.md entry.**

## Questions with defaults
Q1 the Test callback pair (`TestCallbackSoap12Binding.wsdl`, `testCallback.wsdl`, present in the 1.9 jar): (a) not added, `CR:18-19` stands; (b) add. Q2 the 1.9-only folders: (a) not added (no Action or Security client); (b) add. Q3 R5 hash half against the real supplied source: (a) once, `python3 -I build/repo_rules.py <clone> --source-documents <project>/1_Project_Definition/Source_Documents`, read-only; a finding on an owned path: STOP; (b) skip, recorded NOT RUN. Q4 main moves (X398 or X399 lands; disjoint): (a) rebase, Steps 4-5 again, hosted with the moved main's numbers; (b) STOP.

## Stamp
- (S1) STAMP: ____
- (S2) BASE (main sha40; hosted Total; rules count): ____
- (S3) PANES AND SLOT: ____
- (S4) Q-ANSWERS: ____
- (S5) MODEL-AND-LEVEL: ____
- (S6) TOOLS-SHA (`<src>` files): ____
- (S7) HARD-STOP (start, push-by, READY-by, stop): ____

READ-WHOLE-BY-TUESDAY: ____
