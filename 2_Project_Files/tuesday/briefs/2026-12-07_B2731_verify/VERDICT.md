# B2731: G1 gate of OXPd_2 b2721a/x309-signin-start-page, round 2 of 2, the delta

Subject `ec5d62a66f566dce750dca1924cb7d30bf3130e3..d679bce5959d2127216b2ae0a7d2614198a22397`: one commit, 6 files, +63 -35 (re-measured by GET and in the lane clone).
Review by reading source, raw logs and GitHub GETs. **.NET build and tests: NOT RUN by this gate.** No printer, browser or tenant.

By GET, 07:57 and again after 08:04 AEDT: the branch is at `d679bce5`, main at `bd6f12b1`; ahead 2, behind 1, ten files against main. Open pull requests: 0 (07:57).

## Answers
1. **M-1 is closed.** The sentence, its key `StartPrinter` and both README descriptions are in no file at the head (0 hits in the whole tree; the same search finds them in 5 files at `ec5d62a6`). `StartButton` carries ANSWER-2's text exactly, in the string and in H19.
   - "Opens by itself" is true by reading: an empty or absent token, a held device and its right key go to `PanelSignInRoutes.StartAsync`, which answers 302 to Microsoft.
   - A person signed in by another sign-in is no longer promised anything false. A person signed in by our agent gets the apps.
   - Who could still find it false: a person at a correctly set up button while the server refuses a setting or is at its limit (I-1), and everyone, if the printer does not send an empty token when nobody is signed in (I-2).
   - The page still tells each person in the kit's table how to start. The printer's own sign-in as a way to start is no longer named; ANSWER-2 accepted that.
2. **M-3 is closed.** E07 now holds the device and sends its true key, with an empty token and then with a token.
   - Raw log of `mGetStartsFromQuery`: the build has 0 errors. Two rows fail (`/panel/entry`, `/panel/hub/sign-in`), both at line 206, `Assert.Equal(0, starts.Count)`, Expected 0, Actual 1. No time-out. The page assertion before it passed, so the count of starts is what kills it.
   - The control POSTs the same form to the same host: 302, and the count becomes 1.
   - The log check's control writes a line under a `Datasec.` category and finds it with the same filter.
   - In all 8 re-run mutants, failed cells equal assertion failures, with 0 time-outs. The mutants' starting file hashes equal the head's files.
3. **Nothing beyond ANSWER-1 and ANSWER-2.** The one change not named there is in the test file: `AssertPageAnswerAsync` takes the sessions object, with a forwarding overload for the old callers. Every assertion in it is kept. It is private to the class and Fix 2 needs it. No shared helper changed.
4. **Round 1's answers 3, 4 and 5 still hold.** `PanelRoutes.cs`, `SignInRoutes.cs` and `HubPaths.cs` have the same blobs as at `ec5d62a6`, so the GET handlers and the refused-setting log line are unchanged. `PanelSignIn.cs` (`2a54720c`), `ServerHost.cs` and `EntryAsync` with its summary (sha256 `15e870e3`) equal the base. The public members added since the base are still exactly `RenderStart` and `RenderNotSetUp`. The delta adds no request read and no log call in `src`.
5. **The merge is clean.** A trial merge (objects written to this gate's scratch only) gives tree `6e0a5528` with no conflict. It differs from the head in exactly pull request 218's 6 files. No file is shared, and 218's text (held jobs, job map, registration id) and the branch's text do not make each other false. The merged tree was not built or tested (I-3). The seat's excuses:
   - Check (2): right. It pins the kit's hashes; the 4 files that differ are the 4 the answers ordered changed, and the other 3 are equal.
   - No rebase: right. It would need the force push ANSWER-1 forbids.
   - Three mutants not re-run: right. Their replaced text and the cells that catch them are unchanged. `mNotSetUpTitle` does sit in a file the delta edits, but in another member.
   - Publishes and guards not re-run locally: right. The hosted run did them on this head.
6. **Hosted run 47700577293, attempt 1: success**, every step of all four jobs. Job logs read:
   - linux: total 5314, failed 0, skipped 4; guards clean, 48 and 46 files.
   - windows: total 5314, failed 0, skipped 21; guards clean, 49 and 47 files.
   - Both legs: 0 warnings, 0 errors.
   - rules: clean, 1135 files; 162 unit tests, floor 162.
   - secret-scan: no leaks in the history, the tree or the neutral-name copy. The "leaks found" 1 and 25 in that log are the pipeline's planted controls.

## Findings (all Info)

### I-1: "opens by itself" has server-side exceptions
- FOUND: with the button set up and nobody signed in, the press answers 503 TryLater when the server refuses a setting or holds 32 starts, and 429 TryLater after 6 starts from one caller in 60 seconds.
- The person sees "try later", not a dead end. The refused setting is round 1's I-3 and the kit's OUTSIDE (iii).
- TESTED: by reading `StartAsync`. NOT tested: in a running host.
- HOW to close: nothing in this lane.

### I-2: the empty token is an assumption until someone presses the button
- FOUND: the sentence needs the M577 to send an empty token when nobody is signed in. The Server README marks this UNMEASURED. The dry run in `CLARIFICATIONS.md` line 4044 was made from the lab Mac; no press at the printer reached the server.
- TESTED: the records, by reading. NOT tested: at a printer.
- HOW to close: read it at the next printer test. If the token is not empty, this sentence is false and the sign-in on open does not work either.

### I-3: still owed on the pull request
- FOUND: CodeQL has no check-run on this head, and the branch merged with `bd6f12b1` has had no build or test run.
- TESTED: the check-runs by GET; the merge as text only.
- HOW to close: read CodeQL and the pull request's run before landing, and confirm that run tested the merge with current main.

### I-4: no mutant starts a sign-in from `/panel/hub/microsoft`
- FOUND: that path has its own handler, which the new mutant does not change. E07 runs the same assertions on it, with the same POST control, so a start there would be seen by reading.
- TESTED: the cell and the mutant row, by reading. NOT tested: such a mutant.
- HOW to close: optional.

Round 1's I-1 (loose "prompt page" words in S13, S26 and S27) and I-4 (how the M577 shows the page) stand unchanged. M-2 belongs to seat X313 and was not reviewed here.

Counts: Blocker 0, Major 0, Minor 0, Info 4.
Evidence beside this file: `delta.diff`, `evidence.txt`, `hosted.txt`. Whole job logs and scripts: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s461/g2731/`.

GATE B2731-X309: GO WITH FINDINGS
