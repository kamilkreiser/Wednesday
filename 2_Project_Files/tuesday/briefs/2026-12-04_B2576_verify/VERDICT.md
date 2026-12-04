# B2576 VERDICT: the G1 gate of OXPd seat X236 (kit B2570A, the blank-body fix), round 1 of 2

The reviewer was read-only, on Opus 5.5. The first `date` printed `Fri  4 Dec 2026 15:06:30 AEDT`, when the verify folder was absent. The folder was made at 15:10:24 and held 0 entries.
Commission: `2026-12-04_B2576_G1-GATE-X236_COMMISSION.md`, read whole (23 lines).

**Read whole:**
- the kit B2570A (264 lines);
- ADDENDUM-1 (18 lines);
- STATUS (338 lines; last line `READY B2570A-X236: 88b195448c2293c2ba24d27eab3dd05f931d49e7 | C-227`);
- HANDOVER (211);
- ANSWER-1 (7) and ANSWER-2 (8);
- `BASE..head`, all 9 files, as a diff (product, README and test files, with the code around them read at head);
- `mutants_x236.json`, `mutants_c3.py` (how it applies, undoes and judges);
- `s5-mutants.out` (run 1), `s5b-mutants.out` (run 2) and the 8 `mt-*.log` FAIL blocks;
- `s8-hosted3.out` and the 4 hosted job logs;
- C-227 against the words file, lines 6-7.

**Source of the tree.** The tree was read from a fresh clone of my own, `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s377/d2576/clone`. It was cloned (`--no-hardlinks`) from the lane clone. A commit id is a content hash, so the content is the same as origin's. Origin's ref `heads/b2570a/x236-blank-body-fix` = `88b195448c2293c2ba24d27eab3dd05f931d49e7` (gh api -X GET). `compare BASE...branch`: ahead 1, behind 0, files 9.

**origin main has NOT moved.** At 15:06:59, `git/ref/heads/main` = `1f21ed82abcc179ed5009cf50c1edea5c938d76f` (= BASE). Open pull requests: 0. No pull request exists for the branch (pulls?state=all&head=…: 0 rows).

## 1. THE G1 BRIEF (kit, FOR TUESDAY, line 207), question by question

**Q1. Does any new GET answer without HTTPS, set a cookie, open a session or start a sign-in?** No.

`src/Datasec.Suite.Server/ServerHost.cs:196-198` adds exactly three routes:
- `MapGet(PanelRoutes.EntryPath, EntryPageAsync)`
- `MapGet(HubPaths.Prompt, EntryPageAsync)`
- `MapGet(HubPaths.Microsoft, MicrosoftPageAsync)`

Each handler starts with `NotHttps(context) ? Task.CompletedTask : …`:
- `src/Datasec.Suite.Server/Panel/PanelRoutes.cs:786`
- `src/Datasec.Suite.Server/Panel/PanelRoutes.cs:792`

`NotHttps` (`PanelRoutes.cs:593-602`) sets 403 and writes nothing. Neither handler reads a cookie, a header, the query or a body. Neither touches `PanelSessions`, the broker or `Oxpd1SignInFlow`. Each renders a fixed page: `SignInPrompt()` at `:779`, or `ErrorPage.Render(General, null)`.

Tests and mutants:
- E01, E03 and E04 assert: no `Set-Cookie`, `rig.Sessions.Count` 0, the body ordinal-equal to the fixed page, one `no-store`.
- E02 asserts 403 with 0 bytes and no content type over plain HTTP, all three paths (`tests/Datasec.Suite.Server.Tests/PanelEntryPageCellTests.cs:38-53`).
- Mutant `mEntryGetPlainServed` turned E02 red, rows `/panel/entry` and `/panel/hub/sign-in` ("Expected: Forbidden / Actual: OK", `mt-mEntryGetPlainServed.log`).

**Q2. Is the not-HTTPS 403 still bare everywhere?** Yes.
- `PanelRoutes.cs:70` (EntryAsync) and `src/Datasec.Suite.Server/Oxpd1/SignInRoutes.cs:82-86` (StartAsync) are unchanged in the diff (no hunk touches them).
- The new handlers use `NotHttps` (bare). D3 changed only the 415, 413 and 400 lines (`PanelRoutes.cs:78`, `:85`, `:93`).
- The only addition to a 403 is the path guard's `no-store` (landed, `PanelPathGuard.cs:69-73`), pinned by E02.

**Q3. Does the missing-setting catch catch ONLY the host's refusal of a setting?** Yes, by source reading (DERIVED).
- `SignInRoutes.cs:110` (the first catch, the 503) still takes `Oxpd1SignInFull` and `EntraException{TooManyPending}`. It is unchanged except for its body.
- `SignInRoutes.cs:115` matches `IsMissingSetting` (`:131-142`): `SuiteHostException` anywhere in the exception chain, nothing else.
- Every other `EntraException`, and any other exception, falls through to the host handler's empty 500 as before (`ServerHost.cs:178`).
- `SuiteHostException` is `internal` to `Datasec.Suite.Server` (`Composition/SuiteHostException.cs:37`). The Entra library cannot throw or wrap it.
- From `flow.Start`, the only `SuiteHostException`s reachable come through `_signIn()` resolving `EntraSignIn`, which builds `EntraOptions` (`Composition/LibraryWiring.cs:50-56`, `:132-171`, `:184`). Those are:
  - `GuidOf` for TenantId and ClientId;
  - `HostName`;
  - `Authority`;
  - Graph cloud or base address.
- Every one of them is `SuiteHostFailure.InvalidOptions` naming a key. The Tls*, PanelDevices and ServerHost sites are not on that path.
- The catch also takes a setting that is present but malformed, not only a missing one (Info I3).
- The new 503 and 429 bodies are the error page TryLater, pinned by S25 (`SignInCellTests.cs:815`) and mutant `mStartRateBare`.

The negative is not pinned by any cell (Minor F2).

**Q4. Does H1 here draw only Microsoft?** Yes.
- `PanelRoutes.cs:779` `new SignInPromptView(false, false, true)`, with the parameters `(bool badge, bool digitalBadge, bool microsoft)` (`src/Datasec.Suite.Panel/Hub/HubViews.cs:33`).
- E01 asserts `Tap your badge` 0, `/panel/hub/microsoft` 1, and the title once.
- Mutant `mPromptBadgeToo` turned E01 red on both rows ("Expected: 0 / Actual: 1").

**Q5. Is S13's re-pin confined to its one assertion?** Yes.
- `git diff BASE..head -- SignInCellTests.cs` has two hunks:
  - `@@ -428 +428,3 @@`: removes only `Assert.Equal(HttpStatusCode.InternalServerError, …)` and adds three lines (OK, `text/html; charset=utf-8`, body == `PanelRoutes.SignInPrompt().Html`).
  - `@@ -803,0 +806,47 @@`: S25, after S24.
- S13's name, rows, arrangement and later lines (`:431-446`: Location null, the innermost `SuiteHostException` with its key, `Flow.Count` 0, `Entra.Requests` 0) are unchanged.

**Q6. Does `--button-post` reach only the register record?** Yes.
`src/Datasec.Suite.Lab/Commands/Oxpd1/Oxpd1Command.cs` uses `buttonPost` in four places only:
- the parse `:551-553`;
- `anyButton` `:636`;
- the register record's init `:665`;
- the unregister refusal `:673`.

A non-button write given it is refused by `:683-686` (Deviation 2).

The `catch (ArgumentException)` at `:667` cannot hide a constructor refusal of a different option. Parse already enforces, at least as strictly as the constructor (`src/Datasec.Suite.Adapters.Oxpd1/Oxpd1Writer.cs:306-329`):
- the non-empty id (`:516`);
- the title of 1 to 100 characters, not blank (`:525`);
- the target: https, absolute, ≤256 after normalisation, no `@` (`:791-795`);
- the position (`:541`).

The only throw left is the init's (`Oxpd1Writer.cs:352-356`), so the comment at `:660-662` is true.

L01 pins four rows. Mutant `mButtonPostDropped` turned rows `given` and `long` red.

**Q7. Are the mutants real?** Yes, all 8 (section 3).

**Q8. The hosted run.** Push run `47262898976`, attempt 1. Its check runs on the head are `linux`, `windows`, `rules` and `secret-scan`, each `completed success` (gh api). Read from the job logs:
- linux: `total: 4786` (2 lines), `skipped: 4`, `failed: 0`, `GUARD: clean (48 files)`, `(46 files; edition oxpd1)`;
- windows: `total: 4786` (2 lines), `skipped: 21`, `failed: 0`, `GUARD: clean (49 files)`, `(47 files; edition oxpd1)`;
- rules: `Ran 149 tests`, `UNIT-TEST FLOOR: ran 149, floor 149`, `RULES: clean (1099 files)`.

`s8-hosted3.out` last line: `HOSTED 88b195448c2293c2ba24d27eab3dd05f931d49e7: PASS`. Every number = PREDICTED (4770+16, 1097+2).

**Q9. The pull request's CodeQL: NOT READ, because none exists.** No pull request is open for the branch. The push run carries no `Analyze` check run (4 check runs only), so the `cs/user-controlled-bypass` question on the new `IsHttps`/`NotHttps` tests is still open. It is owed when Tuesday opens the pull request (Info I4).

## 2. The four DEVIATIONS (HANDOVER "Decisions a successor keeps")

1. **`mStartMissingBare` NEW `when (false)` -> `when (missing is null)` (ANSWER-1).**
   - Sound. A caught exception is never null, so the filter never matches and the missing-setting catch never fires. That is the same behaviour break the kit intended. It also compiles clean, where `when (false)` drew CS8359/CS0168/CS0162 (`s4-compile-first.out`; STATUS:88-93).
   - Tuesday ruled on it in ANSWER-1, so the change is inside the kit's own STOP rule.
   - The json lives outside the clone (`<lane>/gate`). The earlier json was quarantined, not deleted.
2. **`anyButton` gains `|| buttonPost is not null`** (`Oxpd1Command.cs:636`).
   - Sound and inside the owned path. It is not a FROZEN statement (D5 freezes the option, the usage text, the init and the unregister's list).
   - Without it, a non-button write given `--button-post` would be accepted and the value silently dropped. With it, the landed message "only a button write takes a --button- option" refuses it.
   - No cell pins it (Info I1).
3. **words.py over the ADDED lines and the message.**
   - Sound. The one whole-file hit is landed text at BASE (`src/Datasec.Suite.Lab/Commands/Oxpd1/README.md` line 312 at BASE, "…a comment or a processing instruction…", read by `git show BASE:… | sed -n 312p`), not a line of the lane.
   - The kit's Step 7 asks the words check over "the nine files and the message". Running over their added lines is the tool's own stated form.
   - `s7-words.log`: `WORDS: clean (10 files)`.
4. **Census: 7 hits of the usage prefix; SignInCellTests' new lines fully qualified.**
   - Sound. `git grep -n -F 'usage: oxpd1 write '` at head gives 7 rows, each an `Assert.Contains` of the prefix only (CaStore:255, TestService:212, TopLevelButton:226, Write:239/452/763/793). D5's usage change keeps them.
   - The full qualification keeps SignInCellTests to two hunks (Q5), which satisfies HOLDS "no landed cell changed but S13's one assertion".

The successor's further deviations (6 to 9) were read and are sound:
- `checks2.py` splits a needle that the landed Options+case pattern makes count 2;
- the run-1 logs were quarantined;
- the mutant run used `keep2`;
- `TIMEOUT=600`.

## 3. The mutants

**All 8 real** (DERIVED from the json and the head source, MEASURED from the logs):
- Each OLD occurs exactly once in the head blob (python count over `git show 88b19544:<path>`).
- Each NEW is one contiguous edit that changes product behaviour:
  - a route unmapped;
  - the HTTPS check removed;
  - the badge drawn;
  - the error kind;
  - the bare 400;
  - the filter never true;
  - the bare 429;
  - the format string dropped.

**Each red set matched the prediction** (run 2, `s5b-mutants.out` 14:38:33-14:48:19, rc 0, last line `MUTANTS: 8 of 8 MATCH, 8 of 8 undone equal`). Each FAIL block shows the predicted assertion:

| Mutant | Red cells | Failing assertion |
|---|---|---|
| mEntryGetUnmapped | E01, E05, plus E02 row /panel/entry | E01: OK vs MethodNotAllowed |
| mEntryGetPlainServed | E02 x2 | Forbidden vs OK |
| mPromptBadgeToo | E01 x2 | 0 vs 1 |
| mMicrosoftAsTryLater | E03 | body differs |
| mEntryFormBare | E04 notoken | text/html vs null |
| mStartMissingBare | S13 x4 | OK vs InternalServerError |
| mStartRateBare | S25 rate | text/html vs null |
| mButtonPostDropped | L01 given, long | as predicted |

Every red lies inside its suite's listed cells.

**Each was undone with a byte compare.** `mutants_c3.py:78-88` copies the kept file back and accepts it only when the bytes equal the kept copy AND the sha256 equals the one recorded before the edit. This is `cmp`'s test, run in-process.

I re-checked independently. Every kept `pre-*` file, in `keep` (run 1, 3 files) and in `keep2` (run 2, 8 files), is byte-equal to the committed blob at `88b19544`: 11 of 11 True. The committed hashes equal the `applied … <pre-hash> ->` hashes:
- ServerHost `3d058c77…`
- PanelRoutes `32f3ed3c…`
- SignInRoutes `478211e7…`
- Oxpd1Command `1c8f6741…`

**The first seat's stopped third mutant left NO trace in the commit.**
- Run 1 applied `mPromptBadgeToo` (`32f3ed3c… -> 40723245…`) and was interrupted (KeyboardInterrupt, rc 130). No `undone` line was printed, because the `finally` at `:135-136` calls `undo(quiet=True)`.
- The committed `PanelRoutes.cs` has sha256 `32f3ed3c…` (the pre-mutant hash).
- It holds `new SignInPromptView(false, false, true)` once and `new SignInPromptView(true, false, true)` 0 times.
- `keep/pre-mPromptBadgeToo/PanelRoutes.cs` is byte-equal to the committed blob.
- Two NEW strings have non-zero counts at head, and neither is a trace:
  - `mEntryGetPlainServed`'s NEW count of 1 is the substring of its own OLD.
  - `mMicrosoftAsTryLater`'s NEW `ErrorAsync(…503…, PanelError.TryLater)` count of 7 is landed 503-TryLater calls elsewhere in PanelRoutes.

## 4. The commit

- **One commit on BASE.** `rev-list --count BASE..head` = 1. Its parent is `1f21ed82abcc179ed5009cf50c1edea5c938d76f` (one parent).
- **Exactly the kit's 9 paths and letters.** `diff --name-status --no-renames BASE head` gives:
  - M: ServerHost.cs, PanelRoutes.cs, SignInRoutes.cs, the Server README.md, Oxpd1Command.cs, the Lab README.md, SignInCellTests.cs;
  - A: PanelEntryPageCellTests.cs, Oxpd1ButtonPostTests.cs.
  - In all: 9 rows, 7 M and 2 A; 372 insertions, 29 deletions.
- **Subject:** 295 characters (≤300), starting `OXPd server:`.
- **Body:** exactly `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`.
- **No seat, brief, card or ruling number in the message.** A regex for `B2nnn|X[12]nn|C-n|Sn`, run over the message split on `_`, found 0 hits (control `B2570` fired). A regex for person, seat-name, `card`, `ruling` and `Q-A` over the subject and body found 0 hits (control fired).
- **Identity is the repo's configured one.** Author and committer are both `kamil.kreiser@datasec.com.au`. That equals the `user.email` of the lane clone and of `<repo>` (`git config user.email`).

## 5. Context only: tokens and sign-in codes (the product owner, 2026-12-04 14:35:44)

Nothing in this diff stores, logs or exposes a token or a sign-in code.
- The new GET handlers and the missing-setting path render fixed pages, with no request value in them.
- The D3 refusals render `ErrorPage.Render(error, null)`, so the posted `token` of a refused entry form is not echoed. The landed entry already read it, and that is unchanged.
- No log line is added.
- The prompt page now starts nothing on a host without settings. No state, code or PKCE value is made.
- The lane starts no sign-in.

One fact for the owner's aim: the new lab option `--button-post` exists so that a button's record can make the device POST a macro-expanded string as its first request. The cell's synthetic value is `token=$AUTHUSER_OPAQUEAUTHNTOKEN$&device=$DEVICE_SERIAL_NUM$`. That is a format by which a device would send an authentication token to our entry. This lane does not use it, and kit B presses the button as registered, by GET.

## FINDINGS

- **Blocker:** none.
- **Major:** none.
- **Minor F1. A missing sign-in setting is now silent.** Location: `src/Datasec.Suite.Server/Oxpd1/SignInRoutes.cs:115-119`.
  - Before, the `SuiteHostException` reached `UseExceptionHandler` (`ServerHost.cs:178`). ASP.NET Core's exception-handler middleware logs an unhandled exception at Error (GENERAL KNOWLEDGE, UNMEASURED here). The host does not filter that category (`ServerHost.cs:78-82` filters Hosting.Diagnostics, DfaMatcher and Kestrel only).
  - So a misconfigured host wrote the message "Host composition refused: InvalidOptions, setting Suite:Entra:TenantId." That message holds the key only, never a value (`SuiteHostException.cs:52-55`).
  - Now the catch answers 200 with H1 and writes nothing. An operator loses the only signal naming the missing key.
  - Not a security regression. It is a visibility loss for the "make the Microsoft step live" card. Not run.
- **Minor F2. No cell pins the negative of the new catch's breadth.** Location: `SignInRoutes.cs:115`.
  - No cell pins that any exception other than the setting refusal still answers 500 or 503 at the prompt page.
  - No landed cell makes `flow.Start` throw anything but `SuiteHostException` or `Oxpd1SignInFull`, and there is no 500 assertion left in `SignInCellTests.cs` (`grep -n -i InternalServerError`: 0 in that file, control: `AgentRouteCellTests.cs:156`).
  - So a widened filter (`when (true)`) would survive every cell (DERIVED, not run). The source reading (Q3) shows the filter is narrow today.
- **Info I1. Deviation 2 is untested.** Location: `Oxpd1Command.cs:636`. No L01 row covers a non-button write given `--button-post`.
- **Info I2. S13's frozen name now misstates the answer.** Location: `tests/Datasec.Suite.Server.Tests/SignInCellTests.cs:421`. The name "…refuses_the_first_start_naming_its_key" no longer fits, because the first start now answers 200 with H1. The kit froze the name, so this is not the seat's fault.
- **Info I3. The catch also takes a malformed setting.** Location: `Composition/LibraryWiring.cs:184`, `:142`, `:154`, `:169`.
  - The catch takes a present but malformed setting (a non-GUID id, a bad authority) as well as a missing one. Both are `InvalidOptions`.
  - The README and summaries say "without its Microsoft sign-in settings". That is accurate in effect but narrower in words.
- **Info I4. CodeQL not read.** The pull request's CodeQL (`cs/user-controlled-bypass` on the new `NotHttps` uses, C-137's class) cannot be read: there is no pull request, and the branch push ran no Analyze job. It is owed at the pull request.
- **Info I5. A cosmetic reflow.** Location: `src/Datasec.Suite.Lab/Commands/Oxpd1/README.md:89`. The reflow leaves a short line, "`https` address of at most", before the landed line 90. Within the 120 rule.
- **Info I6. The C-227 check passed.** Lines 6 and 7 of the words file were sliced between the quotes by program, and each is byte-equal to C-227's quoted line:
  - 113 bytes and 235 bytes;
  - one `.  ` in each;
  - control: a one-byte change differs.

  The entry was added after C-226 at `CLARIFICATIONS.md:2968`. The added tail is ASCII, 1272 bytes. There are 227 headings. The reading is introduced once by "Tuesday's reading, nothing wider." and quotes nothing else as his words.
- **Info I7. Process note (mine, not the lane's).** One shell redirect of mine wrote a copy of the commit message (354 bytes, no secret) to `/tmp/claude-501/x`, outside my write area, at 15:09. It was moved (not deleted) to `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s377/d2576/stray-commit-message-copy.txt`.

## FOUND / TESTED / HOW

**FOUND:**
- 0 Blocker, 0 Major, 2 Minor (F1 the silent missing setting; F2 the unpinned negative of the catch), 7 Info.
- Every G1 question was answered yes or safe, except the pull request's CodeQL, which cannot be read yet.

**TESTED (read or measured by me):**
- origin main, branch ref, compare, pull requests and check runs (gh api -X GET);
- the 9-file diff, commit metadata, parent and count (git, in my own clone);
- the mutant OLD/NEW counts at head and the kept-file equality, 11 of 11 (python);
- the run 1 and run 2 `MUTANT` lines and the FAIL blocks of the 8 `mt-*.log`;
- the hosted job-log numbers;
- C-227's byte equality (python);
- the reachability of `SuiteHostException` from `flow.Start` (grep and source reading);
- the Lab parser against the record constructor's refusals (source reading).

**NOT TESTED:**
- no build or test run of my own (no finding needed a run);
- F1's logging claim (GENERAL KNOWLEDGE);
- F2's surviving `when (true)` mutant (DERIVED);
- CodeQL (no pull request);
- any device behaviour (outside the frame).

**HOW:** read-only `git -C … --no-optional-locks` in a fresh clone under `s377/d2576`; `gh api -X GET` under OXPd's `GH_CONFIG_DIR`; `/usr/bin/grep -i` with controls; and `python3 -I`. There was no az, device, mail, board or Jira call, and no write except this file and the moved stray noted in I7.

GATE B2576-X236: GO WITH FINDINGS
