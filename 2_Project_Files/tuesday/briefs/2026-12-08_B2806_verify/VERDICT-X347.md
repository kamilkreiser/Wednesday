# VERDICT B2806, G1 gate round 1, seat X347 (kit B2801): phone sign-in page no flicker

Gate model claude-opus-5-5, 2026-12-08. Read only (one file written: this one). Paths: `<clone>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/.tools/b2801-x347/clone`; H = `src/Datasec.Suite.Panel/Hub`, SV = `src/Datasec.Suite.Server`; line numbers at HEAD 5708a0c3.

## PRECONDITIONS (MEASURED)
- STATUS last line is exactly `READY B2801-X347: 5708a0c3dc89e155daf2db16b689540d4e04fcdc` (first line `PROGRESS B2801-X347: DONE 11:50`).
- Clone HEAD 5708a0c3dc89e155daf2db16b689540d4e04fcdc on `b2801/x347-phone-still`, parent 94f0dd296b3d345c5eec9912abca731b22c05ce7, author and committer `kamil.kreiser@datasec.com.au` (repo identity).
- By GET: main = 94f0dd29 (not moved since the rebase); `matching-refs/heads/b2801` = that one ref at 5708a0c3; compare 94f0dd29...5708a0c3 `ahead 1, behind 0, 8 files`; PRs from that head: 0 (Tuesday opens it).
- Local `git diff --name-status 94f0dd29 5708a0c3`: exactly the 8 owned rows, all M (owned_x347.txt). The 4 frozen `.cs` at HEAD hash equal to `<aft>` (1dc1d427, 9cd95ff7, 03d98e54, d56adf0c: S6 values). The mutants json hashes to S6 (2cf6316e).

## FOUND
No Blocker. No Major. No Minor that blocks. Findings, all Info:

1. **Info** - "no more than the QR route" is true for third parties, slightly loose for the binder holder. `SV/Oxpd1/PanelPhoneSignIn.cs:554` asks `QrAddress` (non-null for ANY waiting entry of that binder, `:162-168`), while `QrAsync` (`:530`) answers 404 also when the waiting entry's address host is off the QR list, and 404 (not 403) off HTTPS. So for the holder of a live binder, the state route says "waiting" in a case where the QR route says 404. A caller without the binder (32 random bytes, fixed-time compare, `Find`) learns nothing either way: every non-matching cookie gets the same fixed PNG. The sentence at `:373` and `SV/README.md` (state row and the 296-317 paragraph) could say "whether the caller's own binder's sign-in waits". Instrument: code read.
2. **Info** - No cell pins the 403 not-over-HTTPS branch of `StateAsync` (`PanelPhoneSignIn.cs:548-552`), nor the `nosniff` header (`:562`), nor the Expired and Refused rows of the 200 answer (they share the one `QrAddress is null` branch that C16 Declined and C15 Done exercise). No mutant covers the 403 branch. Instrument: grep of `tests/` for `PhoneState` / `phone/state` (7 hits, all C10, C14, C15, C16, StateEndedAsync, P01, P02).
3. **Info** - Script has no watchdog (`H/PhoneSignInPage.cs:69-87`): if a probe image fires neither `onload` nor `onerror` (a hung request), the chain stops: no further poll and no further inactivity-timer reset; the Continue link remains the hand fallback. UNMEASURED on the M577 (same class as kit Q1).
4. **Info** - Poll budget vs lifetimes: 400 probes x 3 s ~= 1197 s + load time (about 20 min) from page load; the wait ends Expired at most one poll interval (`DeviceCodeSignIn.cs:123-129`, interval 5-60 s plus slow_down steps) plus a request time-out after the code's life (<= `DeviceCodeUserSignIn.MaxWait` 15 min); the entry is dropped at `Lifetime` = 20 min after start (`PanelPhoneSignIn.cs:35`). So in every ordinary path the state turns 200 well inside the budget and the page navigates to the Expired end. Only a wait that outlives ~20 min (many slow_downs) would leave a still page after poll 400; harmless (Continue link; at that point the code is dead).
5. **Info** - A waiting page RENDERED at or after `ExpiresAt` while the server entry is still Waiting carries the 5 s refresh (`PhoneSignInPage.cs:113-115`) and so reloads (whole-page redraw) until the wait notices the end: at most about one poll interval. This is the S4 Q2 ruling, not a defect; noted because it is the one remaining place the page can flicker. A page rendered BEFORE the end keeps polling across the end and navigates once, with no refresh.
6. **Info** - The 401st call of `poll()` resets the inactivity timer once more and then returns without loading (`:70-76`): "at most 400" is exact for image loads.

## ANSWERS (from the code)

### Q1 The state route
- Who: anyone over HTTPS, with any cookie: `ServerHost.cs:213` maps it with no device or session requirement, like `PhoneQr` (`:211`). Its only input is `BinderOf` (`PanelPhoneSignIn.cs:626-`: exactly one Cookie line with exactly one binder pair, else null).
- Reveals: 404 only when that binder names a Waiting entry (`:554`, via `QrAddress` `:162-168`); otherwise the same fixed 67-byte PNG for no binder, a wrong binder, a dropped entry, Done, Declined, Expired, Refused. No code, address, device or state detail is emitted. Versus QR: see Finding 1 (holder-only nuance).
- Takes/changes/extends: nothing. `QrAddress` takes the lock, runs `Sweep()` (the same pre-existing lifetime drop every lookup runs, the QR route included) and reads; no `TryLook`, no grant handed over, no entry removed, no timestamp touched, no session made. Pinned by C15 (`PanelPhoneSignInCellTests.cs:~533-545`: after the 200, `rig.Phone.Count` 1, sessions 0, a second GET 200, then the page 303s and only then sessions 1, entries 0) and C14 (`rig.Phone.Count` 1, `Entra.Starts` 1 in all three rows).
- Headers/body: `Cache-Control: no-store` set first on every path (`:547`); 404 writes no body (C14 `waiting` asserts an empty body); 200 `image/png`, `nosniff`, body `StatePng` (`:399`). PNG MEASURED by program: 67 bytes, sha256 ad104ca802c078ad72a3e23f684dc323e9e06959182f918d7695b1ba23266c63 (= C14's literal), chunks IHDR (1x1, bit depth 1, colour type 0) / IDAT / IEND, all three CRCs valid, inflated scanline `00 80` (one white pixel). Not over HTTPS: 403 no body.
- No status-code-pages middleware adds a body (`ServerHost.cs:188-196`: exception handler + `PanelPathGuard` only).

### Q2 The page script
- ES5 only: `function`, `var`, `new Image()`, `onload`/`onerror`, `window.setTimeout`, `window.location.href`, string concatenation of compile-time constants. No `let`, `const`, arrow, `fetch`, `Promise`, template string (read whole, `PhoneSignInPage.cs:67-87`); P02 also runs `PageScan.Es5` on it (`PhoneSignInPageTests.cs:106`) and pins the literal whole.
- CSP: unchanged (`PanelFrame.cs:39` `script-src 'self'; img-src 'self'`; the diff touches no CSP line; `RenderWaiting` returns `framed.ContentSecurityPolicy`). The script stays external (`<script src="/panel/hub/phone.js">`), no inline script or handler attribute added; the probe is same-origin (`img-src 'self'`); a navigation is not governed by these directives.
- Bounded: `polls` incremented before the `> 400` check, so at most 400 image loads (Finding 6). One navigation only: the next poll is scheduled ONLY from `onerror`; `onload` sets `location.href` once and schedules nothing.
- Inactivity reset kept: first statement of every `poll()` (`:72-74`), same guard as the old keep-alive.
- Image fails repeatedly: each failure schedules one retry 3 s later; after 400 the page stays still with its Continue link (the server 404 has an empty body, so even a browser that ignored the status could not decode it as an image: `onerror`, never a false `onload`). A browser that serves a cached failure without asking again = kit Q1, UNMEASURED. A hung load: Finding 3.
- Left open past the code's end: the page (rendered before the end) has no refresh and keeps polling; the background wait turns Expired within about one interval of the deadline, the state answers 200, the script goes once to `/panel/hub/phone`, which takes the entry and draws the Expired end. Budget: Finding 4.

### Q3 At or after the code's end
- `RenderWaiting` (`PhoneSignInPage.cs:113-115`): `before = now < ExpiresAt`; not before: refresh line inserted once before `</head>`, script slot replaced by empty. Pinned by P03 at `End` and `End + 1 min` (0 `<script`, 1 `RefreshMeta` before `</head>`), and before the end 1 `<script`, 0 `http-equiv`.
- The END pages are different pages: Done is a 303 to `/panel/apps` (no page); Declined, Expired and Refused draw `RenderEnded` (`:133`, plain hub frame, no phone script, no refresh: nothing left to wait for), pinned by P03's loop over every `PhoneSignInEnd` (0 phone script tag, 0 `http-equiv`, 0 `<img`) and the existing C06. So "one refresh line, no script" holds for the waiting page at or after the end, at every entry state that still draws a waiting page (Waiting only, by `PageAsync` `:508-509`); the end states draw a static end page or 303. True, as ruled in S4 Q2.

### Q4 Cells and mutants
- P01 (3 profiles) fails if the refresh returns before the end or the state path changes; P02 fails on any byte of the script; P03 fails on either side of the end flipping; C05 fails if the waiting page carries any `http-equiv`; C10 fails if the state answer carries the code/token in a header (now 5 header sets: start, qr, script, state, done; `Take(5)` correct by `:338-358`); C14 rows fail on status, empty body, `no-store`, type, length, hash, or any entry/start taken; C15 fails if the state takes the entry/grant or opens a session, or if the page then does not 303; C16 fails if Declined does not reach 200 or the end page. `SettledAsync` (`:732-`) now treats script tag OR refresh as waiting, so it cannot exit early on a script-only waiting page (a no-refresh waiting page would otherwise read as settled and break C06-type cells): correct and necessary. `StateEndedAsync` 30 s bound, 20 ms step: can fail by `TimeoutException`.
- Mutants by the code's logic: **mRefreshBack** (`before` -> `!before`): before the end the page gains the refresh -> P01 (`Count RefreshMeta` 0, `http-equiv` 0) red in all 3 rows; P03 red (before: `http-equiv` 1; at the end: `RefreshMeta` 0). Matches `P01 P03`. **mScriptPath** (`PhoneState` -> `PhoneQr` in the probe): P02's literal differs -> red; P01 does not read the script text: matches `P02`. **mStateWaits** (`is not null` -> `is null`): waiting -> 200 PNG, ended -> 404: C14 `waiting` expects 404 (red), `no-binder`/`wrong-binder` expect 200 (red); C15 and C16 assert 404 before the release (D4) -> red deterministically. Matches `C14 C15 C16`. Seat's MEASURED run (STATUS Step 4): 3 of 3 MATCH, all undone. D4 (the extra pre-release 404 assert) is a strengthening, accepted.

### Q5 Scope, secrets, names, READMEs
- `src/` change: exactly HubPaths.cs, PhoneSignInPage.cs, PanelPhoneSignIn.cs, ServerHost.cs (equal `<aft>` by sha256) plus the two owned READMEs; no other file (`--name-status`, 8 rows).
- Secret-shaped literals: added lines grepped for `ghp_`, `AKIA`, `-----BEGIN`, `eyJ`, `password`, `secret`: 0 hits. The one base64 literal is the public 1x1 PNG (decoded and verified above). Hosted secret-scan job success on this head.
- B-number / seat id / names: added lines grepped (`B[0-9]{3,4}`, `x347`, `seat`, `tuesday`, `kam`, `kreiser`, case-insensitive): 0 hits; commit message read whole: none (the trailer `Co-Authored-By: Claude Opus 5.5` only). Non-ASCII in added lines: 0.
- READMEs true to the code: Hub README 26-36 and 60-62, 70-71 (no refresh while waiting; script every 3 s, at most 400, resets timer, loads `HubPaths.PhoneState`, goes once to `HubPaths.Phone`; refresh only at or after the end; four served paths) match `PhoneSignInPage.cs`. Server README route row and the 296-317 paragraph (404 no body while waiting; 200 fixed 67-byte PNG otherwise; 403 not over HTTPS; always no-store; takes nothing) match `StateAsync`. HubPaths class summary updated "three" -> "four phone paths". Only nuance: Finding 1.

### Q6 Hosted proof
- GET `commits/5708a0c3.../check-runs`: total_count 4; secret-scan, windows, linux, rules all `completed success` on head 5708a0c3.
- Job logs GET with `--allow-escape-sequences` (rc 0): linux 147105489970 `total: 5781` x2, succeeded 5777, skipped 4, failed 0, `GUARD: clean (48 files)` and `(46 files; edition oxpd1)`; windows 147105490001 `total: 5781` x2, succeeded 5760, skipped 21, failed 0, `GUARD: clean (49 files)` and `(47 ...; edition oxpd1)`; rules 147105489705 `Ran 162 tests`, `UNIT-TEST FLOOR: ran 162, floor 162`, `RULES: clean (1165 files)`. 5781 = 94f0dd29's 5776 + 5, as the seat recorded and S2's pre-ruling directs.
- Merge with current main: main IS 94f0dd29, the branch's parent (behind 0), so the squash lands the tested tree exactly; nothing can change unless main moves before landing (then a re-read of the compare is owed).

## TESTED
- STATUS last line; clone HEAD, parent, identity, branch; main, branch ref, compare, PR count by GET.
- Whole diff 94f0dd29..5708a0c3 read (4 src .cs, 2 READMEs, 2 test files) and the commit message.
- sha256 of the 4 frozen files at HEAD vs `<aft>`; mutants json vs S6.
- Reading of the surrounding code: `PanelPhoneSignIn` (entry life, `QrAddress`, `TryLook`, `WaitAsync`, `Sweep` callers, `BinderOf`, `QrAsync`, `PageAsync`), `DeviceCodeUserSignIn.MaxWait`, `DeviceCodeSignIn` deadline/interval loop, `ServerHost` pipeline, `PanelFrame` CSP, `RenderEnded`, P03 loop, C04, C10.
- PNG decoded and CRC-checked by a python program (stdlib only).
- Hosted check runs and three job logs by GET.

## NOT TESTED
- No build, no test run, no mutant run by the gate (forbidden; the seat's MEASURED runs and the hosted run stand).
- The M577 browser: whether it runs the script, fires `onerror` on a 404 image, re-asks a failed address, or ever hangs a load (Q1, UNMEASURED).
- CodeQL (hosted or local) not read.
- The 403 branch of the state route has no cell (Finding 2); not exercised by the gate.
- Partition re-run not done (seat read `disjoint2801.out`; PR 238 landed Lab-only, confirmed by the 8-row name-status here).

## HOW
Read tool and Bash with read-only verbs only: `git -C <clone> diff/show/log/rev-parse/branch` (no fetch, checkout, worktree, commit), `sed`/`grep`/`shasum`, one `python3 -I` stdlib decode of the PNG literal, `gh api -X GET` with the project's `GH_CONFIG_DIR` (check-runs, branches, matching-refs, compare, pulls, three job logs saved under the session scratchpad only). No file under `4_Credentials` or `3_Access_Keys` opened; no `cd`; no write but this file.

GATE B2806-X347: GO WITH FINDINGS
