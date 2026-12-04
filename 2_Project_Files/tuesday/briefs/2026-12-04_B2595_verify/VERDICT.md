# VERDICT B2595: G2 gate of X245 (the Lab: owed 153, 155 lab half, 156, 157, 294, 298, the guard half of 292; guard 30 s -> 120 s), round 1 of 2

Reviewer: read-only, Opus 5.5. Clocks by `date`: start 22:43:32 AEDT, last read 22:50:06 AEDT 2026-12-04.
Head `f097886eb1f2e506980b60605e01d279e74aaaed` on `b2592a/x245-lab-owed-and-guard` (pull request 172, open, `mergeable`
true, `mergeable_state` `blocked` at 22:46:56 while its checks ran; `clean` at 22:50:06); BASE `f5cb3f899304f749adeaa15e7904663bbd000013`; new main
`c69b8f110e9553fba45bd7fc2bed85f4206295e5` (`gh api -X GET commits/main` at about 22:44 = `c69b8f11`). GH_CONFIG_DIR confirmed
by `ls -d` only (no file in it read). The three tarballs unpacked under `fleet/state/s388/d2595/{base,head,main}`; `diff -ru`
over them is the diff read below (`head.diff` 353 lines, `main.diff` 177 lines).

## Main moved under this lane (Tuesday's three asks)

- **(a) No path in common.** `diff -rq base head`: exactly the 11 lane paths. `diff -rq base main`: 6 paths
  (`src/Datasec.Suite.Onboarding/Oxpd1CredentialedOnboarding.cs`, `src/Datasec.Suite.UniversalPrint/Ipp/IppRequestBuilder.cs`,
  `.../Registration/CloudDeviceTokenHolder.cs`, `tests/Datasec.Suite.UniversalPrint.Tests/InfraRequestTests.cs`,
  `.../Registration/CloudDeviceTokenHolderTests.cs`, `.../Registration/RegistrationSupport.cs`). Intersection 0.
- **(b) No Lab file calls a changed API.** `/usr/bin/grep -rl -i -E 'IppRequestBuilder|CloudDeviceTokenHolder|Oxpd1CredentialedOnboarding'`
  over `main/src/Datasec.Suite.Lab` and `main/tests/Datasec.Suite.Lab.Tests`: rc 1 (control over `main/src`: rc 0);
  `PrintUri` (the one changed `IppRequestBuilder` member) over the Lab: rc 1 (control over UniversalPrint: rc 0). The Lab
  references the library (`Datasec.Suite.Lab.csproj:14`) and uses its IPP types (`Device/DeviceChannel.cs:146`
  `IppAttribute`/`IppValue`), none of which PR 171 touched.
- **(c) Nothing on the STOP list.** The 6 main paths matched against the kit's SHARED FILES AND MAIN list (Lab src/tests,
  `Oxpd1Soap.cs`, `DenyListData.cs`, slnx, `Directory.*`, `NuGet.config`, `global.json`, any csproj or lock file, `.github/`,
  `build/`): 0 hits (control: `^src/Datasec.Suite.UniversalPrint/` 2 hits).
- **The re-run is real:** PR 172's `merge_commit_sha` `01384ae797c55f0a9cbf5988de34bdc244eebfda` has parents
  `[c69b8f11, f097886e]` (GET); `ci.yml:8` runs on `pull_request` and its checkouts (`:33`, `:98`, `:131`, `:248`) give no
  `ref:`, so they check out the merge ref (actions/checkout's default for that event; DERIVED, the job log's checkout line not read).

## PR 172 checks (read by GET at 22:50:06 AEDT, after waiting for completion)

`commits/f097886e.../check-runs`: 12 rows, **all `completed success`**. The pull request run on the merge `01384ae7`
(suite 127986068889, run `47327689876` event `pull_request`): linux, windows, rules, secret-scan success; the dynamic CodeQL
run (suite 127986057395): Analyze (actions), (python), (csharp) success; `CodeQL` (github-advanced-security) success, "No new
alerts in code changed by this pull request". The push run on the head (suite 127981908501, run `47326132449`): linux, rules,
windows, secret-scan success. `xcode-cloud` suite 127981903714 `queued` (no check-run; not a job of this repo's ci.yml).
`pulls/172` at 22:50:06: `mergeable_state` `clean`, head `f097886e`. The re-run on the new main is green:
**CHECKS: 12 of 12 success at Fri 4 Dec 2026 22:50:06 AEDT.**

## Answers to the seven questions

1. **No host of `read`, `write` or `echo` reaches `Uri.CheckHostName` or `UriBuilder` without the ASCII test.** The four
   checks now read `HostWord` (`Oxpd1Command.cs:41`, `:421`; `Oxpd1EchoVerb.cs:49`, `:129`), and `HostWord`
   (`Oxpd1Command.cs:20`) tests `c is >= '!' and <= '~'` over every UTF-16 unit BEFORE `CheckHostName` (`&&` short-circuits,
   so a lone surrogate never reaches it). The only `UriBuilder` of the echo parser is `CallbackAddress` (`:258`), reached at
   `:230` only with a `callbackHost` assigned at `:135`, after the `:129` check. The device host reaches the connection only
   through the returned options, after `:41`/`:421`/`:49`. The other `CheckHostName`/`UriBuilder` sites of the Lab
   (`Commands/Probe/ProbeCommand.cs:30`, `Commands/Print/PrintCommand.cs:18`, `:34`, `LabFiles.cs:535` undo-owed,
   `LabCertificate.cs:85`, `Device/PlannedCall.cs:12`, `DeviceChannel.cs:146`) are the kit's OUTSIDE THE FRAME (iv) / Q-A4: I1.
   **Can the echo parser still throw on a host?** Not for the four shapes: E13's lone-surrogate row asserts `Record.Exception`
   null and was red at BASE with exactly `UriFormatException: Invalid URI: The hostname could not be parsed.` (RP-A,
   and `mt-mCallbackHostUnchecked.log:25-28`). For every printable-ASCII host that .NET reads as Dns/IPv4 the builder uses
   the same .NET host grammar, so a throw is DERIVED not to occur; `CallbackAddress` still has no catch, so this is not
   proved over all inputs (I2).
2. **S17 pins the 40-link bound on both systems.** `root = RunFolderRule.RealPath(folder, 0)`
   (`Oxpd1TestServiceTests.cs:507`) resolves the temp folder's own links in a SEPARATE call; the asserted call
   (`:515`) starts a fresh count at 0 from that already-real `root`, so only the chain's links are counted on macOS
   (`/var` -> `/private/var`) and Linux alike. At source (`LabFiles.cs:179`, `:182`): chain 40 follows l1..l40 (links 1..40),
   meets `real` with the budget spent, `real` is not a link -> `root/real/run`; chain 41 meets `l41` with `links == 40`, its
   text is not read, `Directory.Exists` follows it -> `root/l41/run`. The mutant logs show the macOS form
   (`mt-mLinkBoundRaised.log:7-8`: Expected `/private/var/folders/.../l41/run`, Actual `.../real/run`). Linux: hosted linux
   `total: 4875`, `failed: 0` on the push run (lane `logs/hosted/job-linux.log`), so both S17 rows ran green there; `/tmp`'s
   link state there is UNMEASURED but irrelevant by the separate resolve. Windows returns at once (`:500`-`:503`), as S14/S16.
3. **V17's new rows change nothing its landed rows assert.** The diff adds 3 `InlineData` rows (`Oxpd1WriteTests.cs:681`-`:683`)
   and 3 switch arms keyed on the 3 new shape strings (`:697`, `:708`, `:709`); no landed row, arm, or assertion line changed
   (`head.diff`: the V17 hunks hold `+` lines only). The `switch` keys are exact strings, so no landed shape reaches a new arm.
   The masked row is `written: true` beside the landed `true` rows (`:678`-`:680`), so the method name's "writes nothing" is
   already the landed mixed form.
4. **The 120 s guard hides no hang the 30 s guard caught: no cell waits on the guard by design.** At source: V04's time-out
   row holds the stub 25 s (`Oxpd1WriteTests.cs:141`) but the run's own bound is the file's 10 s `--timeout-seconds`
   (comment `:145`-`:146`; the stub ends on `RequestAborted`, `Oxpd1Stub.cs:276`); R07's silent printer
   (`PrintStub.cs:111`, `Task.Delay(Timeout.Infinite, context.RequestAborted)`) is ended by the print command's 10 s
   (`PrintTests.cs:22`, `:125`-`:127`); no Lab test asserts an `OperationCanceledException`/`TaskCanceledException`
   (`grep -rn -i` over `T/`: the only hit is `HygieneTests.cs:31`, which RE-THROWS a cancellation). A real hang now fails at
   120 s instead of 30 s: still red, and CI's `--long-running 60` diagnostic (`ci.yml:49`) still names a cell at 60 s (I3).
   RP-G proves the change: `rpg-a-run.log` 30 s guard, `TaskCanceledException` at `StubDevice.cs(120,0)` (the planted line),
   `Total: 1, Failed: 1, Time: 30.082s`; `rpg-b-run.log` 120 s guard `Total: 1, Failed: 0, Time: 35.396s`.
5. **The mutants are real.** `s5-mutants.txt`: each of the 9 rows `applied: <file> sha256 <before> -> <mutant>`, each
   `undone equal True`, last line `MUTANTS: 9 of 9 MATCH, 9 of 9 undone equal`. The `<before>` hashes (`094063d8...`
   LabFiles.cs, `566e3990...` Oxpd1Command.cs, `59d55f11...` Oxpd1EchoVerb.cs) equal `shasum` of the head tarball's files,
   so the mutants were applied to the committed bytes and the committed bytes are the undone state. For each row
   `gate.log` shows `mb-<name>` lock taken, then `mt-<name>` lock taken, in order (22:13:01/22:15:03 ... 22:25:30/22:25:32),
   file mtimes agree (mb before mt, every pair); each `mb-` log is a Release build of the test project (`Build succeeded`,
   `0 Warning(s)`, `0 Error(s)`, the Lab and Lab.Tests dlls written); each `mt-` log is an xunit run `Total: 380` with
   exactly the expected `[FAIL]` lines: the three `mLink*` S17 `(chain: 41)` only; `mXmlSpaceAnyWhite` the two no-break V17
   rows; `mHostAsciiDropped` 11 (V20's six refused rows, E14, E13's four refused rows); `mRead/mWrite/mEchoHostUnchecked`
   V20's two refused rows of their own verb; `mCallbackHostUnchecked` 5 (E14 + E13's four). The failure texts can only
   come from the mutant (`Expected .../l41/run Actual .../real/run`; `UriFormatException` thrown in E13). RP-A
   (`rpa-lab.log`, BASE's three `L` files): 11 reds = exactly E13 x4, E14, V20 x6; S17 and V17 green. After the run:
   `s5-lab2` `Total: 380, Failed: 0`; my own check of the lane clone: `status --porcelain` 0 lines, HEAD `f097886e`.
   One build-log pair is byte-identical (`cp-mXmlSpaceAnyWhite.log` = `rpa-build.log`, sha256 `7ec7496a...`): an MSBuild
   log holds no file content, so a build log alone proves nothing per mutant; the `mt-` reds are the proof (I4).
6. **The seat's note 5 is the right reading, and the hit is landed text.** `words.py`'s own docstring (line 2): "over a text
   that goes into the repository (a commit message, the added lines of a diff)", and check (10) of Step 7 is itself over the
   added lines. Run in my copy (sha256 `6f932dc5...cdeb`, = THE TOOLS; `--control` `CONTROL FIRED: 13 of 13`): BASE README
   `WORDS: 1 hits` (class "decided, ruled, approved, instructed" 1); head README the same 1 hit; the README's added lines
   alone `WORDS: clean (1 files)`; all 152 added lines + the commit message `WORDS: clean (2 files)`. The hit is
   `README.md:320` at head = `:316` at BASE, byte-equal ("...a comment or a processing instruction..."), which D3 forbids
   the lane to change.
7. **The commit is as required.** GET `commits/f097886e`: one parent `f5cb3f89`; 11 files, all `modified` (+152 -13), exactly
   THE OWNED PATHS; author and committer `kamil.kreiser@datasec.com.au`, equal to `git config --get user.email` in the lane
   clone and in `<repo>` (read only); subject `Lab oxpd1: ...` (251 characters), body the one Co-Authored-By line; `words.py`
   over the message 0 in every class (no B-number, seat, card, ruling, person), 0 bytes outside printable ASCII.
   **Token:** `grep -n -i -E 'token|password|secret|credential|bearer'` over the 152 added lines: 10 hits, every one a README
   word naming the deny-list stems, a summary's "SYNTHETIC" password sentence, a `CancellationToken`, the landed synthetic
   `Oxpd1ReadTests.Credentials(GuestLine())` helper (as E10), or the element NAME `networkCredentials` in V17's synthetic
   shape. No added line reads, stores, logs or relays a token; the product change is a pure character test. The pull
   request body's line "No token is read, stored, logged or relayed by this change" is true. Secret scans: the seat's
   gitleaks `no leaks found`; hosted `secret-scan` success on the push run and the pull request run.

**PR 172 title and body against the diff:** every claim holds (11 files, +152 -13, the per-file counts equal
`commits/f097886e` files; "red first, green, 9 mutants each red on its own cell, the whole solution, a hosted run (PASS)" equals
STATUS and the lane logs). "(ahead 1, behind 0)" is stated against `f5cb3f89`, and the next paragraph says main moved to
`c69b8f11`: true as worded (I5).

## Findings

| # | Grade | Where | Evidence | Disposition |
|---|---|---|---|---|
| I1 | Info | `src/Datasec.Suite.Lab/Commands/Print/PrintCommand.cs:34`, `:18`; `Commands/Probe/ProbeCommand.cs:30`; `Commands/Oxpd1/LabFiles.cs:535` | These hosts still meet `CheckHostName` (and `UriBuilder` for print) without the ASCII test. Named by the kit (OUTSIDE THE FRAME iv, Q-A4) and by STATUS. | No action in this lane; a later Lab round if wanted. |
| I2 | Info | `src/Datasec.Suite.Lab/Commands/Oxpd1/Oxpd1EchoVerb.cs:230`, `:258` | The length check still builds the callback address with no catch. No-throw is proved for the six E13 shapes and DERIVED for any printable-ASCII host .NET reads as Dns/IPv4 (same host grammar), not measured over all inputs. | No action. |
| I3 | Info | `tests/Datasec.Suite.Lab.Tests/ProbeTests.cs:13` | A genuine hang in a Lab cell now ends at 120 s, not 30 s (slower red, not hidden); `ci.yml:49` `--long-running 60` still reports it at 60 s and `bound=480` (`:46`) still caps the step. | Accepted by Q-A1. |
| I4 | Info | lane `logs/cp-mXmlSpaceAnyWhite.log`, `logs/rpa-build.log` | Byte-identical build logs (`7ec7496a...`): MSBuild output carries no source, so build logs cannot tell mutants apart; the per-mutant proof is the `mt-` logs' distinct reds and `s5-mutants.txt`'s per-row sha256. | No action. |
| I5 | Info | PR 172 body, BLUF | "(ahead 1, behind 0)" is against `f5cb3f89`; against today's base `c69b8f11` the branch is 1 behind. The body says so in its next section. Squash landing is unaffected. | No action. |
| I6 | Info | STATUS DEVIATIONS 3 and 4 | (3) the seat truncated `Oxpd1EchoTests.cs` to 0 bytes once and restored it from BASE before any build; my whole read of the head diff shows that file's change is exactly one summary line, E13, E14 and `HostOf` (+57 -1). (4) the seat read one line of another seat's STATUS (outside its list); acted on nothing else. | Recorded. |
| I7 | Info | check-run `CodeQL` (id 145023346116) | Read `neutral` at 22:45 ("1 configuration not found ... `/language:csharp`") while `Analyze (csharp)` ran; at 22:50:06 `success`, "No new alerts in code changed by this pull request". | Resolved; no action. |

Counts: Blocker 0, Major 0, Minor 0, Info 7.

## FOUND / TESTED / HOW

- **FOUND:** one clean 11-path `M`-only commit on `f5cb3f89`, every FROZEN statement of D1 to D5 and every cell of THE NEW
  CELLS present as the kit wrote them; the ASCII rule precedes `CheckHostName` on all four oxpd1 host checks; S17 pins the
  bound independently of the temp folder's links; V17 gains rows only; no cell waits on the guard; the 9 mutants were
  applied to the committed bytes, built, run and undone with exactly the expected reds; RP-A and RP-G as the kit asks;
  no path, API or STOP-list overlap with PR 171's landing; no token handling added.
- **TESTED (read-only):** the kit whole (two pages), STATUS whole, the B2594 VERDICT for the form; the head diff whole
  (all 11 files' hunks) and at head `Oxpd1EchoVerb.cs:1-270`, `LabFiles.cs:135-215`, `:528-540`, V17/V18/V20 and helpers of
  `Oxpd1WriteTests.cs:664-860`, `StubDevice.cs:110-150`, `PrintStub.cs:100-115`, `PrintTests.cs:115-137`,
  `HygieneTests.cs:20-40`, `Oxpd1Soap.cs:370-385`, `DenyListData.cs:8-20`, `ci.yml` grep; the main diff by path and API grep;
  lane logs `gate.log`, `s5-mutants.txt`, all 9 `mt-` and `mb-` logs (FAIL/Total lines, mtimes), `rpa-lab.log`,
  `rpg-a-run.log`, `rpg-b-run.log`, `hosted/job-linux.log` counts; GETs of `commits/main`, `commits/f097886e`, `pulls/172`,
  `commits/01384ae7` (merge), check-runs, check-suites, actions runs and jobs, check-run 145023346116.
- **NOT TESTED:** no build, test or mutant run of my own (no dotnet, per the commission); the windows hosted log; the PR run's
  job logs (only check-run conclusions read); CodeQL beyond its check-run; I2's no-throw over arbitrary ASCII hosts
  (DERIVED); `/tmp` link state on the hosted linux runner (UNMEASURED, and irrelevant per answer 2).
- **HOW:** `gh api -X GET` under OXPd's GH_CONFIG_DIR (three tarballs into `fleet/state/s388/d2595/`); `diff -rq`/`diff -ru`,
  `sed -n`, `/usr/bin/grep -i` with positive controls, `shasum -a 256`, `stat`, and `python3 -I` of `words.py` copied by
  `cat` into `fleet/state/s388/d2595/tools/`; `git -C ... --no-optional-locks config --get` / `status` / `rev-parse` (read
  verbs) in the lane clone and `<repo>`. Nothing written in any project; no credential file opened.

GATE B2595-X245: GO
