# VERDICT B2650: Opus G1 gate of X276 (kit B2648A: the two OXPd 1.x scan options profile reads and the lab verb `oxpd1 scan-profile`), round 1 of 2, PR 194, NOT LANDED

**Made before the commission was read: nothing.** My first `Read` of the commission at about 19:03 failed (file absent). One read-only `find`/`git log`/`grep` for `B2650` ran; its `date` printed 19:03:28 and it found nothing. No file or folder was created before the coordinator's message. `2026-12-05_B2650_verify/` and `fleet/state/s420/g2650/` were both absent at 19:03:28 (`ls` rc 1). I created them at 19:03:57, after reading the commission whole.

Reviewer: read-only, Opus 5.5. Clocks by `date`: start 19:03:57 AEDT, last GET 19:15:37 AEDT (check-runs 12 of 12 success, `pulls/194` `clean`, `commits/main` c60fb985; `evidence/last_get.out`), written about 19:17 AEDT 2026-12-05.
- Head `4c2f3de118e435daa136b8d3c49d45ae5029ca2a` on `b2648a/x276-oxpd1-scan-options-profile-read`: PR 194 open, not draft, 1 commit, +836 -17, 6 files. One parent `c60fb985`.
- **Main did not move during this gate:** `c60fb985` at 19:04:05 and 19:11:11.
- `mergeable` true. `mergeable_state` `blocked` at 19:04:05 and 19:07:33 (the PR run was in progress). **`clean` at 19:11:11.**
- GH_CONFIG_DIR: I confirmed it with `ls -d` only and read no file in it.
- Tarballs fetched by `gh api -X GET .../tarball/<sha>` into `fleet/state/s420/g2650/{head,base,x271}`: the head, base c60fb985, and lane X271's branch head 99a3e01b.
- `diff -rq` base..head lists exactly the 6 owned paths. `evidence/head.diff` (`diff -ruN`, 836 added, 17 removed) was read whole.

**Read whole:**
- this commission, and the B2645 commission and VERDICT (the form);
- kit B2648A (246 lines: THE DECISIONS, THE FILES, THE CELLS, THE MUTANTS, FOR TUESDAY, Stamp S1 to S8);
- X276's STATUS (188 lines);
- the PR 194 body.

**Read at head:**
- `Oxpd1Scan.cs`: `:1`-`:60`, `:110`-`:330`, `:356`-`:470`, `:595`-`:845`, with the reader at `:212`-`:323` and `Finish` at `:694`-`:715`;
- `Oxpd1Client.cs`: `:120`-`:180` and `JudgeGuest`;
- `Oxpd1Soap.cs`: `:280`-`:310` (the mask);
- `DenyListData.cs`: whole;
- `Oxpd1Command.cs`: `:11`-`:175`, `:340`-`:400`, `:1261`-`:1465`;
- `Oxpd1PanelScanStarter.cs`: its scan calls;
- `scan.xsd`: both profile types, their item types, and the request and response elements (`:5246`-`:5312`);
- kit B2636F (X271): THE FILES, THE OWNED PATHS, SHARED FILES AND MAIN.

**Limits I kept:**
- In the OXPd checkout I used no git verb. I read only the lane's STATUS and logs.
- I took and touched no `wave1-heavy.lock.d*` folder. None existed at 19:07:14, and `heavy-slots` read `2\n`.
- No device, printer or `192.168.8.157` call.

## Answers: THE GATE BRIEF (kit FOR TUESDAY)

1. **Every new call is a read from HP's service description. No added path reaches the start or the cancel.**
   - The two new rows are `GetBasicOptionsProfile` and `GetFileOptionsProfile`. Each has SOAPAction `.../IScanService/<op>`, and each response and result name is `<op>Response`/`<op>Result`. These equal `scan.xsd:5256`/`:5259` and `:5306`/`:5309`.
   - The request bodies reuse the landed default-options cases, with `transmissionMode`, or `fileType` and `colorMode`. They equal `scan.xsd:5248`/`:5297`, and S01 validates both envelopes against the schema.
   - The lab's only call array is `[BasicOptionsProfile(), FileOptionsProfile(type, mode)]` (`Oxpd1Command.cs:1435`). Each call is checked by `Refuses` before it is sent, and `Refuses` is `!Kinds.Contains(kind)`.
   - The added product lines name `StartScanJob`, `CancelScanJob`, `DefaultBasicOptions(` or `DefaultFileOptions(` 0 times. The planted control fires (`evidence/q2_added_scan.out`).
   - Check C2 PASS (STATUS). SP02 is green, and `mLabRefusesNone` turns it red.
   - Measured by me:
     - `gLabThirdCall` appends `DefaultBasicOptions()` to the array. The guard refuses it and SP01 goes red, so the guard is live.
     - `gLabNoGuard` removes the guard. Nothing goes red, because the array is fixed (I2).
2. **The credential takes the landed admin path. There is no literal and no new sender (D1).**
   - `CallAsync` is unchanged in shape. Every kind goes through `_client.SendAdminReadAsync(row.Operation, ...)` (`Oxpd1Scan.cs:679`).
   - That sender reads the named setting at each call (`Oxpd1Client.cs:136`) and sends HTTP Basic for `admin`. A missing setting ends in `NoCredential` before any connection.
   - `Oxpd1Client.cs` is byte-equal at base and head (not in `diff -rq`).
   - The lab gets the password with `CredentialsFile.Read(read.CredentialsPath, read.PasswordName)`. Its setting reader answers that one name only, token for token the landed `PinnedReadAsync` (`:346`, `:360`); at head `:1411` and `:1425`.
   - No option carries a password, and the added lines hold no literal password (`evidence/q2_added_scan.out`).
   - S14 asserts user `admin` on both requests.
3. **The reader is strict where a malformed answer could reach the caller. The masked flag is handled without being read (D3).**
   - The reader's names were compared with `scan.xsd` by program (`evidence/q_xsd_profile.out`). All 25 basic and 4 file lists match HP's names and order, `name_eq True` and `item_eq True` on every row.
   - The schema gives every list `minOccurs 1` with an item `min1 max unbounded`, and gives `FileTypes` `fileType min1`. So the reader's "one or more" rule matches HP exactly and rejects no answer HP permits.
   - The four bounds are `xs:float`. `IsOptionValue` accepts float lexical forms.
   - **The answer reaches the caller only through `Finish`.** `Finish` re-parses the MASKED result with `ProfileOf` and sets `MalformedAnswer` when it is null (`:699`-`:703`). So `Read`'s own shape test is a second, redundant guard (I1).
   - S15's breakers and S16's three rows are green. Each of the kit's five adapter mutants MATCHES at an outcome or profile assertion (`ScanTests.cs:858`/`:859`/`:786`/`:801`/`:912`).
   - **Five checks of the reader have no cell (m1).** My `gItemsNotBare`, `gPairNames`, `gFlagElements`, `gValueAttr` and `gEmptyTypes` each built 0/0 and ran 381 with **0 reds**. Reading the code, each check is right. None is pinned.
   - **D3, the flag:**
     - The deny-list stems were matched against the 63 element names of both profiles and their request and response elements. Exactly one hits: `isPdfEncryptionPasswordSupported` on `password` (control `documentName` hits; `evidence/q_stems.out`).
     - The reader requires the flag FIRST, checks only its name and `HasElements`, and drops it with `children.RemoveAt(0)`. It never reads `.Value`.
     - `Supported(flag)` is null (S14). SP01 shows the word in no output line.
     - `mFlagKept` MATCHES. My `gFileNoFlag` (the flag not dropped) turns S14 and S16 `good` red.
4. **The lab verb stops after a refused password, with ONE request carrying it, and the password is in no output or run file.**
   - On `Unauthorized` or `Forbidden` the verb returns `AuthenticationFailed` at once (`:1452`-`:1453`). On any other end that is not a profile it returns `ReadFailed`.
   - SP03 401 and 403 give exit 6, and 500 gives 8, each with `CarryingPassword == 1` and 2 requests.
   - Measured by me:
     - `gLab401Continue` (a `break` in place of the return) turns SP03 401 and 403 red at `:112`.
     - `gLabPasswordPrinted` (`lines.Add("p " + password)`) turns SP01, SP03 x3 and SP05 red at `AssertNowhere` (`:57`) and `:116`/`:155`. The guard over output and run files is live.
   - No added product line logs, writes a file, reads the environment or builds an exception message. The password variable has only three uses: its read, its null check and the setting lambda (`evidence/q2_added_scan.out`).
   - SP04: a usage error makes 0 TLS connections.
5. **Every value in the cells is synthetic.**
   - The values come from HP's enumerations, are built in the test, and are validated against `scan.xsd`. S14's planted `Res301x301` fails validation.
   - The password is the lab test's own `Oxpd1ReadTests.Password`. The UUID `5ca70000-...-c010` is hand-made. Hosts are `127.0.0.1`.
   - Added lines hold no email, no IPv4 but `127.0.0.1` in a comment, no non-ASCII, and one URL (the XML Schema namespace). The controls fire.
6. **Hosted run and CodeQL:** see CHECKS.

## Answers: the commission's questions

1. **D-5's substitution lost nothing.**
   - The 6 head files from the tarball hash to the kit's THE FILES AFTER values, **6 of 6**. The 5 base files hash to its BASE values, and the new file is absent at base.
   - `git hash-object` of each tarball file equals GitHub's tree blob id at `4c2f3de1`, 6 of 6. So the tarball is the commit.
   - Control: adding one byte changes the hash.
   - The kit's `x276_b2648a_expected.diff` (sha256 `e493a532...` = THE TOOLS) was applied by `patch -p1` to copies of the BASE files: rc 0, 6 files patched, 0 `.rej`/`.orig`, and `cmp` equal to head **6 of 6**. Negative control: a `--dry-run -N` onto head refuses (rc 1).
   - My own `diff -ruN` also gives 836/17, against the kit's 837/18. The ordered compare is equal for 2 files, multiset-equal for 3, and different for `Oxpd1Scan.cs` (225 against 227 lines). It is a diff-alignment artefact, the same one D-5 records, and byte equality is the proof (`evidence/q1_*.out`, I5).
2. **Security of the read path:** see GATE BRIEF answers 1, 2 and 4.
   - The verb can make only the discovery-tree GET (no password) and the two profile reads. `Oxpd1ClientOptions` and the client are built exactly as the landed `oxpd1 read` builds them.
   - No added line puts the credential in a print, log, store or exception.
   - The flag is never read or reported.
   - **What the cells do NOT prove:**
     - Every device answer is the stub's. How an M577 answers either profile is UNMEASURED.
     - Whether it accepts the `admin` user for these reads is UNMEASURED (HP admits guest or administrator, `scan.wsdl:235`).
     - Whether its answer is in the `scan.xsd` 2010_04_14 shape, and not `BasicOptionsProfile2`/`3` (`scan.xsd:6386`, `:7413`), is UNMEASURED.
     - Whether its value text could hold a deny-listed stem or the password is UNMEASURED.
3. **The closed list is closed, and nothing else in `src/` reaches the profiles.**
   - `For` is unchanged, `Rows.FirstOrDefault(...) ?? throw ArgumentOutOfRangeException`. S17 asserts the throw for `(Oxpd1ScanKind)6`, and `mForAny` MATCHES at `:912`.
   - `ReadKinds` equals {GetDefaultBasicOptions, GetDefaultFileOptions, GetBasicOptionsProfile, GetFileOptionsProfile}, and S17 asserts it ordered. No product code consults it (1 hit, its definition).
   - Callers at head (`evidence/q3_*.out`):
     - `OptionsProfile` occurs only in the adapter, the lab and their tests.
     - The 14 `ProfileOf(` hits outside them are `PanelRoutes.ProfileOf` (a `PanelProfile`), which is unrelated.
     - `Oxpd1ScanKind`, `ReadKinds`, `Oxpd1ScanProfile` and `scan-profile` occur 0 times outside the adapter and the lab. Control: `Oxpd1ScanCall` 5 hits there.
     - The one server user of the scan caller, `Oxpd1PanelScanStarter.cs`, is byte-equal at base and head. It builds `DefaultBasicOptions()`, `DefaultFileOptions(...)` and `StartScanJob(...)` explicitly, and switches on no kind.
     - `InternalsVisibleTo` of the adapter names only its test project.
4. **Lane X271 is disjoint by path, and neither squash needs a re-run for the other.**
   - X271's branch `b2636f/x271-oxpd2-up-release-form-and-page-texts` is at `99a3e01b`, ahead 1 and behind 0 on the same `c60fb985`. It has 5 files under `src/Datasec.Suite.Panel/Apps/UniversalPrint/` and `tests/Datasec.Suite.Panel.UniversalPrint.Tests/`.
   - PR 194 has 6 files under `AD`, `LB`, `AT` and `LT`. The intersection is 0, and they share no directory.
   - X271's changed lines name `Oxpd1`, `ScanKind`, `OptionsProfile` or `Lab` 0 times (control `UniversalPrint`/`Release`: 33). PR 194's name `UniversalPrint`, `Panel` or `HeldJobs` 0 times (control `OptionsProfile`: 51).
   - Project graph: `Panel.UniversalPrint.Tests` references only `Panel`, and `Panel` references nothing. `Lab` references `Adapters.Oxpd1` and not `Panel`.
   - Neither kit's rebase STOP list names the other's paths.
   - **The both-landed tree was built and run:** head plus X271's 5 files, the same tree whichever squash lands first.
     - Locked restore rc 0. Build 0 Warning(s), 0 Error(s).
     - Adapter `Total: 381, Failed: 0`. Lab `Total: 390, Failed: 0`. UniversalPrint `Total: 80, Failed: 0`, with U36 to U39 present in its dll (4).
     - Whole solution (`dotnet test --solution ... --no-build`, started at load1 2.50): **`total: 5099`, `failed: 0`, `succeeded: 5095`, `skipped: 4`**, 0 failed assemblies (control: 66 "passed" lines), no CELL-WATCH line (`evidence/m_solution.out`).
     - 5099 = PR 194's 5084 + X271's 15, which is the DERIVED main total after both land, now MEASURED locally.
   - X271's head is a running lane's branch and may still move. If it moves, the test above is of `99a3e01b` only.
   - Main's push run after both land: total 5056 + 28 + 15 = **5099** (X271's own "total + 15"), rules 1127 + 1 + 0 = **1128** (DERIVED from both kits).

**PR 194 body against the diff and STATUS.**
- **True:**
  - The pr_body_facts block: per-file counts equal `commits/4c2f3de1`'s file list (216/9, 209/2, 3/2, 242/4, 157/0, 9/0).
  - The four "seat's runs" numbers are copied from STATUS (363 to 381, 380 to 390, 5084/0, 8 of 8, run 47496367040 at 5084/1128/161).
  - "No server, panel or app uses the profiles yet" is true (Q3).
  - "the PDF password flag's value is never read" is true.
- **Loose (I4):**
  - "a lab verb ... that makes only those two reads": the verb also makes the discovery-tree GET, without a password. True of scan calls.
  - "this pull request is gated (one review gate)" was written before this gate.
  - The body carries the word `seat`.
  - The PR title, 79 characters, differs from the commit subject, 247 characters.
- **Commit:**
  - Subject starts `OXPd scan:`, ASCII. The body is the one `Co-Authored-By` line.
  - Author and committer are on the company domain. One parent.

## CHECKS

- **CHECKS: 12 of 12 success at 19:11:11 AEDT** (`evidence/checks2.out`):
  - push run 47496367040 (linux, windows, rules, secret-scan);
  - pull_request run 47497078748 on `Merge 4c2f3de1... into c60fb985...` (the same four);
  - CodeQL Analyze (python), (actions), (csharp);
  - `CodeQL` (github-advanced-security) success, "No new alerts in code changed by this pull request".
- At 19:07:33 the `CodeQL` check read `completed neutral` "1 configuration not found" while csharp ran. It was success by 19:10:06 (I6, transient as in B2645's I6).
- PR run job logs (`evidence/pr_joblogs.out`):
  - linux: `total: 5084` x2, `succeeded: 5080`, `skipped: 4`, `failed: 0`, GUARD 48/46.
  - windows: `total: 5084` x2, `succeeded: 5063`, `skipped: 21`, `failed: 0`, GUARD 49/47.
  - rules: `RULES: clean (1128 files)`, `Ran 161 tests`, `UNIT-TEST FLOOR: ran 161, floor 161`.
  - secret-scan: `no leaks found` x3, with its planted controls firing (`leaks found: 1`; neutral-scan `25 of 25`).
  - `0 Warning(s)`/`0 Error(s)` both legs.
  - These equal the kit's PREDICTIONS (5084, 1128, 161/161, 4/21, 48/49, 46/47).
- Code-scanning analyses on `refs/pull/194/head` at `4c2f3de1`: csharp, python and actions, `results_count` 0 each. Open alerts: 0 on the PR refs and 0 on main (no positive control available).
- Mergeable state: **`clean`** at 19:11:11, with main still `c60fb985`.

## Findings

| # | Grade | Where | Evidence | Disposition |
|---|---|---|---|---|
| m1 | Minor | `Oxpd1Scan.cs` reader: `Items`'s `Bare(list)` (`:297`), `ColorModeOf`'s two element names (`:305`), the flag's `HasElements` (`:250`), `ValueOf`'s attribute test (`:322`), `ColorModeOf`'s `types.Count == 0` (`:312`) | Gate mutants `gItemsNotBare`, `gPairNames`, `gFlagElements`, `gValueAttr` and `gEmptyTypes` each build 0/0 and leave the adapter suite **381/0 green**. By reading, each check is right and matches `scan.xsd` (all `minOccurs 1`). No cell pins them, so a later edit can loosen the reader silently. The kit's B2 ("an answer is taken only in HP's form") is proved for 10+3 shapes, not for these 5. | Not a fix-round item for PR 194 (the product is right). A later test-only lane adds S15 rows for: text inside a list, an attribute on a list, an attribute on an item, a pair with `fileTypes` before `colorMode`, an empty `fileTypes`, and a flag holding an element; with these five mutants as its MATCH list. |
| I1 | Info | `Read`'s `Shaped` for the profile kinds | `gShapedAll` (`_ => true`) survives: `Finish` re-parses the masked result and makes it MalformedAnswer anyway. Defence in depth, equivalent. | No action. |
| I2 | Info | The lab's `Refuses` guard in the call loop | `gLabNoGuard` survives (the array is fixed). `gLabThirdCall` proves the guard fires when a third kind is added (SP01 red). SP02 pins the predicate. | No action (intended, Q-D4). |
| I3 | Info | `Oxpd1ScanProfileOptions.Parse` | `--read` is refused only as an option name. As another option's value (for example `--run --read`) it passes as that value. The verb never uses `Read.Read`, so no other call can follow (DERIVED). | No action. |
| I4 | Info | PR 194 body | "makes only those two reads" leaves out the discovery-tree GET, which carries no password. "gated" was written before the gate. It carries the word `seat`. The title differs from the commit subject. | Optional: pick the squash message (the commit's subject + `Co-Authored-By`) at landing. |
| I5 | Info | Q1 / D-5 | My `diff -ruN` also differs from the kit's diff in alignment for `Oxpd1Scan.cs` (225 against 227 +/- lines; 836/17 against 837/18). Bytes are equal 6 of 6 by hash, blob id and patch-apply plus `cmp`. | No action. |
| I6 | Info | `CodeQL` check-run | `neutral` "1 configuration not found" at 19:07:33, success by 19:10:06. | No action. |
| I7 | Info | Lane order with X271 | Disjoint. The both-landed tree is green locally (adapter 381, lab 390, UniversalPrint 80, whole solution 5099/0). Expect main 5099/1128 after both land. | Land by squash pinned to `4c2f3de1`; read main's push run. |

Counts: Blocker 0, Major 0, Minor 1, Info 7.

## DEVIATIONS (mine)

- **D1: TMPDIR.** The commission says "TMPDIR in scratch". I used it for the tarball and python work and for the builds. For the test executables and the solution run, TMPDIR was the session scratchpad `/private/tmp/claude-501/s/405481631712/scratchpad/g2650-tmp/`, which is outside every git work tree (`git rev-parse` there: "not a git repository").
  - The reason is in kit B2648A's WORKING DIRECTORY: the lab refuses a run folder inside a git work tree, and `fleet/state` is inside the TUESDAY repository. B2645 lost 145 Lab cells to exactly this.
  - Nothing outside scratch and this folder was written but that temp folder.
- **D2: `sed -i` on my own evidence file.** I used it once to strip my scratch path prefix from `evidence/head.diff`.
- **D3: the first whole-solution try ran no test.** It was a `dotnet test` with the shell's cwd outside the tree, so the tree's `global.json` (`"test": {"runner": "Microsoft.Testing.Platform"}`) was not read. It ended rc 1 with 33 "Testing with VSTest target is no longer supported" errors. I did not count it.
  - I re-ran it through `python3 -I -B` `subprocess.run(..., cwd=<merged>)`. That is a process working directory, not a shell `cd`.
  - The solution run started at load1 2.50 and raised load1 to about 24 while it ran (its own 33 test hosts).
- Nothing was deleted. Every mutant was undone, and both product files `cmp`-equal head afterwards. No write in any project, no GitHub, Jira, mail or board write.

## FOUND / TESTED / HOW

- **FOUND:**
  - One commit on c60fb985, exactly 6 owned paths, byte-equal to THE FILES AFTER.
  - The two calls are HP reads through the landed admin sender. The reader is exact to `scan.xsd`.
  - The flag is masked and never read. The lab verb makes only the tree GET and the two reads, stops on the first refusal, and leaks the password nowhere.
  - The kit's 8 mutants MATCH at outcome assertions.
  - 12 of 12 checks, CodeQL success, 0 alerts, mergeable `clean`.
  - Disjoint from X271.
  - One test gap in the reader (m1).
- **TESTED:**
  - On a scratch copy of the head tree (= PR 194's squash tree, main unmoved): restore `--locked-mode` rc 0; build 0/0; adapter 381/0; lab 390/0.
  - 11 gate mutants (`evidence/g2650_mutants.out`): 5 survivors = m1; `gShapedAll` and `gLabNoGuard` survive by design (I1, I2); `gFileNoFlag`, `gLab401Continue`, `gLabPasswordPrinted` and `gLabThirdCall` go red as predicted; each undone equal True.
  - The both-landed tree with X271: build 0/0; adapter 381/0, lab 390/0, UniversalPrint 80/0; whole solution 5099/0 (Q4).
  - Hash, blob, patch and ordered compares; schema-to-code by program; the stem scan; the added-line scan; caller greps; PR job logs; code scanning.
- **NOT TESTED:**
  - The kit's 8 mutant rows were not re-run. I read the seat's `mt-*.log` reds and their lines instead.
  - The seat's publishes, guard, unittest, rules and gitleaks: not re-run (STATUS and hosted read instead).
  - Any real device answer, the `admin` user's acceptance and the 2/3 profile variants (UNMEASURED; every answer is the stub's ASSUMPTION).
  - The hosted run of the both-landed tree (GitHub runs it only after landing).
- **HOW:**
  - `gh api -X GET` under OXPd's GH_CONFIG_DIR.
  - `diff -rq`/`diff -ruN`, `shasum -a 256`, `git hash-object`, `patch -p1` on scratch copies, `cmp`, `/usr/bin/grep -i` with controls.
  - `python3 -I -B` programs (copied into `evidence/`).
  - The drive-local dotnet 10.0.404 in `fleet/state/s420/g2650/{run,merged}` only, with `DOTNET_CLI_HOME` there. `LC_ALL=C uptime` was printed before every run. Load1 at each start was 1.66 to 10.63, all under 20; see D3 for the load during the solution run.
  - Evidence is in `evidence/` with `SHA256SUMS`.

GATE B2650-X276: GO WITH FINDINGS @ 4c2f3de
