# VERDICT B2802 / X345: G1 gate round 1 of 2 (lane OXL part 1: items 152 code half, 376, 313 lab row, 155 lab wording)

Gate: Opus 5.5 G1 reader, 2026-12-08 11:08 AEDT. Head `ce7369781964b842d338ce7766e7571077763c43` on `b2798/x345-oxl-lab`, parent `257208a8` (PR 236's squash). Read only. One file written (this one).

STATUS last line checked first: `READY B2798-X345: ce7369781964b842d338ce7766e7571077763c43` (matches the commission).

## FOUND

- **F1 Minor**: `src/Datasec.Suite.Lab/Commands/Oxpd1/README.md:352` (head) keeps the sentence "only a mode changed by hand makes this shape". BACKLOG item 376 records the PR 207 review's F2 (BACKLOG.md:2955): a umask without the owner's search bit, or a folder another program puts in the session folder, makes the same shape. Either of those is a way to get here without anyone changing a mode by hand, so the sentence claims more than the record supports. The code is right either way: it now names the shape whatever caused it. Found by reading the diff and BACKLOG. Fix: drop the sentence, or name those two causes. This is wording only and does not block.
- **I1 Info**: `README.md:205` says "A run folder it can list but not enter is named unreadable". Taken alone, this is wider than the code. The code names the folder only when the listing names `undo-list.tsv` (LabFiles.cs:476). `README.md:207-209` and `:347-351` add that condition in the same paragraph, and `:351` says a folder whose listing names no list is a folder without a list. The full paragraph is accurate.
- **I2 Info**: `LabFiles.cs:571-576` is the summary of `Oxpd1UndoOwedVerb`. It lists the unreadable kinds as "a run folder it cannot open, or a session folder it cannot list" and does not add the new "cannot be entered" kind. Nothing in it is false, it is just incomplete. The summary of `UndoList.Read` (`:436-443`) was updated.
- **I3 Info**: `NamesList` also counts a failed second listing as naming the list (`LabFiles.cs:430-433`), and the README does not say so. This only happens in a race, such as a folder removed or its mode changed between `:464` and `:428`. The fault goes the safe way: exit 11, never a false "nothing is owed".
- **I4 Info**: the U09 rows that expect a refusal (0400 and 0600) would fail under root, because root can enter a folder whatever its mode. U06 (`Oxpd1WriteTests.cs:574`) has the same exposure. The hosted Linux runner is not root, since U09 was green there.
- **I5 Info, outside the change**: DA15's closed-port half takes its port from `DeviceAuthCellTests.ClosedPort()` (`tests/Datasec.Suite.Adapters.Oxpd2.Tests/DeviceAuthCellTests.cs:603-610`). That method binds an ephemeral port, frees it, and returns the number. Between that and the connect at `:332-335`, any listener in the same test run (TLS stubs in parallel cells) can take the port. Then the pinned TLS handshake fails, which gives `TlsFailed` in place of `TransportFailed`. That is the attempt-1 shape exactly. This cause is DERIVED from the code, not measured. It is a candidate owed item for the records pass. It is not this change's: the Oxpd2 test project references only `src/Datasec.Suite.Adapters.Oxpd2` (its csproj line 7), and this head adds no listener (U09 runs `undo-owed`, which sends nothing; L02 only calls `Parse`).
- **I6 Info (process)**: STATUS D2 records two `cd` slips that broke the kit's "never cd". Every command named absolute paths and no result depended on the working folder (the seat's claim, consistent with the logs it cites). STATUS D3 asserts the control row as "no line starts with `unreadable: `". This deviates from the kit's "no `unreadable`" and is correct: the summary line always contains the word (LabFiles.cs:647).

No Blocker or Major.

## Answers to the questions

**Q1: NamesList and the new branch** (LabFiles.cs:424-434, :473-482)
- **A false "owed" on a clean folder: no.** The branch fires only when all of these hold: `File.Exists(path)` is false, `Directory.Exists(path)` is false, and the folder's own listing has an entry whose name is exactly `undo-list.tsv` (ordinal comparison, `:428`). A clean or dry-run folder has no such entry, so the result is false and the folder is skipped as before. The temporary file `undo-list.tsv.new` (`:415`) does not match. On Unix, .NET's `File.Exists` is true for any entry that is not a folder (FIFO, socket, dangling link), so none of those reaches the branch. The only ways to name a clean folder are the race in I3 and a list that appears between `File.Exists` and the listing. Both give exit 11, which is the safe direction.
- **Skipping a folder that holds an owed list: no reachable shape found.** Without search permission (0400, 0600), the listing names the list, so the folder is named. Without read permission (0000, 0100, 0300), `:464` throws and the folder is named "cannot be opened" (U06). With both, the list is read. A list that is a real folder (or a link to one) in an enterable folder is skipped, as at BASE (U07 "a list that is a folder"). That is not a list.
- **catch returns true:** this is safe for the command's purpose. A listing failure can only turn "skipped" into "unreadable" (exit 11), never the other way. The catch filter (IOException or UnauthorizedAccessException) matches `:467`. `Any()` runs inside the `try`, so a fault during lazy enumeration is caught.
- **Dangling link named undo-list.tsv:** `File.Exists` is true for it. U07's row at `Oxpd1WriteTests.cs:598` expects `unreadable: r1/undo-list.tsv (FileNotFoundException)` and stayed green on the seat's run and on hosted Linux. So the link goes down the old read path (`:486-494`) and never reaches the new branch. Even if `File.Exists` were false for it, the branch would name it unreadable. Neither path ends in "nothing is owed".
- **Race between the two listings:** see I3. Atomic `File.Move` (`:417`) means a list that exists never has a gap. A first-time write that is not yet moved shows only `.new`. In the worst case the result is a false "unreadable", never a false "clean".
- **Case-insensitive file system (macOS default):** the listing returns the name as stored on disk, and the lab writes exactly `undo-list.tsv`, so the ordinal comparison matches. A list renamed by hand to another case (for example `UNDO-LIST.TSV`) is handled differently by case: in an enterable folder, `File.Exists` finds it on macOS and reads it (behaviour as at BASE), and in a folder that cannot be entered it is skipped. Only a hand-renamed file inside a hand-changed mode reaches that case. Not graded.

**Q2: U09 (4 rows), L02 (6 rows), the mutants, Windows**
- **U09 refusal rows (0400 beside, 0600 beside, 0400 alone)** each assert exit 11, the "cannot be entered" line, no "nothing is owed" and no "no undo list was read" (`Oxpd1WriteTests.cs:697-700`).
  - At BASE: the two "beside" rows exit 0 (Equal fails), and the "alone" row prints "no undo list was read" with no unreadable line (Contains fails). These are the seat's measured reds at Step 2, and they match the code.
  - The control row 0500 asserts the owed line of r9 and that no line starts with `unreadable: ` (`:691-694`). It fails if the branch fires on a folder that can be entered.
  - Each row can fail.
- **L02 (6 rows)**, `Oxpd1ButtonPostTests.cs:59-72`. The arguments pass the run, credentials, pin and write checks (`Oxpd1Command.cs:622-644`). None of the six kinds is a button kind (`:648`), and `buttonPost` sets `anyButton` (`:647`), so `:694-697` returns that literal. Every row can fail.
- **The three mutants, read against the code:**
  - mNotEntered (`&& path.Length < 0`) stops the branch from firing, so the three U09 refusal rows go red and the control stays green.
  - mFolderTerm (drops `!Directory.Exists(path)`) makes U07 "a list that is a folder, alone" name r1 unreadable. That removes "no undo list was read" (U07 asserts Contains, `:643`), so exactly that row goes red. Its other rows either have `File.Exists` true or (the symlinked run folder) a readable list, so they stay green.
  - mButtonPost (drops `|| buttonPost is not null`) makes `anyButton` false. Each of the six kinds then falls through to its own checks: the agent or certificate refusals have different text, and Enable/Disable return options (non-null). All six L02 rows go red.
  - The seat's `mutants.out` claims (3 of 3 MATCH) agree with this reading.
- **Windows:** U09 returns early before `SetUnixFileMode` (`:653-656`), which would throw there, the same pattern as U06. The README says "Windows has no Unix file mode and is untested" (`README.md:350-351`). That is accurate: on Windows the cell passes with no assertions. The README's "on Linux and macOS" is also accurate, but only Linux is hosted; macOS was measured on the seat's machine (Info, not graded).

**Q3: item 155 wording** (`README.md:361-366`)
- The mark is `Oxpd1Soap.HeldChildrenMark = "[removed:children]"` (Oxpd1Soap.cs:42). It is added after the replacement text only when `element.HasElements` (`:389`). That matches "marks such an element that held element children ... after the replacement text".
- `common.xsd` (contracts/.../common_2010_04_14) `NetworkCredentials` holds `userName` (`:540`, required), `password` (`:548`, required) and `domain` (`:556`, minOccurs 0). That matches "always holds children (a userName and a password, and may hold a domain)".
- `Oxpd1Writer.cs:946-951` writes `networkCredentials` with `userName` and `password` children when the agent has a `NetworkCredential`. That matches "the product's own writer puts one in an agent record that carries network credentials".
- The Lab reads no mark: `git grep removed:children` over `src/Datasec.Suite.Lab/*.cs` finds nothing (rc 1). The only hit under the Lab is this README line. So the wording matches the code, and the reason it gives is sound.

**Q4: scope, secrets, names**
- Diff `ce736978^..ce736978`: exactly 4 files, all M, +111 -11. They are `src/.../Oxpd1/LabFiles.cs` (+24 -2 of code), `src/.../Oxpd1/README.md`, `tests/.../Oxpd1/Oxpd1ButtonPostTests.cs` and `tests/.../Oxpd1/Oxpd1WriteTests.cs`. No other `src/` file and nothing outside the Lab src and tests folders. The compare `edf85d1e...ce736978` by GET lists the same 4 files.
- Secret-shaped literals: none. A grep of the added lines for token, key and long base64 shapes hits only identifiers (`CancellationTokenSource`, `guard.Token`). The pin in L02 is `new string('a', 64)`, synthetic.
- No B-number, seat id or person's name in the added lines or the commit message (grep returned nothing). No non-ASCII byte was added.
- Commit identity: `kamil.kreiser@datasec.com.au` as both author and committer.
- READMEs: accurate, apart from F1 and I1.

**Q5: hosted proof (GET) and the merge with main**
- Run 47945391289 (push, head ce736978): run_attempt 2, completed, success.
  - **Attempt 1:** secret-scan, linux and rules success; windows failure (job 147069423804).
  - **Attempt-1 windows log:** checks out ce736978. The one failed cell is `Adapters.Oxpd2.Tests.DeviceAuthCellTests.DA15...` ("Expected: TransportFailed / Actual: TlsFailed", at `DeviceAuthCellTests.cs:335`). Summary: total 5772, failed 1, succeeded 5750, skipped 21.
  - **Attempt 2:** windows job 147076919650 was re-run (23:46-23:57Z) on ce736978: Passed!, total 5772, failed 0, succeeded 5751, skipped 21, GUARD clean (49 files) and (47 files; edition oxpd1). The attempt-2 linux, rules and secret-scan jobs (147076922283, 147076922877, 147076985203) carry attempt 1's start and finish times, so they are attempt 1's results carried over, not fresh runs.
  - **Linux log (job 147069423890):** ce736978, Passed!, total 5772, failed 0, succeeded 5768, skipped 4, GUARD clean 48 / 46.
  - **Check runs of ce736978:** 4, all success.
- **Does this change touch anything DA15 depends on? No.** DA15 lives in the Oxpd2 adapter test project, which references only `src/Datasec.Suite.Adapters.Oxpd2`, and this head changes no file there. The change adds no listener or socket. The likely cause is the port race in I5.
- **Merge with main edf85d1e:**
  - Compare `edf85d1e...ce736978`: diverged, ahead 1, behind 1, merge base 257208a8.
  - Main's one commit is PR 237's squash. It touches 3 files: `src/Datasec.Suite.Panel/Apps/UniversalPrint/HeldJobsPage.cs`, its README, and `tests/Datasec.Suite.Panel.UniversalPrint.Tests/UniversalPrintPageTests.cs`.
  - Files shared with this head: 0. No Lab file and no project file, so the Lab result cannot change.
  - The PR run's totals will be main's own total + 10, not 5772. That is expected and not a finding.
  - Refs by GET: main = edf85d1e, the branch = ce736978, 0 open PRs from the branch (Tuesday opens it).

## TESTED (by this gate)
- I read the whole kit, the drafter report, the whole STATUS, ANSWER-1, and BACKLOG items 152, 155, 313 and 376.
- I read the whole diff `ce736978^..ce736978`, plus at the head:
  - `LabFiles.cs:380-660`
  - `Oxpd1Command.cs:520-720`
  - `Oxpd1WriteTests.cs:530-700` (U06, U07, U09)
  - `Oxpd1Writer.cs:935-960`
  - `Oxpd1Soap.cs:42` and `:380-392`
  - `common.xsd` NetworkCredentials
  - `DeviceAuthCellTests.cs:317-336` and `:603-610`
  - the Oxpd2 tests csproj references
  - the frozen mutants JSON.
- GitHub reads, all GET: the run and both attempts' jobs, each job's times, the check runs of the head, three job logs (with escapes stripped), two compares, two refs and the open-PR list.
- Greps over the added lines and the commit message for secrets, names, B-numbers and non-ASCII bytes; and over the Lab `.cs` files for the mark.

## NOT TESTED
- No build, test or mutant run. The mutants' red sets are DERIVED from the code, and the seat's MATCH is relayed.
- I did not read the logs of mutants_c3, gitleaks or the local whole runs.
- I did not check the effect of a 0400 or 0600 folder on Windows, or as root.
- The DA15 cause (I5) was not measured.
- CodeQL was not run. I did not read the rules or secret-scan job logs (their check runs are success).
- `hosted3.py` was not re-run.
- The PR's pull_request run does not exist yet.

## HOW
- Read only:
  - the Read tool on the briefs
  - `git -C <clone>` with show, diff, log and grep only (no fetch, checkout or commit)
  - `gh api -X GET` under OXPd_2's `GH_CONFIG_DIR`, with `--allow-escape-sequences` for job logs; the logs were saved to the session scratchpad and the escapes stripped before grep.
- No `cd`. No file opened under `4_Credentials` or `3_Access_Keys`. Nothing posted and no message sent.
- The verify folder was made new and was empty before this file.

GATE B2802-X345: GO WITH FINDINGS
