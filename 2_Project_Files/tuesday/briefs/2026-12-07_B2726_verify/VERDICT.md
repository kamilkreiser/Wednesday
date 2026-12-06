# B2726: G1 gate of OXPd_2 b2721a/x309-signin-start-page, round 1 of 2

Head `ec5d62a66f566dce750dca1924cb7d30bf3130e3`, one commit on main `4e0ea1800986f5d3d95365d1e0824f6043361d3b`.
Review by reading source, logs and GitHub GETs. **.NET build and tests: NOT RUN by this gate.** No printer, browser or tenant.

Re-measured by GET at 07:21:48 AEDT: main is `4e0ea180`; the branch is at the head; ahead 1, behind 0, ten files, all modified; windows, linux, secret-scan and rules success; open pull requests 0.

## Answers
1. **Are the sentences true?** Yes for each person in the kit's table, by reading `EntryAsync`, `PanelSignIn.StartAsync`, `SignInRoutes.StartAsync` and the route table. One sentence is false for a person outside that table: finding M-1. The not-set-up page is true: every path to it is a `SuiteHostException` before a sign-in is held.
2. **Does any served page still link to a step that starts nothing?** Walked in source:
   - `/panel/entry`, `/panel/hub/sign-in`, `/panel/hub/microsoft`: the page has no link and no form. The walk ends there.
   - Refused setting at `/oxpd1/signin`: no link and no form.
   - The old prompt with its button (`SignInPromptPage.Render`) has no caller in `src`.
   - The signed-out page has no link.
   - **Yes, one is left:** the error page, finding M-2. It is on main already, and this lane does not change it.
3. **Does a caller's value reach anything?** No, by reading. The three GET handlers read only `Request.IsHttps` and return fixed text. They write no cookie, session, start or log line. Any HTTPS client that reaches the host can call them with any query, header or cookie; all are ignored. The framework's request lines, which would hold the query, are off in `ServerHost.cs` (a provider-scoped rule can turn them on: a landed, documented limit). E07 proves less than its name says: finding M-3.
4. **Refused setting's log line:** unchanged. `LogRefusedSetting`'s code, its template and its list of six keys have no changed code line. It writes one Warning with a listed key or `another setting`, never a value. S13, S26 and S27 changed only in the page compare.
5. **Byte equality and public surface:** `PanelSignIn.cs` has the same blob (`2a54720c`). `EntryAsync` with its summary (lines 62 to 131) has the same sha256 (`15e870e3`) at base and head. `ServerHost.cs`, `ErrorPage.cs` and `PanelStrings.cs` have equal blobs. Exactly two public members are added (`RenderStart`, `RenderNotSetUp`), none removed.

**Mutants:** ten raw logs read. In each, the number of failed cells equals the number of `Assert.Equal() Failure` lines (1, 6, 5, 2, 9, 3, 2, 9, 3, 9), so no kill is a time-out. The red cells match the ten MUTANT lines in STATUS.

**Hosted run 47696278487, attempt 1** (job logs read by GET): total 5314 and failed 0 on both legs; skipped 4 linux, 21 windows; 0 warnings, 0 errors; guards 48, 46, 49, 47; 162 unit tests, floor 162; rules clean, 1135 files; no leaks found.

**Rebase:** main moved by two files (`build/tests/test_release_followups.py`, the SharePoint README). The lane's diff has the same sha256 before and after (`df7c5640`). Re-run after it, from the lane's logs: checks, restore, build, Server 770, Hub 50, solution 5314, unit 162, rules. Not re-run locally: the mutants and the four publishes with guards. The hosted run did the publishes and guards on this head. The mutants stand, because neither moved file is compiled code.

## Findings

### M-1, Minor: one sentence sends some people to a refusal
- FOUND: "If the printer has its own Microsoft sign-in, you can sign in there first, then press the app button." This holds only when the printer's sign-in is our agent. With any other Microsoft sign-in, a button that posts that sign-in's token fails: the broker does not know the token, so `EntryAsync` answers 403 SignInAgain. A non-empty token also skips the sign-in on open, so on a button set up with a panel key the advice can turn a press that would work into one that fails.
- The kit lists this person under OUTSIDE THE FRAME (i) as "does not help"; the skipped sign-in on open is not mentioned there.
- TESTED: the branch order in `EntryAsync`, by reading. NOT tested: what a printer puts in the token macro under another sign-in.
- HOW to close: limit the sentence to a printer set up with this product's sign-in, or drop it. Tuesday's wording call (Q-1).

### M-2, Minor: the error page still loops a person who has no session (on main already)
- FOUND: SignInAgain says "Your session has ended. Sign in again." Its only link is `/panel/apps`, which answers 403 with the same page and the same link. People who reach it: a button posting a serial with no key or a wrong key (400), a cancelled Microsoft sign-in (403), a session idle past 330 seconds, and a plain browser on `/panel/apps`.
- The seat disclosed it. The ruling that closed the list of places keeps it out of this lane, and the lane makes it no worse, so it does not block. But it is the same kind of dead end as the one pressed on 2026-12-06, a cancelled sign-in at the printer reaches it, and the seat made no backlog entry.
- TESTED: the link and each answer, by reading. NOT tested: at a printer or in a running host.
- HOW to close: record an owed item with an owner before the next printer test.

### M-3, Minor: E07 cannot fail on "starts no sign-in"
- FOUND: E07 plants a `device` and `panelkey`, but `PanelRig` configures no device. A GET changed to start a sign-in for a held device with its right key would find no device and could still draw the page, so E07 would stay green. `mReadsQuery` is killed by a 400 the mutant itself adds, not by a start. The log check reads only `Datasec.` lines, and its control counts all lines, so the filtered set may be empty.
- The code is right by reading; this is a gap in the guard, not a defect in the routes.
- TESTED: the rig's arguments and the mutant row, by reading. NOT tested: that mutant was not built or run.
- HOW to close: run E07 with a held device and its true key (`SignInOnOpenCellTests` has the setup), with a POST control that does start, and a mutant that starts from the query.

### Info
- I-1: the names of S13, S26 and S27, and two summaries, still say "prompt page". The seat disclosed it.
- I-2: CodeQL has no check-run on this head. It must be read on the pull request before landing.
- I-3: on a server that refuses a setting, the app button still answers 503 "The service is busy. Try again later." and logs nothing (`PanelSignIn.cs`, unchanged; kit OUTSIDE (iii)). The new honest page covers only the printer's own sign-in.
- I-4: how the M577 opens and fits these pages is UNMEASURED.

Counts: Blocker 0, Major 0, Minor 3, Info 4.
Evidence beside this file: `evidence.txt`, `src.diff`, `tests.diff`. Whole job logs: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s458/g2726/`.

GATE B2726-X309: GO WITH FINDINGS
