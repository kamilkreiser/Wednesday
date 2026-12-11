# VERDICT B3046A (reader A, whole lane): OXPd_2 X459, branch b3037a/x459-oxpd-app-card-busy-idle-timing at 501d1c17

Reader A for Tuesday s548. Read only. `date` at start: Fri 11 Dec 2026 12:41:48 AEDT; the last read at 12:43:47 AEDT.
Sources: `gh api -X GET` (project GH_CONFIG_DIR by path), the lane clone by `git --no-optional-locks` read verbs only (no fetch, checkout,
commit or worktree), the kit B3037A (read whole, 130 lines), drafter report B3037, ANSWER-1 to ANSWER-4, the seat's STATUS (whole),
diagnosis B3036, OXPd_2 CLAUDE.md. No dotnet run by me: every test figure below is RELAYED from STATUS.

## BLUF
- **GO.** The diff 1b9ae8c5..501d1c17 is exactly the kit's Rules plus Tuesday's ANSWER-1 corrections; nothing unnamed. RTM equals the
  frozen text byte for byte (lines 3-40 vs kit 44-81, `diff` empty); S1-S11, D1, C1, C2, H1, H2 and R1 present; the commit message equals
  M1, blank, M2-M5 exactly. Script measured by me from the C# literals: 1193 B, 33 LF, sha256 f77fa50e...f415a (= the F09 pin).
- Findings: 0 Blocker, 0 Major, 2 Minor (both README sentences of the kit's own frozen wording, one pre-existing), 5 Info.
- Kam's defect: **partly** addressed (see 4): the tap now shows at once and the idle window has 2 minutes of margin, and the slow
  first app page is now measurable; the 20-30 s wait itself is not fixed and the device behaviour is UNMEASURED.

## 0. Subject, measured
- `gh api -X GET .../commits/main` = 30bdb7c5f146853fc1ee1117ec3f13cc67b02f54; branch tip = 501d1c17e130e31cc3e848558ac5ee26a35f0a75.
- Clone HEAD = 501d1c17e130e31cc3e848558ac5ee26a35f0a75 (expected); parent 1b9ae8c5cff9b8c289bf857bc466c91c6c6a403f; `status --short` empty;
  author | committer = the configured @datasec.com.au address for both.
- compare 1b9ae8c5...501d1c17: ahead 1, behind 0. Files (GET, printed):
  modified src/Datasec.Suite.Panel/PanelAssets.cs; modified src/Datasec.Suite.Panel/PanelStyle.cs;
  modified src/Datasec.Suite.Server/Panel/PanelSessions.cs; modified src/Datasec.Suite.Server/README.md;
  added src/Datasec.Suite.Server/RequestTiming.cs; modified src/Datasec.Suite.Server/ServerHost.cs;
  modified tests/Datasec.Suite.Panel.Tests/ShellFrameTests.cs; modified tests/Datasec.Suite.Server.Tests/PanelScreenTimeoutCellTests.cs;
  added tests/Datasec.Suite.Server.Tests/RequestTimingCellTests.cs.
- `gate/owned_x459.txt` (printed): M PanelAssets.cs, M PanelStyle.cs, M PanelSessions.cs, M Server/README.md, A RequestTiming.cs,
  M ServerHost.cs, M ShellFrameTests.cs, M PanelScreenTimeoutCellTests.cs, A RequestTimingCellTests.cs.
  Status+name lists compared by program (`diff` of sorted lists): **equal**.
- compare 30bdb7c5...501d1c17: diverged, ahead 1, behind 1 (as ANSWER-4 says).
- compare 1b9ae8c5...30bdb7c5: ahead 1. Files (GET, printed): src/Datasec.Suite.Adapters.Oxpd1.Agents/Action/Oxpd1ActionEndpoint.cs,
  .../Callbacks/README.md, .../Security/README.md, tests/Datasec.Suite.Adapters.Oxpd1.Agents.Tests/Action/ActionEndpointTests.cs,
  .../Action/ActionFakes.cs. **Shared paths with the nine: 0** (`comm -12`; control: the nine against themselves = 9).

## 1. Diff vs the kit's RULES and frozen texts (as amended by ANSWER-1 to -4)
| Rule | At 501d1c17 | Result |
|---|---|---|
| 1 PSS:29-30 | `FromMinutes(5)`, "five minutes with no request" | as kit |
| 2 PA | S1-S11 after the old PA:40 `"    }\n"`, before `"}());"` (PA:42-52); PA:5 text replaced; D1 at PA:17 (after the Script summary's last line, ANSWER-1 (b)) | as kit + ANSWER-1 |
| 3 PS | C1 at PS:449 after `.lts a:focus`; C2 at PS:489 after `.rl-b:focus` (each found once, exact line) | as kit |
| 4 RTM, SHO | RTM equals frozen text; SHO: H1 (:185), H2 (:186), blank (:187), before the old :185 exception-handler comment; nothing else in SHO | as kit |
| 5 SRM | 8 three->five (282, 364, 377, 892-896); "gets the host's own timing line only (below)."; "these three:"; R1 inserted, re-wrapped (new lines 116/114 chars) | as kit |
| 6 STC, SFT | STC lines 8-10, T01-T04 names/rows/advances as listed; T05, T06 as specified; SFT:17 sha, :188 "1193 bytes", :197-198 1193/33, :201 `EndsWith("};\n}());")` | as kit + ANSWER-1 (a) |
| RTC | RT01, RT02 as specified (regex, three planted values + cookie, three routes, own control line) | as kit |
| message | equals M1, blank, M2-M5 (python compare: True) | as kit |
**No change the kit did not name** (every +/- line of the 9-file diff maps to a row above). Non-ASCII in added lines 0; in the message 0.

## 2. Truth of every changed comment and README sentence at 501d1c17
- PSS:29 "five minutes with no request; the panel's own sign-ins give the broker the same idle time": TRUE. PSS:30 = 5 min; PSS:99 slides
  on Find; PSS:133 drops at `>=`; `PanelPhoneSignIn.cs:798` and `PanelSignIn.cs:391` both pass `PanelSessions.IdleTimeout` (grep -o).
- PA:5 "disables a sent form's buttons and marks a tap": TRUE (PA:24-40 onsubmit, PA:42-52 onclick).
- PA:17 (D1) "A tapped link gets the class is-tapped and the body is-busy, so the press shows at once": TRUE for the markup (PA:47-49).
  It is DRAWN only for launcher cards (`.lts a`, `LauncherPage.cs:93`) and rail links (`.rl-b`, `PanelShell.cs:65,79,83`); see Info I1.
- SHO:185 "One timing line per request, the route's template only (cells RT01, RT02, P17); first, so a 500 is timed too": TRUE.
  It is the first `app.Use*` in Build (grep: :186, then UseExceptionHandler :191, PanelPathGuard :199); P17 reds under mPath (STATUS).
  The framework's implicit routing step runs ahead of it (that is what lets GetEndpoint work); Info I2.
- RTM:3-4 summary: TRUE by code (RTM:27-29 logs MethodOf (4 fixed words), RoutePattern.RawText or "(none)", StatusCode, ms; the logger
  call sits in try/catch RTM:25-34).
- SRM:282, 364, 377, 892-896 "five minutes": TRUE (PSS:30; broker follows as above; AgentHandlers.cs:86 330 s, still stated as such).
- SRM:880 "A deployment that wants request lines gets the host's own timing line only (below).": TRUE under the host's own configuration;
  the sentence just before says a provider-scoped rule DOES bring the framework lines back. Minor m2.
- SRM:921 "The host's own code writes no log line but these three": **NOT TRUE.** `src/Datasec.Suite.Server/Oxpd1/ActionRoute.cs:111` writes
  one Information line per call (category Datasec.Suite.Server.Oxpd1.ActionAgent, landed #279, 2026-12-09), and SRM names no action-route
  line anywhere (grep 0). So there are four. Pre-existing (BASE said "these two" with the same omission); the word "three" is the kit's
  frozen Rule 5 text. Minor m1.
- SRM:924-925 (R1) "one line per request: method, route template, status, ms; never the path, query, headers, cookies or body (RT01, RT02)":
  TRUE by RTM:27-29 and RT02's assertions.
- STC:8-10 "five minutes ... five-minute limit": TRUE (T01-T04 measure it). SFT:188 "1193 bytes": TRUE (my measure, = SFT:197).
- RTC summary "written once the answer is done": TRUE (the `finally` at RTM:23).

## 3. Do the cells pin what they name? Mutants (RELAYED from STATUS, last pass on 1b9ae8c5)
- Tap busy state: T06 pins the served script (S1 once, ' is-tapped' once, ' is-busy' once, no setTimeout/setInterval/location) and C1's
  and C2's selectors once in the served stylesheet; F09 pins the whole script (sha256, bytes, LF, start, end). Byte-level only: no cell
  runs a browser (NOT RUN).
- 5-minute idle: T01 ("4:59" live, "5:00" ended), T02 (299 s live, +1 s gone), T03 (slide twice at 290 s), T04 (constant = 300 s),
  T05 (sign-out ends it at once). **Nothing still says three minutes**: `git grep -i -E 'three minutes|three-minute|FromMinutes\(3\)|
  FromSeconds\(180\)|\b3 min'` over src, tests, build, deploy, *.md at 501d1c17 = one hit, `tests/Datasec.Suite.Sessions.Tests/
  RecordCellTests.cs:89` (the broker library's own cell, not the panel; the drafter's census); *.md files with the phrase: 0.
- Timing line: RT01 (one line `GET /panel/apps 200 <n> ms`, exactly one), RT02 (templates `/panel/onedrive/browse`, `(none)`, `/p/{link}`;
  no planted query, unmapped path, link or the cookie in any captured line; a control line proves capture).
- Red-first (STATUS, measured three times): T01("4:59"), T02, T03, T04, T06, RT01, RT02, F09; T05 and T01("5:00") green. **= kit prediction.**
- Mutants vs the kit:
  | Mutant | Measured (relayed) | Kit | Match |
  |---|---|---|---|
  | mThree | T01("4:59"), T02, T03, T04 | same | yes |
  | mNoSlide | T03 | T03 | yes |
  | mNoDrop | T05 + P23 (PanelCellTests, 7 rows) | T05 (in STC) | no, P23 extra: ruled by ANSWER-2 (the same drop pinned twice), recorded |
  | mNoTap | T06, F09 | T06, F09 | yes |
  | mNoPress | T06 | T06 | yes |
  | mPath | RT02, P17 | predicted minimum RT02, P17 | yes |
  | mQuery | RT02 | RT02 | yes (after the seat's own slip: a first text with a build error, runs quarantined, re-run) |
  | mOff | RT01, RT02 | RT01, RT02 | yes |
- Totals (relayed): Panel.Tests 202 (+0), Server.Tests 1274 (+4 = T05, T06, RT01, RT02), whole 6294 (= main 1b9ae8c5's hosted 6290 + 4),
  failed 0, build 0 warnings; rules 1219 (= 1217 + 2 added, ANSWER-3). Hosted run 48690637291 PASS (STATUS). By GET on 501d1c17 now:
  check-runs rules, linux, windows, secret-scan all completed/success. CodeQL not among them when read (STATUS says the same): Tuesday's.

## 4. Does it address Kam's defect (apps "could not be tapped" after sign-in)? **PARTLY.**
- B3036 found the cards WERE tappable (plain `<a href>`, nothing blocking), and ranked the cause as no tap feedback during a 20-30 s first
  app page (cause 1, still on main), with the idle cut-off at exactly 3 min a second factor.
- Yes for cause 1 in code: the launcher card (`LauncherPage.cs:93`, `<a>` inside `ul.lts`) gets `is-tapped` on click (PA:42-49 walks up from
  the inner span to the A) and C1 draws a blue border and outline at once (PS:449); rail links get C2 (PS:489). This is exactly B3036's
  "smallest fix shape".
- Yes for the idle: 3 -> 5 min, B3036's suggested margin, within the product owner's rule (at least 3 min, a click extends, sign-out
  overrides: T03, T05).
- Measurable, not fixed: the 20-30 s wait is untouched; RequestTiming now lets the Sunday cold/warm tap test time it per route.
- Not covered: WebKit 534's handling of `document.onclick`/`:active`/`outline-offset` (UNMEASURED, NOT RUN); the printer's own Inactivity
  Timeout of 180 s (RELAYED) can still return the printer to its home screen before the 5-minute panel idle: a device setting, a separate card.

## Findings
- **m1 Minor** SRM:921 "no log line but these three" is false at 501d1c17: ActionRoute.cs:111 is a fourth host log line (fixed words and
  counts only, so no secret exposure). Pre-existing omission; "three" is the kit's frozen wording. Not a merge stop: a one-line fix for a
  later lane (name the action agent's line, "these four").
- **m2 Minor** SRM:880 "gets the host's own timing line only": "only" holds under the host's own configuration, not under the
  provider-scoped rule the previous sentence describes. Frozen kit wording; clarity only.
- **I1 Info** `is-busy` has no style rule (harmless markup, as the kit stamp says); `is-tapped` is set on every link but drawn only on
  `.lts a` and `.rl-b`. The message's "the stylesheet draws it" reads as the tapped link: true.
- **I2 Info** "first" in SHO:185 = the first middleware the host registers; the framework's implicit routing runs before it (needed).
  A 500 from the exception handler logs route "(none)" (D4, UNMEASURED).
- **I3 Info** Back navigation may restore a page with is-tapped/is-busy still set (no pageshow handler; kit stamp LIMIT; NOT RUN).
- **I4 Info** Branch is behind 1 on main 30bdb7c5 (PR 302, 5 A2-lane files, 0 shared paths, no lock file); no rebase by ANSWER-4; the
  PR's checks run on the merge ref.
- **I5 Info** STC's class summary still scopes itself "(T01 to T04)"; T05, T06 are not described there. The kit did not name it, so
  leaving it is correct for this commit.

## PR BODY
Panel: five-minute idle, a tapped link marked at once, a timing line

What changed
- The panel session now idles out after five minutes with no request, not three (PanelSessions.IdleTimeout). The panel's own sign-ins
  pass the same value to the broker session, so both follow. A request still restarts the five minutes and sign-out still ends the
  session at once.
- The panel script marks a tapped link at once: on any click it walks up to the link, adds the class is-tapped to it and is-busy to the
  page body. The stylesheet draws a pressed launcher card (blue border and outline, white fill kept, contrast 4.62 on the page
  background) and a pressed rail button. The script stays ES5 with no timer and no navigation of its own.
- The host writes its own timing line, one Information line per request in the category Datasec.Suite.Server.RequestTiming: method
  (GET, POST, HEAD or OTHER), the route TEMPLATE (or "(none)"), status and milliseconds. It never logs the path, the query, a header,
  a cookie or the body; a logger that throws changes nothing. It is the first middleware the host registers, so a 500 is timed too.
  The framework's hosting category stays off, as before.
- Server README: the five-minute idle in every place it was stated, and the timing line in the list of the host's own log lines.

Cells
- PanelScreenTimeoutCellTests T01 to T04 moved to five minutes (4:59 live, 5:00 ended; 299 s plus 1 s; a press at 290 s restarts it;
  the constant is 300 s).
- T05 (new): sign-out ends the session at once, inside the five minutes.
- T06 (new): the served script marks a tapped link and the body, with no timer and no location; the served stylesheet holds both
  press rules once.
- RequestTimingCellTests RT01 (new): one line, GET /panel/apps 200 n ms. RT02 (new): the line holds the route template
  (/panel/onedrive/browse, (none), /p/{link}) and never a planted query, unmapped path, phone link or the cookie; a control line proves
  the capture.
- ShellFrameTests F09: the script's new sha256, 1193 bytes, 33 line feeds and its new end.

Red first and mutants (as measured)
- Before the product change: red T01 (4:59), T02, T03, T04, T06, RT01, RT02, F09, as predicted; T05 green (proved by the drop mutant).
- Idle back to three minutes: red T01 (4:59), T02, T03, T04. No slide on lookup: red T03. Sign-out drop removed: red T05 and P23
  (PanelCellTests, 7 rows, an existing cell pinning the same drop). Script back to the old one: red T06, F09. Press rule removed:
  red T06. Route logged as the path: red RT02, P17. Query added to the route: red RT02. Middleware not wired: red RT01, RT02.
  Each mutant was undone and the tree checked clean.

Totals
- Panel.Tests 202 (+0), Server.Tests 1274 (+4). Whole solution 6294 (main's 6290 plus 4), failed 0, build 0 warnings.
- Hosted on the branch head: PASS (linux and windows total 6294, failed 0; guards clean 48 and 49; unit floor 168; repo rules clean,
  1219 files = main's 1217 plus the 2 added files; secret scan clean).

NOT RUN
- The M577 printer itself: whether its WebKit 534 browser shows :active, runs document.onclick and draws outline-offset; the five-minute
  idle on the device; the timing line in the lab container's console; the route a 500 logs after the exception handler (expected
  "(none)"). On Back navigation the printer may restore a page with the marks still set.
- Limit: the printer's own Inactivity Timeout (a device setting, 180 s on the lab printer) can reset its screen before the panel
  session idles out. No device setting was changed.

Records
- Kit corrections by the coordinator during the run: the F09 end assertion now expects the script's new end; the new summary line in
  PanelAssets sits after the Script summary's last line; the sign-out drop mutant also reds P23 (the same drop, pinned twice); the
  repo rules count is 1219 (main's 1217 plus 2 added files). Main moved to an unrelated change (5 files under the OXPd 1 agents
  adapter and its tests, no shared path) after the push; the branch was not rebased.
- Backlog 383, in part.

VERDICT B3046A: GO
