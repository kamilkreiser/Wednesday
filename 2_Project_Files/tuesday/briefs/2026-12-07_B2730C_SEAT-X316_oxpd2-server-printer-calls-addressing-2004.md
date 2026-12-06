From Tuesday (Datasec coordinator seat), Datasec / OXPd_2. **Your STATUS file is the channel and the wrap** (no mail). A question is a last line `STOPPED: NEEDS TUESDAY <one question>`. **This is seat X316 (commission B2730, kit B2730C).** The server makes two kinds of SOAP call to a printer from the panel: the sign-out (`EndUserSession`) and the scan start (three calls). Both build their client options without naming a WS-Addressing version, so both send the library's default, 2005/08. The M577 answered one device information read in 2005/08 with an empty HTTP 400 and in 2004/08 with 200. **You make both callers name 2004/08**, with one cell per caller that reads the request as the device received it, and correct the comments that call this unmeasured. One commit: SEVEN landed files modified, none added. All edits are FROZEN by the drafter (`texts_x316.py`, 16 edits; the drafter did not compile them). Every file, folder and branch of yours carries `X316`, `x316` or `b2730c-x316`; any other `.tools/b*` folder, branch, STATUS or `owner.txt` is NOT yours: never write it, never break its lock. **No history.md entry, even at wrap: STATUS only.**

**Never write, in STATUS or anywhere, that the sign-out or the scan failed on the M577, or that they will work after this change.** Neither call has been measured on it in either version.

**Seats share ONE inbox and ONE process table.** Beside you may run X309 (the how-to-sign-in page), X313 (the "sign in again" page), a records seat (`Datasec/OXPd2-R*`), a gate and any pane Stamp S3 names; none is yours and none shares a file with you (THE PARTITION). You work in YOUR clone only. **You never start azbridge, never touch the M577 or its address, never run `az`, never open a browser; nothing deploys, prints or sends mail: every cell runs against the landed fakes on 127.0.0.1.** No Jira call. No records file.

Marks: **MEASURED** = printed by the drafter (sidecar `.measured`); **DERIVED** = reading or arithmetic; **RELAYED** = read in another record; **UNMEASURED**; **PREDICTED** = expected, never run; **NEVER RUN** = a STOP-severity check nobody ran on a real output (a failure traced to this kit's wording is `STOPPED: NEEDS TUESDAY`, never yours to amend).

Drafted 2026-12-07 by a read-only drafter (Opus) for Tuesday s461. Scratch `<d>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s461/d2730c`. **The drafter RAN:** `gh api -X GET` (main, check-runs, pulls, refs, X309's compare, main's push run logs, two tarballs into `<d>`); a census program over `src`; `texts_x316.py` `proto`, `apply` and its refusal; `mutants_c3.py` `--list`, `apply` and `undo` of both rows, `checks_x316.py`, `mainmoved_x316.py`, `words.py` and `gitleaks dir`, all on a scratch copy. **NOT run:** a clone, build, compile, test, lock, commit, push, device, tenant or Azure call.

**BASE is main `bd6f12b11dd48bdddd2b59d11a81a59bdc4c552e`** (MEASURED by GET; open pull requests 0; seven check-runs success), or the later `main` Stamp S2 names. You cut ONE branch `b2730c/x316-printer-calls-addressing` from BASE, add ONE commit and push only that branch. Tuesday opens and lands the pull request (`<project>/CLAUDE.md:82`: "Tuesday lands a pull request by SQUASH, pinned to the reviewed head").

Project root `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2` (`<project>`); `<project>/2_Project_Files` (`<repo>`) is READ ONLY. Lane folder `<lane>` = `<project>/.tools/b2730c-x316`; `<clone>` = `<lane>/clone`. Tools `<src>` = `<d>/seat-tools` (READ and COPY only). `SV` = `src/Datasec.Suite.Server`, `AD` = `src/Datasec.Suite.Adapters.Oxpd1`, `ST` = `tests/Datasec.Suite.Server.Tests`, `<briefs>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs`. **You never type `cd`; every path is ABSOLUTE and single-quoted;** `heavy.py`'s 4th argument is always `'<clone>'`. Port block: none.

model: **claude-opus-5-5** (`models_latest.json` line 17; `<project>/CLAUDE.md:7` "every agent on this project runs on the newest Opus"; routing row C2). Gate: **ONE G1. NO GO 0 of 2 on this lane's class: round 1 of 2.**

## THE AUTHORITY AND THE EVIDENCE
- **Who decided:** this lane, its design and every Question's default are Tuesday's. No word of the product owner's is claimed for them.
- **Measured on the M577** (firmware `2510156_069175`; RELAYED from the STATUS files named): `GetManufacturerInfo` in 2005/08: HTTP 400, empty; in 2004/08: 200 (`2026-11-24_B2044_STATUS.md:103-105`). In 2004/08 other calls of the same two services answered 200: `RegisterTopLevelButton` of the UIConfiguration service, which also holds `EndUserSession` (`2026-12-03_B2547C_X228_STATUS.md:73`), and `GetBasicOptionsProfile` and `GetFileOptionsProfile` of the Scan service, which also holds the scan start (`2026-12-05_B2652A_X277_STATUS.md:122`).
- **Printers other than the M577, by HP's own texts** (the project's library, SDK 1.8.4): `SoapProxy.cs:265-269`, the base class of HP's UIConfiguration and Scan clients: 'OXPd services require the "submitted" WS-Addressing from 2004; they don't use WS-Addressing "Final" from 2005', then `MessageVersion.Soap12WSAddressingAugust2004`. `oxpd-authorization-service-specification.md:82`: "Calls to the service must be made using SOAP1.2 and the August 2004 WS-Addressing model". Against it: HP's service description files use the 2005/08 namespace, and one sample FAULT in `oxpd-security-model-overview.md:135` is in 2005/08. No other printer was measured.

## EVERY PLACE IN `src` THAT BUILDS `Oxpd1ClientOptions` (MEASURED: 525 C# files, 7 places, control 3 of 3)
| Place | Names a version today | This lane |
|---|---|---|
| `SV/Panel/PanelSessionEnder.cs:55` (sign-out, one call) | no: 2005/08 | **names 2004/08** |
| `SV/Panel/Oxpd1PanelScanStarter.cs:44` (scan start, three calls over one client) | no: 2005/08 | **names 2004/08** |
| `SV/Oxpd1/Oxpd1OnboardAgentVerb.cs:275` (the operator's command) | yes: `--addressing 2004` or `2005` is required | unchanged |
| `src/Datasec.Suite.Lab/Commands/Oxpd1/Oxpd1Command.cs:360`, `:885`, `:1418` and `Oxpd1EchoVerb.cs:312` (the lab tool, not the server) | yes: its `--addressing` option, default 2005 | unchanged |

The server's print goes over IPP, which has no WS-Addressing.

## THE DECISIONS (Tuesday's; frozen in `texts_x316.py`; read them whole as `x316_texts.diff`)
- **D1:** each of the two callers adds `Addressing = Oxpd1Addressing.Version200408` to its options. No new setting; the device table is unchanged.
- **D2: no second try in the other version.** Each call is sent once, as today: an empty 400 does not prove that a device did nothing, and a repeated start could scan twice.
- **D3:** the library's default stays 2005/08 (landed cells pin it, and the lab tool's default is its own).
- **D4:** the summaries of the two callers, `Oxpd1ClientOptions.Addressing` and `Oxpd1Soap`, and three places of the adapter README, say what was measured and who names which version. One of them corrects a false line ("Nothing in the repository calls it yet: the host's sign-out does not").
- **NOT built (each a STOP, not a widening):** a per-device value; a change of the library's default; a retry; a change of `SV/README.md` (X309 changes that file).

## THE FILES (MEASURED; AFTER = the output of `texts_x316.py proto`)
| Path | BASE sha256 | AFTER sha256 | Lines |
|---|---|---|---|
| `SV/Panel/PanelSessionEnder.cs` | `511e5fc4f658657b690ee0d60d1b842d8dfff5b5078ffdafe19bbba492471e1a` | `c933ea583b427d7479acfd597940079094e1ee86cb3834bbc006c8d734e122b2` | 67 -> 68 |
| `SV/Panel/Oxpd1PanelScanStarter.cs` | `9ce4002356ab2f4f39d35c2eb73e294461839e4fcb225ba5d25e16ec796f42f7` | `5e65f6da5b609047280ed9abde1995bbce72f45c682092f31db2c1acd7371408` | 90 -> 91 |
| `AD/Oxpd1ClientOptions.cs` | `3f10e5d76f444583e0ac8e7d1b8eee819017e71fdf2ab40081fac9495a79ecac` | `212c52a30d4bb3ad1b8626f0e21b944089ec4ae98ff0caf38ff1441dc2644e7f` | 150 -> 152 |
| `AD/Oxpd1Soap.cs` | `038139a65e52d6e798941bf8cc5e3af1afca3d1c88d13c45fddfbd234e5fd58c` | `520b66c15329853e3c7fb5b2935c4feaf74ba2081afd597ea1693ae05fe2dd8b` | 460 -> 460 |
| `AD/README.md` | `5be00546b2da2b8b8d7186396c092381eba8edff75766cb0c02bf1a456b9d45d` | `a86b3c970662451fc2cebcf3d818e26cec33647be3df803d8f5b36cad0e0d84d` | 280 -> 282 |
| `ST/PanelSignOutDeviceTests.cs` | `16256fb91d68012f3f8aad48402b59cdb89fff67dcaf783970b27a3f83b25c7f` | `ad39d04cacd61763765a83978c86e66a51417cd94e2257caefe7657e47c589a5` | 490 -> 533 |
| `ST/PanelScanStartDeviceTests.cs` | `26af2bbbd4ecb48e9f99e61e43a1ffe3fc5ffd52bad1f9778c8a86e666bc5e75` | `0f07d2e30edf11d1484169df89313163e7d478e9414554c4c30298db47638668` | 412 -> 433 |

A BASE hash that differs at your BASE is `STOPPED: NEEDS TUESDAY base moved under <path>`. An AFTER hash that differs after `apply` is a STOP.
**THE OWNED PATHS, as a property:** `git diff --name-status --no-renames <BASE>` lists exactly these seven paths, each `M`. Any other path or any `A`, `D` or `R` row breaks it; any other shape: prove it meets the property or STOP. **STOP list (at least these):** every other file of `src`; every other test file; any csproj, lock file, slnx, props, `build/**`, `.github/**`, `deploy/**`, `packaging/**`, `contracts/**`.

## THE CELLS (frozen in `texts_x316.py`, group `cells`; labels N30 and N31 are free, MEASURED)
| Cell | The product path it goes through | Property |
|---|---|---|
| N30 (`PanelSignOutDeviceTests`) | the panel's sign-out POST, through the host's own ender | ONE request reached the device; every element inside its SOAP header is in `http://schemas.xmlsoap.org/ws/2004/08/addressing`, the reply address is that namespace's `/role/anonymous` |
| N31 (`PanelScanStartDeviceTests`) | the starter the host binds (`Oxpd1PanelScanStarter`) | the three requests arrived once each, in order, each with the same header text |

The text is read from the body the fake device received and compared with a text written out in the test (`SentAddressing.August2004`), never with the library's constants. **2 more test cases.**
**Landed tests that pin the old version or the options' shape (census over `tests`, MEASURED); none changes, all must stay green:** `AddressingTests` A01 and A02 (the writer and the options default to 2005/08), `ContractTests` C07 (the default writer's namespace is the bindings') and C06 (the options' ports), `ClientTests` K01 (the default client's seven reads arrive in it), `EndUserSessionTests` ZS04 and `TestServiceTests` T03 (the stub reads the action in it), `ScanTests` S01 and `EchoTests` A01 and A03 (they ask for a version by name), Lab `Oxpd1ReadTests` R08 (the lab's default is 2005), `Oxpd1OnboardAgentVerbTests` OV01 (the command hands 2004 on). No landed server cell reads the version of a panel call. `AgentRig.cs:136` is the other direction (the printer calling us).

## THE MUTANTS (rows FROZEN whole in `<src>/mutants_x316.json`; never write or edit a row)
MEASURED: `LIST: 2 mutants, 1 suites, 14 cells`; both applied and undone equal on a scratch copy. A row MATCHES when its expected cell is red and no red lies outside the suite's cells. Each NEW is BASE's own text, so it compiled at Step 1.
| Row | The edit | Red (PREDICTED) |
|---|---|---|
| `mSignOut2005` | the ender names no version, as on BASE | N30, not N31 |
| `mScan2005` | the starter names no version, as on BASE | N31, not N30 |

A row that does not compile, a DIFFER, or the other caller's cell red is `STOPPED: NEEDS TUESDAY <name> <its MUTANT line>`; never re-run a row on your own.

## THE REQUIRED SECTION
- **R1:** no added code line of `src` reads the request or calls a log; **R2:** 0 added lines of `src/**/*.cs` start `public` or `protected` (`checks_x316.py` (4)).
- **R3 (red first):** N30 and N31 are red on BASE's product files and are the ONLY reds there (Step 3).
- **R4:** every landed cell of the solution stays green.

**OUTSIDE THE FRAME (name each in STATUS; no cell):** (i) how the M577, or any printer, answers `EndUserSession` and the three scan calls in 2004/08; (ii) a printer that takes only 2005/08: none is known, and for it these calls would change from accepted to refused; (iii) the operator's command with `--addressing 2005`; (iv) a future caller that names no version still gets 2005/08; (v) whether the printer takes the guest user for the sign-out, and whether it sends the UI context line at all.

## THE CONTROLS
- **Compile:** a compile or analyzer error in a FROZEN text is `STOPPED: NEEDS TUESDAY <the compiler's line>`, never your fix.
- **Selectors: NONE.** Print every run's `Total:` and `Failed:` lines; a total of 0, or none, is a STOP.
- **Reds of other cells, by signature, RECORDED in a LOCAL whole run, never a STOP:** **(247)** a `Datasec.Suite.Server.Tests` cell ending at its 120 s bound with a CELL-WATCH `step start` line; **(204)** a red ALONE of `ContextTests.N08`, `ContextTests.N14`, `ScanTests.S08`, `ScanTests.S11`, `WriteTests.W05` (`Datasec.Suite.Adapters.Oxpd1.Tests`) or the Lab cell `Oxpd1WriteTests.V04`, with `Assert.Single() Failure: The collection was empty` or a `TimedOut`/`Answered` mismatch; and the Lab-under-load, W11 and keychain classes of kit B2686A line 130 (R3 of the read list). **EVERY red of `PanelSignOutDeviceTests`, `PanelScanStartDeviceTests` or `AddressingTests` outside Step 3 and the mutant runs is a STOP, and EVERY red of the hosted run.**

## THE TOOLS (`<src>`; sha256 MEASURED; a difference is a STOP)
```
60b7208298873b58ae19f7752da223e46b7d71c5dcb2a607ba0bb7ec1d4c4d03  checks_x316.py
6dc8394528ea9f94f14a3fe15e738f7ae3e7c6d46b196d07b902750a3b688f62  clone.py
d231b8a3aeaf67452093e76a31ac59ae26cc0f9be4f7d3c71c430564effb545d  commit-message-x316.txt
df9add82469efad09634dafcb6ae4c57f72999e909fce03799d3c2b121249c28  heavy.py
969fe376db2f8823f29610e3989e5b341fd0bae7df91209d203281f4acae44ce  hosted3.py
ffd0eb1812eb8ee2058320ded43aac0026a42cac032ac19bf03520cbcd15de16  mainmoved_x316.py
08e43be70cb1e3e83c400c181500df3e44407759872ed6009d4236b8f6f4ec27  mutants_c3.py
136b2a125ea919b16db65156ac380427558e9b09805682d2f0b8436e7c417125  mutants_x316.json
ee3228031095bfdf0a4cc3db69df5ed8a15e00bf647538dadfc78e9318ba1278  run_step.py
7739c6ac0a06684f39cbbf5be84e3c54ce70cf42be19dd7904118d5c50694687  texts_x316.py
6f932dc5fd9d0f7bb92173f592142e575c196f0a42fe646f7786e1798417cdeb  words.py
048f6b62bad9b09a37c422548b969c830e08ad8ac96245cf7573f68a3c9d8b48  x316_texts.diff
```
`checks_x316.py` ran on the drafter's scratch copy: `CHECKS: 9 of 9 PASS, 14 of 14 controls fired`; with a public line planted in `ServerHost.cs`, checks (1), (3) and (4) FAIL (MEASURED). On YOUR tree it is NEVER RUN. `clone.py`, `heavy.py`, `hosted3.py` and the `run` verb of `mutants_c3.py` are byte copies of X313's tools and were not run by the drafter.

## THE READ LIST (bytes MEASURED)
| # | What | Bytes |
|---|---|---|
| R1 | this kit, whole | about 31 KB |
| R2 | `<project>/CLAUDE.md`, whole | 12166 |
| R3 | `<briefs>/2026-11-29_B2259_SEAT-X125_oxpd2-n1-signin-route.md` 244-246 (HEAVY); `<briefs>/2026-12-06_B2686A_SEAT-X291_oxpd2-up-pick-and-release-host.md` 130 and 211; `<briefs>/2026-12-06_B2695A_SEAT-X296_oxpd2-up-pick-and-release-host-resume.md` 91 (the chain's command forms) | 7363 |
| R4 | `<src>`: `texts_x316.py` 1-9, `mutants_c3.py` 1-36, `checks_x316.py` 1-9, `mainmoved_x316.py` 1-8, `mutants_x316.json` whole | 6080 |
| R5 | `<src>/x316_texts.diff`, whole (the whole change) | 16069 |
| R6 | `<clone>` at BASE: the two callers whole; `AD/Oxpd1ClientOptions.cs` 104-150 | 9431 |
| R7 | `<clone>` at BASE: `ST/PanelSignOutDeviceTests.cs` 19-83, 276-426; `ST/PanelScanStartDeviceTests.cs` 16-78, 255-360 | 21575 |

**R2 to R7: 72684 B; with this kit about 104 KB.** Logs by `grep` and `tail` only. NOT on your list: any other kit or STATUS; `Source_Documents/`.

## REFUSE AT ONCE (Step 0, BEFORE `<lane>` is created; last line `STOPPED: NEEDS TUESDAY <which>`)
- A stamp slot is unfilled: `/usr/bin/grep -c -E '_''_''_''_'` over your Step-0 copy prints anything but 0 (a correctly stamped copy prints 0 and passes); or its last line does not start `READ-WHOLE-BY-TUESDAY: DONE`.
- S7 is not the sha256 of `<src>/heavy.py`, or any file of THE TOOLS differs.
- The pane census (`tmux list-panes -a -F '#{pane_id} #{@cockpit_name}'`, names never titles) shows a pane whose name holds `OXPd2` that is neither yours nor allowed by S3, or more than ONE `Datasec/OXPd2-X316`. Control: it lists yours once.
- `gh api -X GET repos/datasecau/OXPd_2/git/matching-refs/heads/b2730c --jq length` is not `0` (control: the same over `heads/b27` is not `0`).
- `<lane>` exists and no HANDOVER file of yours names it.
- `gh` (under `GH_CONFIG_DIR='<project>/4_Credentials/.gh-config'`) is not logged in, or the repository's `.private` or `.permissions.push` is not `true`; `<project>/.tools/dotnet/dotnet --version` is not `10.0.404`; `gitleaks version` is not `8.30.1`; `core.sshCommand`, `user.name` or `user.email` is missing in `<repo>`; less than 25 GiB free; `<project>/.tools/heavy-slots` holds anything but `2` and a line feed.
- **Load, a held slot or a moved `main` is NOT a refuse.**

## THE WORK
0. **Step 0.** FIRST line of `<project>/1_Project_Definition/Briefs/2026-12-07_B2730C_X316_STATUS.md` is `PROGRESS B2730C-X316: PENDING`, within 5 minutes. Then REFUSE AT ONCE. Copy this kit into `Briefs/` as `2026-12-07_B2730C_X316_oxpd2-server-printer-calls-addressing-2004.md` (`cp -n`, `cmp`, sha256). Print `date`, `LC_ALL=C uptime`, `df -g`. STATUS is built whole by a helper of yours (`<lane>/scratch/status_x316.py`, once `<lane>` exists), encoded, written to a temp file beside the target, then `os.replace`d; its LAST line after each step is a `WORKING:` line with the clock printed by `date` in the same command and the statusline's context figure.
1. **Setup.** Make `<lane>/{logs,scratch,_quarantine/locks,dotnet-home}`; `cp -Rc '<src>' '<lane>/gate'`; THE TOOLS' sha256 (12 of 12); `words.py --control`; `python3 -I '<lane>/gate/clone.py' '<clone>' seat`; `git -C '<clone>' switch -c b2730c/x316-printer-calls-addressing <S2>`; `rev-parse HEAD` = S2; `status --porcelain` 0 lines; the seven BASE hashes (7 of 7). **PRIOR WORK, each with its control:** (a) the `b2730c` refs of REFUSE; (b) `git -C '<clone>' --no-optional-locks grep -c -F 'Version200408' HEAD -- src/Datasec.Suite.Server/Panel` prints nothing, rc 1 (control: the same over `src/Datasec.Suite.Server/Oxpd1` prints a row); (c) `Briefs/` held no `x316` or `b2730c` name before your STATUS. If (b) finds the work done: `STOPPED: NEEDS TUESDAY already on main: <what>`. **BASE's local runs (HEAVY):** the locked restore, the build (`0 Warning(s)`, `0 Error(s)`), the Server.Tests executable whole; record its `Total:`. Write `<lane>/scratch/predictions.txt` before any change.
2. **Read** R5 to R7. A source that differs from this kit is `STOPPED: NEEDS TUESDAY source differs: <what>`.
3. **THE CELLS ON BASE'S PRODUCT, RED.** `python3 -I -B '<lane>/gate/texts_x316.py' apply '<clone>' cells`, last line `GROUP cells: 7 edits in 2 files, 0 new files`; the two AFTER hashes; `git -C '<clone>' diff --quiet -- src` rc 0; build Server.Tests; run its executable: BASE's total + 2, `Failed: 2`, and the two are N30 and N31 (PREDICTED). Copy each failing assertion into STATUS: its actual text must show `www.w3.org/2005/08` (xUnit may cut a long text), not a time-out or an exception. Any other red, or a green N30 or N31, is a STOP.
4. **THE PRODUCT, GREEN.** The same program with `product`, last line `GROUP product: 9 edits in 5 files, 0 new files`; the seven AFTER hashes (7 of 7). A second `product` run refuses with rc 1 at `EDIT P01` (`OLD-count 0`) and writes nothing. Then (HEAVY) the solution build; the Server.Tests executable `'<clone>/ST/bin/Release/net10.0/Datasec.Suite.Server.Tests' -noColor` (`TIMEOUT=1200`), BASE's total + 2, `Failed: 0`.
5. **THE MUTANTS:** `mkdir '<lane>/keep'`; ONE background call `python3 -I '<lane>/gate/mutants_c3.py' '<lane>/gate/mutants_x316.json' '<clone>' '<lane>/keep' run '<lane>' 'B2730C seat X316'`, last line `MUTANTS: 2 of 2 MATCH, 2 of 2 undone equal` (PREDICTED). Copy both `MUTANT` lines into STATUS, each with its cell's failing assertion from `<lane>/logs/mt-<name>.log`. Then the seven AFTER hashes again.
6. **THE CHAIN** (R3's command forms, with your lane, label and owner word): `git add` of exactly the seven paths by name; the locked restore (`CI=true`, `--locked-mode`, `-p:NuGetAudit=false`), every lock file equal to its blob at BASE; the build; the whole solution `dotnet test -c Release --no-build` (`TIMEOUT=1800`, one background call, `{ date; LC_ALL=C uptime; }` into `<lane>/logs/s6-solution.load`), `failed: 0`; the four `dotnet publish` lines of `ci.yml` into `<lane>/out/<leg>` and `release_guard.py` on each as `ci.yml` calls it (PREDICTED 48, 46 oxpd1, 49, 47 oxpd1 files); `unittest discover -s build/tests` (`Ran 162 tests`, `OK`); `repo_rules.py .` WITHOUT `--source-documents`, after `test ! -e '<lane>/1_Project_Definition'` (PREDICTED BASE's count: no file is added).
7. **CHECKS** (after the chain ends): `python3 -I '<lane>/gate/checks_x316.py' '<lane>' '<lane>/gate/commit-message-x316.txt' <BASE sha40>`, last line `CHECKS: 9 of 9 PASS, 14 of 14 controls fired`; `gitleaks git --staged '<clone>'` (`no leaks found`; control: `gitleaks dir` over `<lane>/scratch/leakctl_x316` with one planted synthetic `ghp_` token finds 1, then MOVE the folder to `<lane>/_quarantine/`); `words.py` over your added lines and the message (`WORDS: clean (2 files)`); `CodeQL local: NOT RUN (the proof is the pull request's check)`.
8. **Commit, MAIN MOVED, push, the hosted run.** ONE commit, `git -C '<clone>' commit -F '<lane>/gate/commit-message-x316.txt'` (frozen). **The repo's configured identity only: never `git -c user.name/user.email`, never `GIT_AUTHOR_*` / `GIT_COMMITTER_*`;** print `git log --format='%h %ae | %ce' -1` and compare both addresses with the clone's `user.email` in-process.
   **MAIN MOVED:** `git -C '<clone>' fetch origin main`. If it is BASE, go on. Else `python3 -I '<lane>/gate/mainmoved_x316.py' '<clone>' <BASE> origin/main`: **rc 0 (hits 0, two members of `PanelRoutes.cs` equal, the controls FIRED) allows a rebase without a STOP** (expected: the landings of X309 and X313; name each pull request); **any hit or a changed member is `STOPPED: NEEDS TUESDAY main moved under <path or member>`.** `git rebase origin/main`; ANY conflict is `rebase --abort` and `STOPPED: NEEDS TUESDAY rebase conflict: <paths>`. After it, with the new main as BASE: the identity print, `checks_x316.py`, the locked restore, the build, the Server.Tests executable, the whole solution, `unittest`, `repo_rules.py`; no mutant and no publish re-run.
   **Push by sha:** `merge-base --is-ancestor origin/main HEAD` rc 0; `git -C '<clone>' push origin <sha40>:refs/heads/b2730c/x316-printer-calls-addressing` (no force; `${H}` with braces in zsh); `compare` GET `main...<sha40>`: `ahead_by` 1, `behind_by` 0. `python3 -I '<lane>/gate/hosted3.py' <sha40> '<lane>/logs/hosted' --wait --total 5313 --rules 1135 --skipped-linux 4 --skipped-windows 21 --unit 162 --floor 162 --hardened-scan --guard-linux 48 --guard-windows 49` (5311 + 2; 1135 + 0). **These numbers are for BASE `bd6f12b1`; if S2 or a rebase gives another main, re-derive every number from THAT main's own push run by GET** (total + 2, rules + 0, its own unit, floor, skips and guards) and print the arithmetic. Last line PREDICTED `HOSTED <sha40>: PASS`. **A red hosted job is `STOPPED: NEEDS TUESDAY`; never re-run.**
9. **CONTEXT BAND:** at about 70% start no new step; at about 75% stop at a safe boundary (files whole, processes ended by pid, no slot held, every mutant undone, no rebase in progress) and write `<project>/1_Project_Definition/Briefs/2026-12-07_B2730C_X316_HANDOVER.md` (done / in hand with `status --porcelain` and the seven files' sha256 / next / processes left / decisions a successor keeps), last line `HANDOVER B2730C-X316: next <step> | done <steps>`.
10. **STATUS sections:** Step 0 | Q AS STAMPED | PRIOR WORK | THE TOOLS | BASE'S RUNS | PREDICTIONS | RED ON BASE | GREEN | THE MUTANTS | 247 | 204 | RED OUTSIDE THE LANE | THE REQUIRED SECTION | OUTSIDE THE FRAME | THE CHAIN | CHECKS | MAIN MOVED | COMMIT AND PUSH | HOSTED RUN | DEVIATIONS | NOT RUN | FOR RECORDS | FOR TUESDAY | Commits. A READY without `## PRIOR WORK` is returned unread. **LAST LINE on finish is EXACTLY one of:** `READY B2730C-X316: <sha40>` | `STOPPED: NEEDS TUESDAY <one question>` | `BLOCKED: <reason>` | `HANDOVER B2730C-X316: next <step> | done <steps>`.

## CHAIN INPUTS
Step 0: this kit, the stamp. 1: `<src>`, the origin, S2. 2: the clone (1). 3: the built BASE (1), `gate/texts_x316.py` (1). 4: the cells (3). 5: the green tree (4), `gate/mutants_x316.json` (1), `keep` made here. 6: the tree after the mutants (5). 7: the staged tree (6), `gate/checks_x316.py` and the message (1), the added-lines file made here. 8: the commit, `gate/mainmoved_x316.py` and `gate/hosted3.py` (1). No step needs a file a later step makes.

## THE PARTITION (from both sides)
- **X309** (branch `b2721a/x309-signin-start-page`, ten files by compare GET at head `d679bce5`) and **X313** (five files, by its kit and its clone's `git status`) share 0 files with your seven (MEASURED). `mainmoved_x316.py` over X309's head: hits 0, members equal 2 of 2, controls FIRED. Neither lane's own main-moved program lists a file of yours. **You may build beside both, and the three may land in any order as far as files go.**
- **A printer fix round** would own `EntryAsync`, `PanelSignIn.cs` and `PanelDevices.cs`: you touch none of them; a landing on `PanelDevices.cs` is a STOP by your main-moved program.

## HEAVY
**ONE OXPd heavy slot, through `<lane>/gate/heavy.py` only**; kit B2259 lines 244-246 and kit B2686A line 211 (R3) apply with `<lane>` and the owner word `'B2730C seat X316'`. A job is `python3 -I '<lane>/gate/heavy.py' '<lane>' 'B2730C seat X316' <label> '<clone>' [K=V ...] -- <command>`; one at a time, a new label each. Every `dotnet restore` carries `CI=true` before `--`, `--locked-mode` and `-p:NuGetAudit=false`; every build and publish carries `-p:NuGetAudit=false`; a restore error that is not NU1900 is a STOP. `ORPHAN` lines are ended by pid only; exit 96 is `STOPPED: NEEDS TUESDAY checkout busy: <its owner line>`, 97 and 98 are `BLOCKED: <its line>`. The two slots are shared: a wait is normal. Print `LC_ALL=C uptime` with `date` before each job.

## STANDING LINES AND HOLDS
No message to any human, no mail, no Jira call. Never skip a failure. **Never delete** (MOVE to `<lane>/_quarantine/`); never touch a temporary keychain file or any file in `$TMPDIR`. Not run = NOT RUN. **A frozen text, cell, mutant row, hash or message is never changed by you; the seven files change ONLY by `texts_x316.py` and the mutant tool.** Every count with a positive control by `/usr/bin/grep -i`; name scans underscore-aware (`(?<![A-Za-z])<name>(?![a-z])`, control `_by_<name>_`); never send stderr to `/dev/null`. No B-number, seat id, person's name or who-decided in repository text. No package, csproj, lock file, `InternalsVisibleTo` or `FLOOR` change. Your programs never sit inside `<clone>`. No download, `sudo`, `brew` or `apt-get`. No token, key or user name is stored, logged or printed. This lane writes no records file; STATUS and a HANDOVER are built whole, ENCODED whole, written to a temp file beside the target, then `os.replace`d. Every working clock is printed by `date` in the same command. **No history.md entry, even at wrap: STATUS only. NOTHING is deployed, released, printed or sent.**

## FOR RECORDS (copy into STATUS as RELAYED)
- **A new owed item is due** (no item names this defect): the server's sign-out and scan start sent 2005/08; changed to 2004/08 by this lane; both calls stay unmeasured on the M577 until a run there.
- `Design/02_architecture.md:250` and `:1345` still say which version a device accepts is UNMEASURED; the M577 read of 2026-11-24 is newer. Not changed here.
- The adapter README's bullet "The top-level buttons are not run against a device" is older than the button runs of 2026-12-04 and 2026-12-06. Not changed here.

## FOR TUESDAY
- **THE G1 BRIEF (round 1 of 2):** read `<BASE>..<head>` whole (7 files) and both `MUTANT` lines. Ask: does any place in the server still build the options without a version (run your own census); do N30 and N31 read the request as the device received it, through the product's own callers; were they the only reds on BASE; is each call still sent once; does any sentence claim more than one read on one printer. Plus the hosted run and CodeQL.
- **No setting is added:** the test server's new image needs no change of its settings for this lane. A landing does not reach the printer by itself.

## Questions with defaults (none is STOP-class; every default is already built above)
- **Q-1 (the design):** (a) the two callers name 2004/08 (default). Cost: a printer that took only 2005/08 would need a code change; none is known and HP's library sends 2004 to all. Alternative (b): an optional `Suite:Devices:<i>:Addressing`, default 2004. Cost: `PanelDevices.cs`, its rule, its cells and `SV/README.md` (X309's file, so it starts after X309 lands), and a setting nobody needs today. Alternative (c): change the library's default. Cost: the landed cells A01, A02, C07 and K01, ZS04 and T03 pin it. (b) or (c) needs a re-draft.
- **Q-2 (order):** start now beside X309 and X313 when a heavy slot is free; land in any order, before the test server's new image is built (default).
- **Q-3 (window):** READY by Step 0 + 120 minutes, push by + 95 (default).

## Stamp
- (S1) STAMP (`STAMPED <time> AEDT <date> by <seat>`; what Tuesday read whole and re-printed): STAMPED 08:06 by Tuesday s461. Read whole: this kit, its drafter report, and every added and removed line of x316_texts.diff. Re-hashed in the stamp action: 12 of 12 tools on disk and 7 of 7 BASE files from GitHub at S2, all equal. Re-printed at source: B2044 STATUS 103-105, X228 STATUS 73, X277 STATUS 122. The frozen C# has never been compiled: a compile or analyzer error is a question to Tuesday, as THE CONTROLS say.
- (S2) BASE (40 hex; its push run's total, rules, unit and floor for Step 8; open pull requests; `matching-refs/heads/b2730c`): bd6f12b11dd48bdddd2b59d11a81a59bdc4c552e, main read by GET by s461; 7 of 7 check-runs success; its push run's numbers as the drafter read them (run 47699623335): total 5311, rules 1135, unit 162, floor 162. Open pull requests: 219 (X309, head d679bce5), which is expected to land while you build: that is a named MAIN MOVED, and so is X313's landing. matching-refs/heads/b2730c 0 (control heads/b27 11).
- (S3) PANES (the live panes by cockpit name; which may run beside this one; `<lane>` absent; `heavy-slots`; free slots): Datasec/OXPd2-X309 and Datasec/OXPd2-X313 may run beside you, and any Datasec/OXPd2-R* records seat. The lane folder is absent; heavy-slots holds 2. X313 uses one slot; X309 has finished its runs.
- (S4) Q-ANSWERS (Q-1 to Q-3): Q-1 a; Q-2 default, start now; Q-3 default. All three are Tuesday's decisions.
- (S5) MODEL-AND-LEVEL (model id, routing row, level; both variables inside the quotes; port block none): claude-opus-5-5, routing row C2 and the project's CLAUDE.md line 7; BRIEF_SEAT_LEVEL=opus and CLAUDE_CONFIG_DIR inside the quotes; port block none.
- (S6) HARD-STOP (absolute latest start; READY; push by; hard stop): latest start 09:00; push by Step 0 + 95 minutes; READY by Step 0 + 120 minutes; HARD STOP 11:30.
- (S7) HEAVY-SHA (the sha256 of `<src>/heavy.py`): df9add82469efad09634dafcb6ae4c57f72999e909fce03799d3c2b121249c28

**Launch (Tuesday), after the Stamp, only when a heavy slot is free, level and account inside the quotes:** `bash /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/launch_when_cool.sh Datasec/OXPd2-X316 "CLAUDE_CONFIG_DIR=/Volumes/Datasec_DEV/TUESDAY/4_Credentials/.claude BRIEF_SEAT_LEVEL=opus bash '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/brief_seat.sh' '/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2' '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-07_B2730C_SEAT-X316_oxpd2-server-printer-calls-addressing-2004.md'"`. **"Launched" means BOTH within 5 minutes of the waiter's exit: the pane shows the seat's statusline AND the STATUS file exists.** **Your commission is THIS file (read-only);** Step 0 copies it unchanged.

READ-WHOLE-BY-TUESDAY: DONE by Tuesday s461 08:06
