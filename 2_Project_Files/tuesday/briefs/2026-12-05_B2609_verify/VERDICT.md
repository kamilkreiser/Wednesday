# VERDICT B2609: G1 gate of X254 (Universal Print library: printer id refusal and the token holder's test seam; kit B2605B), round 1 of 2

Reviewer: read-only, Opus 5.5 (second run of this gate; the first run died with its parent session before writing here).
Clocks by `date`: start 03:53:48 AEDT, last GET 03:55:08 AEDT, written 03:56 AEDT 2026-12-05.
Head `3b8c0d149d3da6d0625ef931f93fe92db7f53395` on `b2605b/x254-up-library-printer-id-and-seam` (pull request 179, open, not
merged, `mergeable` true, `mergeable_state` `clean` at 03:55:00); one parent `e5faf6b545c7094df66a2e5995013003da4c9124` =
`commits/main` at 03:55:00. GH_CONFIG_DIR confirmed by `ls -d` only (no file in it read).
**The copy folder:** `fleet/state/s394/d2609/{head,main}` was unpacked by the dead first run. Before relying on it I checked it:
for each of the five changed paths, the sha256 of the copy equals `git show <sha>:<path>` in the lane clone (read verbs only) at
both `3b8c0d14` and `e5faf6b5`, and all ten equal the kit's THE FILES BASE and AFTER columns. `diff -rq main head` lists exactly
those five paths. `git diff --numstat e5faf6b5 3b8c0d14`: +4/-1, +26/-5, +13/-3, +48/-0, +45/-1 (136 added, 10 removed). The
first run's `VERDICT.draft.md` in that folder was not used as evidence: every claim below I re-checked myself in this run.
Read whole: the commission, B2603's Limits, the B2599 form, kit B2605B with its Stamp (S1 to S8), STATUS (187 lines), the diff
(`d2609/head.diff`), `CloudDeviceTokenHolder.cs` at head (406 lines). Also read: `IppRequestBuilder.cs` at head lines 36 to 140
and 155 to 307, `IppJobStatusUpdate.cs:1` to `:18`.

## Answers

1. **No. D2 makes no production path store, log, relay or clear a token differently.**
   - The only code change in the holder is inside the seam's `catch` (`CloudDeviceTokenHolder.cs:310` to `:324`). That catch is
     reached only when `AfterArrivalCheck?.Invoke(answer)` (`:308`) throws. When the seam is null, `?.Invoke` does nothing and
     cannot throw, so outside the tests the catch cannot run and the new lock and check are never reached.
   - **Every assignment and read of the seam** in the whole head tree (`/usr/bin/grep -rn -F AfterArrivalCheck`): the
     declaration at `:55` (`internal`) and the read at `:308`; it is written only in `tests/.../CloudDeviceTokenHolderTests.cs`
     at `:495`, `:506`, `:524`, `:529`, `:545`, `:559`, `:604` and `:618` (T15, T16, T18). There are no other hits under `src/`
     (positive control: `CopyOf` gives 4 lines under `src/`). The library's only `InternalsVisibleTo` is
     `Datasec.Suite.UniversalPrint.Tests` (`Datasec.Suite.UniversalPrint.csproj:6`). No other `src/` file contains the seam's
     name, so no code in `src/` can reach it by name through reflection.
   - The holder is named only in `src/Datasec.Suite.UniversalPrint/Registration/` (4 files plus README) and in 4 test files.
     The three projects that reference the library (Lab, Jobs, AdminApi; by `grep -rl Datasec.Suite.UniversalPrint.csproj`)
     do not name the holder or the builder.
   - The 136 added lines contain no `log`, `Console`, `Trace`, `Debug.`, `ToString` or `Buffer` (0 hits). The 3 `AsSpan` hits
     are T18's `Expect.Same` comparisons against the fake issuer's synthetic bytes (`added.txt:107`, `:121`, `:134`). D1, D3 and
     D4 do not touch a token. The token-custody card is not affected: this is not a Blocker.
2. **No: the conditional dispose cannot leave an answer that is neither held nor disposed.** (Read from source, not run.)
   - The check runs under `entry.Sync` (`:314` to `:320`). If `answer` is not `entry.Held` at that moment, it is disposed there.
     It cannot become held afterwards. `Held` is written only under `entry.Sync`, by three things: `Finish` with a non-null
     answer (`:364`), `Invalidate` (`:169`) and `Retire` (`:227`). This flight calls `Finish(..., null)` (`:322`). Only one
     flight runs per entry at a time (`:103` to `:107`), and only that flight's own `Finish` (`:333`) or `Retire` (`:229`) clears it.
   - If `answer` IS `entry.Held` at the check, it is kept. Three things can happen between the lock's release and `Finish`:
     `Invalidate` disposes it before dropping it (`:168`); `Remove`/`Dispose` reach `Retire`, which disposes it (`:226`); and a
     `Finish` that replaces it disposes the old one (`:363`). Every path that stops holding an object also disposes it, so the
     kept object always ends up either held or disposed. `Finish(..., null)` takes no answer, so it neither holds the object
     again nor disposes it.
   - If `Retire` runs first: it clears `Flight` and sets the outcome to `Removed`/`Disposed`. The later `Finish` finds a
     different flight (`:333`), so its `TrySetResult` does nothing, and it holds nothing.
   - Re-entry: a seam that calls `Invalidate` and then throws leaves `Held` null, so the catch disposes an object that is
     already zeroed. `CloudDeviceToken.Dispose` is idempotent (kit FACT 2, `CloudDeviceToken.cs:60` to `:64`, RELAYED).
   - Lock order: the catch takes only `entry.Sync` and releases it before `Finish` takes it again. `_sync` is never taken while
     `entry.Sync` is held on this path, so it cannot deadlock.
   - Not changed by this lane: the same token object answered for two registrations (I4).
3. **No accepted printer id changes an address's path, query or fragment, and the refusal covers all five builders.**
   - `CheckPrinterId` (`IppRequestBuilder.cs:268` to `:275`) first rejects null or white space (unchanged), then rejects `.` and
     `..` on their own, then accepts only the characters `A-Z a-z 0-9 - . _ ~` (`:277` to `:278`). Accepted ids therefore cannot
     contain `/`, `?`, `#`, `%`, `@`, `:`, a space or any non-ASCII character. So an accepted id cannot add a path segment,
     start a query or fragment, or carry a percent-escape. `.` and `..` were the only dot-segments, and both are refused.
     (RFC 3986's unreserved set and its dot-segments: GENERAL KNOWLEDGE, not measured.)
   - The three places that join an id are `:57` (printer-uri), `:281` (`JobUri`) and `:302` (output-device-uuid). The check is
     called at `GetJobs` `:49`, `AcknowledgeJob` `:81` and `CheckJobTarget` `:257`; `CheckJobTarget` is called first by
     `FetchJob` (`:106`), `FetchDocument` (`:126`) and `UpdateJobStatus` (`:154`). So every builder checks the id before any
     join. `PrintUri` takes no printer id, and no other library file joins `printerId` (grep: 0). This matches Q-B2 as stamped:
     refuse, never escape.
4. **No landed caller or fixture now refuses an id.** `IppRequestBuilder` is named only in its own file,
   `InfraRequestTests.cs` and `IppRequestBuilderTests.cs` (grep over `src/`, `tests/`, `build/`). None of the five builders is
   called anywhere under `src/` (control: `IppRequestBuilder.PrintUri` 9 hits). The ids the tests pass all fall inside the
   allowed set:
   - `WireFixtures.PrinterId` `00000000-0000-4000-8000-000000000001` (`WireFixtures.cs:12`);
   - `"p1"` (`IppRequestBuilderTests.cs:101`);
   - U22's three accepted rows.
   The other ids still fail on the white-space test that runs first. They are `" "` (`IppRequestBuilderTests.cs:164`,
   `InfraRequestTests.cs:238`) and `string.Empty` (`IppRequestBuilderTests.cs:168`). That gives the same `ArgumentException`
   the cells assert with `ThrowsAny`. Measured by the seat (RELAYED from STATUS and its logs):
   - Universal Print executable locally: `Total: 536, Failed: 0` (s5-uprint, s5-uprint2);
   - whole solution locally: `total: 4921, failed: 0`, twice;
   - hosted run, both legs: `total: 4921`, `failed: 0`.
5. **The summaries say what the code does. Two other sentences of the library now pull against the new reason summary (m1).**
   - The class summary (`:30` to `:33`) and `CheckPrinterId`'s summary (`:264` to `:266`) state the rule as coded.
   - The seam summary (`CloudDeviceTokenHolder.cs:48` to `:54`) matches `:314` to `:322`. The kept catch comment at `:312`
     ("the answer is never held") is loose when the answer is the object already held (I1).
   - `IppJobPassword.Value` (D3): `Value => _value` returns a view of the private array, as its summary says.
   - The `UpdateJobStatus` summary (`:142` to `:144`) matches `IsReason` (`:292` to `:293`) and `IppJobPassword.IsKeyword`
     (leading a to z, at most 255).
   - **But two older sentences still call a reason a keyword:** `IppJobStatusUpdate.cs:9` ("The state reasons, each a
     keyword") and the refusal text at `IppRequestBuilder.cs:168` ("a reason of the update is not a keyword"). `IsReason`
     accepts `0abc`, `-` and `_`, which are not keywords by the rule the new summary names. The new summary says a reason "is
     not held to the keyword rule", so these two sentences now disagree with it. This is the same pattern as gate B2598's M1.
   - `Registration/README.md:113` to `:117` (an answer that is the very held object is refused, and that object is kept)
     agrees with the seam's new rule. No README sentence names the seam (grep `seam` in the library: only the holder and
     `RegistrationKeys.cs:37`, which is a different seam).
6. **The mutants are real.** My copy of `mutants_x254.json` has sha256 `7f8310f4...`, equal to the lane's copy and to THE TOOLS.
   I re-made all eight in Python over my head copy (`python3 -I -B`, script in my scratchpad):
   - each OLD occurs exactly once at head and 0 times at `e5faf6b5`, and each row is ONE replacement;
   - all 8 post-mutation sha256 equal the `applied ... ->` hashes in `s5-mutants.txt`.
   The reds in each `mt-*.log` match the expected cell exactly, each run with `Total: 536`:

   | Mutant | Reds in its log |
   |---|---|
   | mPrinterIdAnyText | 6: the six character rows |
   | mDotSegmentsPass | 2: `.` and `..` |
   | mSlashPasses | 1: `a/b` |
   | mGetJobsUnchecked, mAcknowledgeUnchecked, mJobTargetUnchecked | 8 each: all refused rows |
   | mSeamDisposesHeld | T18 only ("the bytes differ") |
   | mSeamKeepsEveryAnswer | T16 only ("T16: the answer handed to the seam that threw is not disposed", `:557`) |

   No red appears outside the expected cells. Each row is `undone equal True`, and the last line is
   `MUTANTS: 8 of 8 MATCH, 8 of 8 undone equal`.
   - Compile pass (`s4-compile-pass.txt`): 8 builds, rc 0, 0 warnings, each undone `equal True`, ending `COMPILE PASS`.
   - RP-A (`rpa-uprint.log`): `Total: 536, Failed: 9`. The reds are exactly U22's 8 refused rows plus T18. No accepted U22 row
     is red.
   - `gate.log` clocks run in order from 03:20:13; every lock was "taken after 0 waits".
7. **Hosted run and check-runs:** see CHECKS.

**Pull request 179's title and body against the diff:**
- The title is the commit subject, and each of its three clauses is true (D1; D2; D3 and D4).
- Each of the three body bullets is true.
- The five per-file `+/-` lines in the body equal `git diff --numstat`, and also the PR's own `additions` 136, `deletions` 10,
  `changed_files` 5, `commits` 1.
- "HOSTED 3b8c0d14...: PASS (seat STATUS)" equals the last line of `s8-hosted3.out`.
- Nothing in the title or body claims something the diff does not do. What the body leaves out is in I5.

**The commit:** one parent `e5faf6b5`, 5 paths all `M`. Author and committer are `Kam Kreiser <kamil.kreiser@datasec.com.au>`
(the configured identity). The message is the subject plus the Co-Authored-By line, with 0 non-ASCII bytes. The 136 added
lines have 0 bytes above 0x7F and 0 B-number, seat id, person or `oxpd2` hits (positive control fires on `B2609 X254 kam`).

## CHECKS

GETs at 03:55:08 AEDT, `commits/3b8c0d14.../check-runs`: `total_count` 12, every one `completed` and `success`.
- **Push run `47378356595`** (`ci`, attempt 1, success): linux, windows, rules, secret-scan. Its numbers, RELAYED from the
  seat's `hosted3.py` run (`s8-hosted3.out`, which ends `HOSTED 3b8c0d14...: PASS`):
  - linux and windows: `total: 4921`, `failed: 0`;
  - rules: `RULES: clean (1113 files)`;
  - guards: 48 / 49.
- **Pull-request run `47379844886`** (`ci`, attempt 1, success): linux, windows, rules, secret-scan.
- **CodeQL:** the `CodeQL` check-run is success, titled "No new alerts in code changed by this pull request". `Analyze
  (actions)`, `Analyze (python)` and `Analyze (csharp)` are all success. The run `PR #179` (`dynamic`) is success.
- Open code-scanning alerts: 0 at `refs/pull/179/merge`, and 0 at `refs/heads/main`.

CHECKS: all green at 2026-12-05 03:55:08 AEDT.

## Findings

| # | Grade | Where | Evidence | Disposition |
|---|---|---|---|---|
| m1 | Minor | `src/Datasec.Suite.UniversalPrint/Ipp/IppJobStatusUpdate.cs:9`; `src/Datasec.Suite.UniversalPrint/Ipp/IppRequestBuilder.cs:168` | The new `UpdateJobStatus` summary (`IppRequestBuilder.cs:142` to `:144`) says a reason "is not held to the keyword rule". The record's parameter text still says "The state reasons, each a keyword", and the refusal text still says "a reason of the update is not a keyword". `IsReason` (`:292` to `:293`) accepts `0abc`, `-`, `_`, which are not keywords. So two library sentences now disagree with the summary this lane added (gate B2598's M1 lesson). Text only, not on a security surface. | Owed to a follow-up or records pass: in both places, name the character rule (for example "each one or more of a to z, 0 to 9, hyphen, underscore and dot") instead of "keyword". `IppJobStatusUpdate.cs` is outside this lane's five paths. Not a fix round. |
| I1 | Info | `CloudDeviceTokenHolder.cs:312` | The kept comment "the answer is never held" sits beside `:313`. When the answer is the object already held, it IS held, by an earlier call. Read it as "not held by this call". | No action, or reword in the follow-up. |
| I2 | Info | `IppRequestBuilder.cs:264` to `:266` | "such an id would change the address" is broader than strictly true: a space or `é` makes an address that is not encoded, rather than moving its path, query or fragment. The rule itself is right. | No action. |
| I3 | Info | `IppRequestBuilder.cs:277` to `:278`; mutant set | These are accepted: `...`, `~`, `-` on its own, and any length (Stamp S1 names the length). They are not dot-segments (GENERAL KNOWLEDGE). How a real print service treats them, and whether real ids always pass, is UNMEASURED (OUTSIDE THE FRAME (iii)). `mJobTargetUnchecked` proves the shared `CheckJobTarget` through Fetch-Job, the first builder to reach it. Fetch-Document and Update-Job-Status get the same check by calling that one method (`:126`, `:154`), not by a mutant of their own. U22 asserts the refusal for all five on every refused row. | Recorded. |
| I4 | Info | `CloudDeviceTokenHolder.cs:316` | The catch compares the answer only with its own entry's `Held`. If one token object were answered for two registrations, it would be disposed here while the other entry still holds it, exactly as at BASE and as `Registration/README.md` names under Limits. The lock window has no mutant (it cannot be tested deterministically). | Recorded. |
| I5 | Info | `pulls/179` body | The commission says the body holds a GitHub compare; it holds none. "two summaries" in its first line counts only D3 and D4: D1a, D1e and D2a also change summaries, and the bullets name those. Nothing in it is false. | No action. |
| I6 | Info | `s4-compile-pass.txt`, `mb-*.log` | The mutant builds took 1 to 2 s ("Time Elapsed 00:00:01.22"). The row-specific reds (for example, mSlashPasses reds only `a/b`) show that each mutant was really compiled in. | Recorded. |
| I7 | Info | STATUS DEVIATIONS 1 | A stray `cd /dev/null` (it failed and changed nothing). Process only. | Recorded. |

Counts: Blocker 0, Major 0, Minor 1, Info 7.

## FOUND / TESTED / HOW

- **FOUND:**
  - One commit on `e5faf6b5` that only modifies five paths; each file is byte-equal to the kit.
  - The seam cannot be reached from `src/`, and the changed catch affects no production path. Nothing stores, logs, relays or
    clears a token differently.
  - The conditional dispose leaves no answer both un-held and undisposed.
  - The printer-id rule is a strict set of unreserved characters, checked before any join in all five builders.
  - No landed caller or fixture is refused.
  - The mutants are real and one edit each; RP-A shows exactly the 9 predicted reds.
  - PR 179's text is true; all 12 check-runs and CodeQL are green.
  - One Minor: text drift, owed to a follow-up and not a fix round.
- **TESTED (read-only):**
  - Documents: the commission; B2603's Limits; the B2599 form (for its form only); kit B2605B whole with its Stamp; STATUS whole.
  - Code: the diff whole; `CloudDeviceTokenHolder.cs` whole at head; `IppRequestBuilder.cs` (lines above); `IppJobStatusUpdate.cs:1` to `:18`.
  - Library greps: `Registration/README.md` lines found by grep; seam, printer id, keyword and `InternalsVisibleTo` greps over the head tree.
  - Lane logs: `s5-mutants.txt`, `s4-compile-pass.txt`, all 8 `mt-` logs (reds and `Total` lines), `mb-mSeamDisposesHeld.log`,
    `rpa-uprint.log` and `.load`, `gate.log` (to 03:31), the tail of `s8-hosted3.out`.
  - Git and GitHub: commit metadata and numstat in the lane clone (read verbs); GETs of `pulls/179`, `commits/main`,
    check-runs, actions runs by head_sha, code-scanning alerts, and the CodeQL check-run's output.
- **NOT TESTED:**
  - No build, test or mutant run of my own (no dotnet).
  - The hosted and PR job logs themselves: conclusions only, with the push run's numbers RELAYED from `s8-hosted3.out`.
  - The publish and guard logs beyond STATUS.
  - `IppRequestBuilder.cs:141` to `:154` and `:177` to `:239` were read only through grep lines.
- **HOW:**
  - Tools: `gh api -X GET` under OXPd's GH_CONFIG_DIR; `git -C <clone> --no-optional-locks` show/diff/log/cat-file;
    `diff -rq`, `cat -n`, `sed -n`, `/usr/bin/grep` with positive controls, `shasum -a 256`; `python3 -I -B` only over copies.
  - Writes: nothing in any project and no credential file opened. My only writes were this file and scratch files under the
    session scratchpad.

GATE B2609-X254: GO WITH FINDINGS
