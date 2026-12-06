DRAFT for Friday to rule (drafted 2026-12-06 by an in-session drafter; not launched). The last section, RULED BY THE COORDINATOR, will bind the seat.

**Placeholder Friday fills before sending:** `{{BASE}}` = the full SHA of `origin/main` after PAIR-CODE, SERVICES, LAUNCH and WIZARD have landed (PRECONDITIONS). At drafting `git ls-remote origin main` printed `71a85fcd20933f31bb8830557518423290e6cbf9`; `pair-code` is on origin at `c5aba93…`, `services` at `8f2ead0…`, `launch` at `2358d33…`; none is an ancestor of main [RAN `ls-remote`, `merge-base --is-ancestor`]. Line tags: **[at <sha>; re-read at {{BASE}}]**. [RAN] = drafter ran it, read verbs only. [DR] = drafter's reasoning, unrun. Words of the plan (`0_Brain/reference/2026-11-16_claude-to-claude/32_installer-remaining-lanes-plan_DRAFT.md`, [PLAN n]), verdicts and STATUS files are their authors', true only where a code line is cited.

This brief is from Friday (the owner's laptop coordinator). Project: CoAgent ("Claude to Claude"), personal, no client. For a NEW seat, LINK-UI, on Opus, with no memory. No mailbox: STATUS is how you report; a pane line naming an addendum in `/Volumes/Laptop-DEV/FRIDAY/2_Project_Files/friday/briefs_drafts/` is how you are answered.

`<repo>` = `/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/2_Project_Files`. FIRST: `git -C '<repo>' ls-remote origin main` must print `{{BASE}}`; else STATUS gets `git -C '<repo>' diff {{BASE}} origin/main --stat -- apps/desktop crates/coagent-daemon`, last line `STOP Q1`. Then `git -C '<repo>' worktree add --no-track -b link-ui '/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/worktrees/link-ui' {{BASE}}` (UNRUN: it writes; no `link-ui` in `coagent/worktrees/` [RAN]); `git -C '<worktree>' rev-parse --abbrev-ref link-ui@{upstream}` must FAIL (quote it). Never use the local `main`. STATUS: `coagent/5_Project_History/STATUS_LINK_UI.md`; last line always begins with one of `IN PROGRESS: `, `STOP Q<n>: `, `READY FOR QA LINK-UI` (head SHA on the line above).

# LINK-UI: screen 6 links the two machines by the short code, with the Mac's address shown beside it, then runs the three-word check

**In two sentences.** The daemon answers `invite_code` and `join_code` after PAIR-CODE (`docs/DAEMON.md:183-184` [at c5aba93; re-read at {{BASE}}]); the app's screen 6 still shows two disabled fields pinned dead by a test (`ui/index.html:37-46`, `tests/as_short_code_is_inert.rs:1-16` [at 71a85fc]). This lane adds the two client requests and two commands, wires screen 6 (Mac: start the session, show code and address; PC: type both, link), runs the existing three-word check after a link, and takes the long-line boxes off the page ([PLAN 51], items 7-9 [PLAN 27-29]). **It is NOT:** any change under `crates/` (the reply texts are the daemon's), starting programs (SERVICES' `cmd_session_start`), the other screens, the bundle.

## PRECONDITIONS
- **Must have landed:** PAIR-CODE (check verdict `m1_review/gate_PAIR_CODE_verdict.md:1` "GO WITH NOTES" [RAN read]; the ruled Fable read's verdict file reads `IN PROGRESS` [RAN]; Friday's pickup names a card for the owner on it, `0_Brain/tasks/NEXT-PICKUP-FRIDAY.md:18`); SERVICES (`cmd_session_start` → `{relay_url}`, `commands.rs:118` [at 8f2ead0]; STATUS_SERVICES `:437`); LAUNCH and WIZARD (both edit `index.html`, `commands.rs`, `lib.rs` and the three closed-list tests; plan: LINK-UI lands last, [PLAN 51], [PLAN 60]).
- **Before that: nothing** (FOR FRIDAY 1). `client.rs` is also SERVICES' file (its `Shutdown`), and every test here needs a daemon built with PAIR-CODE.

## RULED BY THE OWNER (option text verbatim, `bash …/tools/decision_queue.sh show <id>` [RAN])
- `general-c2c-installer-first-test-pairing-1206` = a, "Wait for the short code": "Your first test links the machines by typing the short code. The test comes later." (C-38, `CLARIFICATIONS.md:336`).
- `general-c2c-pair-code-how-pc-finds-mac-1206` = a, "Address shown beside the code": "The Mac's screen shows the code and a short address such as 192.168.1.20. You type both on the PC, once. Soonest." (C-41, `:360`).
- `general-c2c-installer-addon-where-loaded-1206` = a, `…-pc-permission-prompts-1206` = a, `…-unsigned-first-test-1206` = a: no line of this lane depends on them.
- Friday's default told to the owner, NOT his ruling: "the long-line boxes leave when the short code lands" (`NEXT-PICKUP-FRIDAY.md:21`; plan §4 Q6 [PLAN 74]).

## LINES THAT REST ON AN UNRULED CARD
- **RESTS ON AN UNRULED CARD `general-c2c-installer-mac-daemon-between-sessions-1206`:** none in code (`cmd_session_start` starts what is needed under either arm, STATUS_SERVICES `:437`). Words on screen 6 never say whether the program runs between sessions.
- `general-c2c-installer-app-identifier-1206`, `…-uninstall-data-1206`, `…-mac-only-first-look-1206`: nothing here (screen 6 is not in a Mac-only look, [PLAN 65]).

## OWED TO THIS LANE (at source)
- PAIR-CODE check, **Minor m-1** (`gate_PAIR_CODE_verdict.md:131`): every `join_code` connect failure answers "code refused by the relay (used, expired or unknown)" (`engine.rs:1970` [at c5aba93]), also for no host, port 0, an unreachable relay, TLS, a pin mismatch. The daemon is not this lane's: the screen must not present that text as the cause (R4).
- **Note n-2** (`:133`): "whoever answers at the typed address learns the PC's device public keys and its self-asserted name, client and adapters without knowing the words". Words beside the PC's address field (R5); the owner is told (ACTS).
- Also on the screens' path: R-5 (`:124`: Mac linked, PC waits until its 600 s timeout, then `failed`) and n-3 (`:134`: one attempt; a guessed or stale nameplate burns the code): R4 rows.
- APP-FIX check, two of its seven Notes (`gate_APP_FIX_verdict.md:245-246`): `as_short_code_is_inert`'s rule (ii) bound is not stated and that comments count is implied; G-4 survives by design. Carried into R6's doc comment.
- SERVICES STATUS `:437` (call order; `QUIT_LIVE`, `QUIT_WAITING`, `seal_failed_words`), `:435` (the "session left open" sentence: shown on screen 6 if Friday rules WIZARD's point 9 so).

## 1. Rulings (drafter's proposals, Friday rules)
- **R1 Client.** `client.rs` gains `InviteCode` and `JoinCode { code: Zeroizing<String>, relay_url: String }`, arms `("invite_code", None)` and `("join_code", Some(Args::Code { code, relay_url }))`; `Debug` prints `JoinCode { code: <n bytes, not shown>, relay_url: <url> }` (the form of `Join`, `client.rs:68-77` [at 71a85fc]); `timeout` of `JoinCode` = `JOIN_TIMEOUT` (`:35`). The reply's `code` arrives in a `serde_json::Value`, not wiped: say so in STATUS.
- **R2 Commands** (appended at the END of `commands.rs`): `cmd_invite_code() -> {code, shown_address, local_only, expires_in_s}` and `cmd_join_code(code: String, address: String) -> bool`. The page calls `cmd_session_start` first on both machines (STATUS_SERVICES `:437`).
- **R3 The address, case table.** Mac shows `shown_address`; PC input becomes `relay_url`. The relay prints `wss://<addr>/v1` (`crates/coagent-relay/src/server.rs:239` [at c5aba93]); SERVICES listens on port 7443.

  | Input | Result | Row |
  |---|---|---|
  | Mac: `relay_url` = `wss://<IPv4>:7443/v1` | show `<IPv4>` | lk-a1 |
  | Mac: any other `relay_url` | show it whole | lk-a2 |
  | Mac: `relay_url_local_only` true | show the code and the line "This address works only on this Mac: the PC cannot use it." | lk-a3 |
  | Mac: `invite_code`'s url ≠ `cmd_session_start`'s | no code shown; "CoAgent's program has an old address: end the session and start again." | lk-a4 |
  | PC: dotted IPv4, trimmed | `wss://<IPv4>:7443/v1` | lk-a5 |
  | PC: text starting `wss://` | as typed, trimmed; the daemon judges it | lk-a6 |
  | PC: empty, other text, a name | refused in Rust before any request: "Type the address exactly as the Mac shows it." | lk-a7 |
- **R4 Join outcomes, case table** (refusals in the daemon's order, `DAEMON.md:184`; texts `invite.rs:223-224`, `engine.rs:1970`, `:2478` [at c5aba93]). The page shows the "Shown" words, never the daemon text alone.

  | Daemon answer | Shown on the PC | Row |
  |---|---|---|
  | `paired: true` | "Linked." then the three-word check | lk-j1 |
  | `session_active` | "This PC is already linked or linking. End that session first." | lk-j2 |
  | "code not readable" | "That code is not in the right form: a number and three words." (the field is already cleared, R5) | lk-j3 |
  | "code names an unusable relay" | "That address cannot be used. Type it exactly as the Mac shows it." | lk-j4 |
  | "code refused by the relay (used, expired or unknown)" (m-1) | "The code was refused, or the Mac could not be reached at that address. Check the address; then ask the Mac for a new code." | lk-j5 (one row per S5 shape: no host, unreachable) |
  | "pairing failed" | "The link failed: the code was wrong or already used. Ask the Mac for a new code." | lk-j6 |
  | no answer within `JOIN_TIMEOUT` | "No link after 10 minutes. On the Mac, end the session and make a new code." (R-5) | lk-j7 |
  | program not running / unreadable | the existing `failed()` line | lk-j8 |

  Mac: the code is shown with its expiry counted down from `expires_in_s`; at 0 it is cleared and "Make a new code" appears (that is `cmd_end`, `cmd_session_start`, `cmd_invite_code`; n-3). Mac `invite_code` refusals (`session_active`, `relay_unavailable`, `internal`, `DAEMON.md:183`): each shown with one plain line and "End the session, then make a new code"; rows lk-j9 to lk-j11.
- **R5 Secret handling.** The code is put on the page only with `textContent` and only in `#code-show`; `#code-entry` is read once and cleared at once (as `join-line` is today, `app.js:74-77` [at 71a85fc]); no `console.`, `localStorage`, `sessionStorage`, `indexedDB`, `document.cookie` in `ui/`; never in a Rust log or error text. Beside the PC address field: "Whoever answers at this address sees this PC's CoAgent identity and name, even with a wrong code. Type only the Mac's address." (n-2.)
- **R6 The pinned tests.** `as_short_code_is_inert` is NOT retired whole: its M-8 closure stays (`DISABLED_IDS`, `LOOKUPS`, `:27-33`, `:138-169`), with the two APP-FIX Notes written into its doc; its "inert" half (`:61-127`: fields disabled, the needle list) becomes: only `ui/link.js` names `code-show`, `code-entry`; the fields are shown and hidden with `hidden`, never `disabled`; R5's storage words absent from `ui/`. Red controls: the code written with `innerHTML`; a `localStorage` line; a `disabled` on `code-entry` in `link.js`. `as_join_blob_not_logged`: the same marker scans for `JoinCode` (Debug, child output, run folder). `as_client_has_six_commands` `WIRE` +2, `APP_COMMANDS` +2; `as_handler_list_is_closed` +2; `as_web_view_rules` `SCRIPTS` + `link.js`; `as_ipc_against_a_real_daemon` + `invite_code` → `join_code` between two daemons on their own loopback relay (`local_only` true).
- **R7 Long-line boxes off the page** (Friday's default): the `<details>` block (`index.html:47-62`), its handlers `makeInvite`, `copyInvite`, `useInvite` (`app.js:54-87`) and their three listeners (`:179-181`), and `LONG_LINE_IDS` (`as_short_code_is_inert.rs:34-40`). `cmd_invite`, `cmd_join` and `Request::Join` stay in Rust (FOR FRIDAY 3). Three-word check: unchanged `app.js` code; `link.js` calls `verifyStart()` after `paired` (classic scripts share globals [DR]).

## 2. Work items (CLOSED; anything else `STOP Q<n>`)
0. Base: ls-remote; ancestry of the four landed heads; sha256 of `client.rs`, `commands.rs`, `lib.rs`, `index.html`, `app.js`, every `as_*.rs`; re-read every cited line (CHANGED → `STOP Q1`).
1. Tests first (`lk_` prefix: 0 readers at 71a85fc [RAN `git grep -E '\blk_'`]): `lk_address` (R3), `lk_join_words` (R4 against a real daemon pair where the answer can be produced, else against the daemon's text constants read at base), `lk_code_secret` (R5), plus R6's edits; each red first or with its control inside.
2. Code: R1, R2, `ui/link.js`, `index.html` section 6, R7.
3. Pinned tests: R6 only.

## 3. Files
**Owned:** new `ui/link.js`, `src-tauri/tests/lk_*.rs`; `client.rs` (R1); `commands.rs` (appends); `lib.rs` (handler names appended); `index.html` (section 6, one script line); `app.js` (R7's removals only); `as_short_code_is_inert.rs`, `as_join_blob_not_logged.rs`, `as_client_has_six_commands.rs`, `as_handler_list_is_closed.rs`, `as_ipc_against_a_real_daemon.rs`, `as_web_view_rules.rs` (R6 only); `BACKLOG.md` (append).
**Forbidden:** everything else, above all `crates/**`, `docs/**`, `src/service/**`, `src/launch/**`, `src/setup/**`, `src/plugin/**`, `settings.rs`, `tray.rs`, `tauri.conf.json`, `capabilities/**`, both Cargo files, `Cargo.lock`, `ui/claude.js`, `ui/setup.js`.
**Scope check** (run read-only by the drafter [RAN]):
```
git -C '<worktree>' diff --name-only {{BASE}}...HEAD | /usr/bin/grep -v -E '^(apps/desktop/ui/link\.js$|apps/desktop/ui/app\.js$|apps/desktop/ui/index\.html$|apps/desktop/src-tauri/src/(client|commands|lib)\.rs$|apps/desktop/src-tauri/tests/lk_|apps/desktop/src-tauri/tests/as_(short_code_is_inert|join_blob_not_logged|client_has_six_commands|handler_list_is_closed|ipc_against_a_real_daemon|web_view_rules)\.rs$|BACKLOG\.md$)'
```
must print nothing. Drafter's runs: `71a85fc...71a85fc` → 0; control `6358137...2358d33` (LAUNCH) → 24 not owned, 6 owned. Forbidden form `git diff --name-only {{BASE}}...HEAD -- ':(glob)crates/**' ':(glob)docs/**' ':(glob)apps/desktop/src-tauri/src/service/**' ':(glob)apps/desktop/src-tauri/src/launch/**' ':(glob)apps/desktop/src-tauri/src/setup/**' ':(glob)apps/desktop/src-tauri/src/plugin/**' apps/desktop/src-tauri/src/settings.rs apps/desktop/src-tauri/src/tray.rs apps/desktop/src-tauri/tauri.conf.json ':(glob)apps/desktop/src-tauri/capabilities/**' apps/desktop/src-tauri/Cargo.toml apps/desktop/Cargo.lock apps/desktop/ui/claude.js apps/desktop/ui/setup.js`: `71a85fc...71a85fc` 0; controls `6358137...8f2ead0` 12, `6358137...2358d33` 10 [RAN]. Plus: `git diff {{BASE}}...HEAD -- apps/desktop/ui/app.js` holds only `-` lines.

## 4. Rules (standing)
- **STOP rule** as in every lane brief: question in STATUS, last line `STOP Q<n>`, continue what does not depend on it. Bounds: Q1 once; Q2 once per test that cannot go red (at most 3 new + 6 edited); Q3 once (a reply shape at base differs from `DAEMON.md:183-184`); Q4 once per red control that will not fire after one fix (at most 9); Q-DISK per floor.
- **Where.** B = `/private/tmp/lk-<6 hex>/` (22 bytes). Daemon data folders `B/it/lk/d<n>/data`: socket `B/it/lk/d0/data/ipc/daemon.sock` = 52 bytes (bound 103). Root `coagentd` and `coagent` built from `{{BASE}}` first (the README "Build and test" block, `apps/desktop/README.md:81-100` [at 71a85fc]; UNRUN by the drafter); `COAGENT_TEST_SCRATCH` at most 32 bytes (`:85`). Floors 8 GiB `/private/tmp`, 2 GiB `/Volumes/Laptop-DEV`. `bash /Volumes/Laptop-DEV/FRIDAY/2_Project_Files/fleet/heavy_runs.sh` before each build (exists [RAN]).
- **Builds (rule c):** each changed copy its own `git archive` and empty target; its log shows `Compiling` from that copy.
- **Never `cd`. No window, no Claude Code, no model run. Every relay and daemon on 127.0.0.1 only; no code typed anywhere but tests.** Nothing written under the real home. Push only `link-ui`.
- **Names:** no person, machine, home path, card id or real code in committed files; byte scan with a planted control; a code-shaped token (`<n>-<w>-<w>-<w>`) on an added line only as `7-harbor-violin-mango`.

## 5. Final (before READY FOR QA LINK-UI)
Scope and forbidden checks with controls; the whole app suite green with every red control quoted; every R3 and R4 row named by a test (a row no test can produce: UNTESTED with why); UNVERIFIED (a home-network address; the PC; the macOS dialog; R-5's 600 s wait live); MERGE-IN NOTE; `git ls-remote origin link-ui main` quoted; last lines: head SHA, then `READY FOR QA LINK-UI`.

## 6. ACTS for the check or the owner
The real link (Mac's home address, typing on the PC) is the owner's click-through. Told first: "On the PC you type the code and the Mac's address. Type only the address the Mac shows: whoever answers at an address you type sees this PC's CoAgent identity and name, even without the right code."

## FOR FRIDAY TO RULE
1. **No early part** before PAIR-CODE, SERVICES, LAUNCH, WIZARD land; alternative: start after PAIR-CODE and SERVICES and rebase over LAUNCH and WIZARD (the plan allows it, [PLAN 51]).
2. **`as_short_code_is_inert` edited, not retired: M-8 closure kept** (R6); alternative: the plan's retire-and-replace.
3. **Long line: page boxes and `app.js` handlers removed, Rust commands kept** (R7); alternatives: remove the Rust too (APP_COMMANDS −2, `as_join_blob_not_logged` rewritten), or keep the boxes under the closed disclosure ([PLAN 74] b).
4. **`app.js` added to LINK-UI's files, removals only** (the plan keeps lanes off it, [PLAN 44]).
5. **Address forms (R3):** bare IPv4 shown when the port is 7443; alternative: always the whole `wss://` URL.
6. **m-1 handled in words only** (R4 lk-j5); the daemon's text fix goes to a later daemon lane (BACKLOG).
7. **`local_only` true still shows the code** (R3 lk-a3); alternative: hide it.
8. **n-2 words (R5)**: the exact sentence is the drafter's; and whether the owner hears it before the test (drafter: yes).

## NOT READ / UNRUN (by the drafter)
UNRUN: every build and test; `worktree add`; whether `verifyStart()` is reachable from `link.js` [DR]; `JOIN_TIMEOUT` against a real join. NOT READ: `engine.rs` join path beyond the lines cited; `gate_SERVICES_R3_verdict.md`; the Fable read (not written); `app.js` `:88-175`; how SERVICES' `cmd_end` behaves with an unanswered `invite_code` (R4's "new code" path: test it).

## RULED BY THE COORDINATOR
(empty until Friday rules)
