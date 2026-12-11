# LINK-UI brief draft: second reader's findings (2026-12-11)

Text under read: `B/2026-12-11_coagent_LINK-UI_brief_DRAFT.md` (39,474 bytes when read). Code read at wizard `00e5f6302abd7ba697e7ce9a24ba608500061cb7` (app files, tag [@W]) and main `d3f9f3fcc06c6a77828f3a506d6f3674ecfc266c` (daemon, docs, BACKLOG, tag [@M]); `git ls-remote origin main wizard` printed both SHAs. I used read verbs only. The reader owes the drafter nothing.

## Findings, heaviest first

**F1 (NO GO class). The Mac's polling rule reports a failure in the middle of a link that is succeeding, and then offers a button that ends it.** The draft (R6, Mac side) clears the code and says "The link did not complete. Make a new code." whenever `invitation_waiting` is false and `connected` is false. On the Mac the pairing turns `done` when the welcome is *sent* (`crates/coagent-daemon/src/engine.rs:2780-2782` [@M]), before the PC has received it, attached and finished its key exchange (`connected` needs both slots attached and the epoch's handshake done, `engine.rs:18-19`; `views.rs:57-58` [@W] reads exactly those two fields). Between those two moments every link passes through "not waiting, not connected", and a 2 s poll can land there. The owner then sees a failure and presses "Make a new code": `cmd_end` → `Service::session_end` files away, ends the new session and stops the meeting point (`service/mod.rs:1430-1456` [@W]), which kills the link the PC is just finishing. `StatusView` already tells the cases apart: `session_live` (`views.rs:56`) is true in the in-between moment and false when the pairing failed. No test the draft names would go red on this. Fix: REPLACE 1.

**F2 (answers the BACKLOG M-1 question).** `BACKLOG.md:2075-2079` [@M]: the Mac holds `pairing: done`, a session and a stored contact while the PC answered "pairing failed". *Can this screen show a false "linked"?* Not through the draft's "The PC answered" line, because that line is keyed on `connected`. In M-1 the PC never attaches, and the party that cut it holds no key, so it cannot finish the handshake. The Mac's `connected` therefore stays false (`engine.rs:18-19`, `:1431-1433`) [DR from those lines; NOT run]. Three points still matter:
- The M-1 state is the same as F1's in-between moment: `session_live` true, `connected` false. The only difference is that it never ends. So the screen must WAIT, for a fixed time and on `connected`, and then say "the PC did not finish: look at the PC; if it does not say the Mac answered, end the session here and make a new code". It must not report success, and it must not report failure at the first poll (REPLACE 1).
- `app.js:46` [@W] writes "Linked (placeholder)" into `#program` whenever `connected` is true: on entering screen 6 (`app.js:32`) and on every second of the check's wait (`app.js:104`). That is not false in M-1, because `connected` needs the PC's keys. But it does contradict the draft's promise "never 'Linked' before `verified`" (line 75), and `app.js` is outside every partition of this round. So: a BACKLOG line and a coordinator point (REPLACE 13).
- The draft's line 37 credits M-1 with "the Mac's screen must not say 'linked' before the check words match". That sentence is not in `BACKLOG.md:2075-2079`. The screen rule is item (2) of `:2055` ("linked on the Mac only" is a failure) (REPLACE 12).

**F3 (NO GO class). The PC's field stays `disabled`, and nothing in the planned tests would notice.** `index.html:73` and `:78` [@W] carry `disabled` on `code-show` and `code-entry`, pinned by `as_short_code_is_inert.rs:70-72`. The draft says "shown and hidden with `hidden`, never `disabled`" but never says to take the attribute off the HTML. The replacement test R8 does not assert it is gone. And `lk_page` is modelled on `tests/wz_support/page.js`, whose stand-in document makes elements "on first lookup" (`page.js:1-3` [@W]) and never reads `index.html`. So every test can be green while the PC cannot type a code. Fix: REPLACE 5 and REPLACE 6.

**F4 (Major: the promise "wiped in memory" breaks). The request line's buffer can grow and leave an unwiped copy of the code.** `Request::line` sizes its buffer once, as `blob_len * 6 + 256`, so that it never grows (`client.rs:139-148` [@W]). The draft counts "the code's length as it counts the blob's". But `join_code`'s line also carries `relay_url`, which comes after the code in field order. The PC accepts any printable `wss://` text up to 256 bytes (R4 lk-a7), and a quote or backslash escapes to 2 bytes. About 75 bytes of the 256-byte slack go to the frame, so a long URL with quotes makes the `Vec` grow after the code is already in it, and the old allocation is freed without being wiped. Fix: size by `(code.len() + relay_url.len()) * 6 + 256`, with a `the_line_buffer_never_grows` row (REPLACE 3).

**F5 (Major). A top-level name clash between `link.js` and `app.js`, `claude.js` or `setup.js` stops `link.js` from running at all, and the planned harness would not catch it.** All four are classic deferred scripts in one global scope (`index.html:8-10`). A second top-level `let` or `const` of a name already declared (for example `polling`, `screen`, `shownWords`, `app.js:24`, `:90`, `:144`) is a SyntaxError for the whole of `link.js`. The draft's harness loads only `app.js` and `setup.js` plus, presumably, `link.js`, and never `claude.js`. Fix: load all four in the page's order in one context, check that every `$("<id>")` in `link.js` is an id in `index.html`, and give both a red control (REPLACE 6).

**F6 (STOP class). Ruling 10 leaves the seat without a way to wait.** The draft lets the last line be only `IN PROGRESS`, `STOP Q<n>` or `READY FOR QA LINK-UI` (line 7, line 115). Final begins with a merge of `origin/main` (line 118). Under ruling 10 the seat may not fetch, and must merge a SHA the coordinator names later. A cold seat therefore has no legal last line while it waits for that addendum. The model gave WIZARD its own wait line, `READY FOR PART 2 WIZARD` (`B/2026-12-07_coagent_WIZARD_brief.md:118`). Fix: a fourth form, `READY FOR MERGE-IN LINK-UI`, and a merge of the named SHA after `cat-file -e` (REPLACE 9, REPLACE 10, and the RULED section in REPLACE 17).

**F7 (Medium). A second press can send a second request, and the refusal text then misleads.** The PC's field is cleared at the first Link press. If the owner presses again during the up-to-600 s wait, a second `join_code` reaches a daemon whose pairing is waiting. The daemon refuses it `session_active` (`engine.rs:1962-1968`, `:1611-1618`), and lk-j3's sentence then tells the owner "End that session first", which would end the join that is under way. The Mac's button has the same race: a second `invite_code` is refused `session_active`, and lk-j8 would print over the code being shown. The M-8 closure allows no `disabled` (`as_short_code_is_inert.rs:138-152`), so the buttons must be *hidden* while a press is in flight, and an empty code field must send nothing (as `app.js:79` does for the long line) (REPLACE 2).

**F8 (Medium). The check button the draft names does not exist under that label.** R7 says the owner presses "Show the check words". The button reads "Show the three words" (`index.html:99`), under the heading "The three-word check (placeholder)" (`:98`). `BACKLOG.md:2055` item (1) asks for "check words". A cold seat would guess whether it may relabel the button. Fix: relabel both, as constants; the ids stay, since `app.js:182` listens by id (REPLACE 7).

**F9 (Medium). `lk_words` cannot be written from the draft as it stands.** It asks for "every `link.rs` sentence on the page exactly once on its side", but there are three kinds of sentence:
- static page text, which lives in `index.html`;
- lines a command answers (R4 lk-a4, lk-a8; all of R5), which are on no page file;
- lines `link.js` writes itself (the Mac's polling lines).

There are also two traps. First, the screen-6 side divs are `class="side short-code"` (`index.html:71`, `:76`), so `wz_words`' `side_at` (`wz_words.rs:233-242`), which matches `<div class="side" data-side="` exactly, does not find them. Second, the page-wide scheme scan lowercases every `ui/` file and refuses the text `ws:` and `http:` anywhere (`as_web_view_rules.rs:100-116`), so a sentence holding "shows:" or "Windows:" fails it. Fix: REPLACE 8.

**F10 (Medium). Two refusal codes, and the Mac's view type, are missing.**
- The R5 table has no row for `internal` (`engine.rs:2030`: "pairing could not start") or for `state_not_saved` (`ipc.rs:89`; answered at `engine.rs:2838` when the PC paired but could not save). The safe row is "the client's line", as for `bad_args` (REPLACE 4).
- `InviteView` holds the code in plain text, and the draft says nothing about its `Debug`. Every view type in the app derives `Debug` (for example `views.rs:18`), so a seat following house style would print the code in any `{:?}`. Fix: a hand-written `Debug` with a test (REPLACE 11).

**F11 (Low; ruling 9 can be settled from the code).** The "session left open" sentence is a tray `Line`: `Line::SessionLeftOpen`, text at `service/state.rs:89` [@W], set at `service/mod.rs:546` and `:638`. It is not a page text. A Mac with such a session already gets `session_active` at the press, and lk-j8 covers that. The ruling as given still holds; the RULED section names the line (REPLACE 14, REPLACE 17).

**F12 (Low). The `as_join_blob_not_logged` scans for "its three words" can fire on unrelated text.** The words are ordinary English words from a 1,296-word list (`crates/coagent-crypto/src/words.rs`, all `[a-z]` [@M]). One word alone can sit in a path or a log line by chance, and the test would then go red for no fault. Scan for the whole code and for `w1-w2-w3`, and for each word alone only against files that did not hold it before the request (REPLACE 15).

**F13 (Low).**
- On the PC, `cmd_join_code` calls `session_start` first, which sets the tray line to session-on (`service/mod.rs:1167-1169`) even when the `join_code` that follows is refused. Record it (REPLACE 13).
- `LOCAL_ONLY_WARNING` does rest on a real daemon field (`engine.rs:1940`, `invite.rs:255-276`). But in the app the relay's address is refused unless it is private (`service/relay.rs:158-166`: loopback and unspecified are refused), so the warning shows only through a stand-in or the test seam. That is acceptable as a defence; it is not a property the owner will see.
- On the PC, `app.js:32` asks for status whenever the owner navigates to screen 6, even during a join. While `join_code`'s learning connect blocks the engine (up to 10 s, `BACKLOG.md:2100-2104`), that status can pass its 5 s bound, and `#program` then reads "CoAgent's program does not answer" for a moment. This belongs on the UNVERIFIED list; no change.

**F14 (Low). The model's standing rule on a second reader's addendum is not copied.** The model says "where one contradicts the code, follow the code and say so" (`WIZARD_brief.md:137`). The draft says its section 4 is copied from the model's RULED D but leaves this rule out (REPLACE 16).

**F15 (Low). New element ids are left to the seat, and the result line is shared.** `link.js` would write its lines into whatever element the seat picks. `#link-result` is already written by `app.js`'s check (`app.js:99`, `:114`, `:123`), so the two would overwrite each other. Name the ids (inside REPLACE 1 and REPLACE 2).

**Checks that came out true** (each re-read at the SHA named):
- Every `client.rs`, `commands.rs`, `lib.rs`, `app.js`, `index.html`, `views.rs` and `service/mod.rs` line the draft cites in WHAT THE CODE OFFERS, R1 to R3 and Item 3: `client.rs:33-36`, `:38-69`, `:71-80`, `:111-129`, `:132-137`, `:162-213`, `:256`; `commands.rs:38-41`, `:50-58`, `:61-70`, `:125-130`, `:256-273`; `lib.rs:10`, `:47`; `service/mod.rs:58-66`, `:326-367`, `:1142`, `:1160-1173`, `:1214-1218`, `:1264-1268`, `:1271-1291`, `:1398-1480`, `:1763-1768`; `service/relay.rs:24`, `:60-70`.
- The daemon lines: `engine.rs:74`, `:98-99`, `:1316-1317`, `:1862-1944`, `:1955-2011`, `:2534`, `:1934`; `ipc.rs:52-53`, `:217-223`, `:341-352`; `invite.rs:223-248`, `:255-276`; `coagent-relay/src/server.rs:238-239`.
- The pinned-test lines: `as_client_has_six_commands.rs:13-42`, `:50-98`, `:119-189`; `as_handler_list_is_closed.rs:11-28`, `:74-84`; `as_web_view_rules.rs:18-36`; `as_short_code_is_inert.rs:9-16`, `:27-33`, `:138-169`; `as_daemon_names_used.rs:13-25`; `wz_words.rs:16-38`, `:244-306`.
- The service's probe does not restart a daemon it started when one probe is missed (`service/mod.rs:972-1011`: only an adopted daemon counts misses, three in a row), so n-2's 10 s block does not kill a join [DR from those lines].
- `page_ask` releases the service lock before sending the page's request (`:330-366`), as the draft says [read, not run].
- No `localStorage`, `sessionStorage`, `indexedDB`, `document.cookie` or `console.` exists in `ui/` today. `git grep -i -E` printed one line, `app.js:67` (`navigator.clipboard`), which shows the search does hit in that tree. So R8 (c) starts green.
- None of the coordinator's eleven rulings is wrong at the code. Ruling 10 needs the wait line (F6). Ruling 2 needs the scope-check lines, which REPLACE 17 writes. The comment at `wz_words.rs:293` ("only screens 6 and 7 keep theirs") goes stale under ruling 2's "nothing else in that file". It is harmless; it is noted in the RULED text.

## Replace blocks

### REPLACE 1 (F1, F2, F15: the Mac's polling rule must not call a forming link failed, must wait on M-1, and must hide the button that ends it)
<<<OLD
While shown, `cmd_status` every 2 s: `connected` true → the code cleared, "The PC answered. Now compare the check words on both screens." (never "Linked" before `verified`, M-1); `invitation_waiting` false and not `connected` → the code cleared, "The link did not complete. Make a new code." At 0 s: the code cleared, the same line. A button "Make a new code" → `cmd_end`, then `cmd_invite_code`; the `false` of `cmd_end` is expected here and is NOT shown as "There was no session" (n-3).
OLD>>>
<<<NEW
While shown, `cmd_status` every 2 s, read by these rules in this order (`StatusView`, `views.rs:18-34`, `:51-64` [@W]): (1) `connected` true → the code cleared, polling stops, `MAC_PC_ANSWERED` "The PC answered. Now compare the check words on both screens."; (2) `invitation_waiting` true → nothing changes; (3) `invitation_waiting` false, `session_live` true, `connected` false → the code cleared, `MAC_PC_FINISHING` "The PC is finishing the link. Wait here.", polling goes on. This is the normal moment between the Mac's side completing (the daemon sets `done` when it SENDS the welcome, `engine.rs:2780-2782` [@M]) and the PC attaching. If `connected` is still false 60 s after this state was first seen, show `MAC_PC_DID_NOT_FINISH` "The PC did not finish the link. Look at the PC's screen: if it does not say the Mac answered, end the session here and make a new code." (BACKLOG M-1, `BACKLOG.md:2075-2079`: the Mac holds a session and a contact while the PC failed). (4) `invitation_waiting` false and `session_live` false → the code cleared, polling stops, `MAC_LINK_FAILED` "The link did not complete. Make a new code." At 0 s of the countdown while rule (2) still holds: the code cleared and the same line as (4). No line says "linked" before `verified` (`BACKLOG.md:2055` item (2)). A button "Make a new code" (`id="code-new"`) is shown only under rule (4), at 0 s, and once rule (3) has passed its 60 s; it is hidden under rule (1) and in the first 60 s of rule (3), because it calls `cmd_end`, which ends a link that is forming or made (`service/mod.rs:1430-1456` [@W]). It calls `cmd_end`, and then `cmd_invite_code` only if `cmd_end` answered (`true` or `false`); an `Err` of `cmd_end` is shown as it comes and nothing more is sent. The `false` of `cmd_end` is expected here and is NOT shown as "There was no session" (n-3). Element ids (named so the tests can pin them): the button `code-start`, the address `address-show` (a `<p>` filled by `say`), the warning `local-only`, the countdown `code-left`, `code-new`, and `link.js`'s ONE result line `code-result` (a new `<p class="result" role="status">`; `link.js` never writes app.js's `link-result`, which the check uses, `app.js:99`, `:114`, `:123`). `lk_page` holds rows for rules (1) to (4) from stand-in statuses, including "`done` and not connected for 10 s, then connected", which must never show `MAC_LINK_FAILED` (red control: a `link.js` that treats "not waiting and not connected" as failure).
NEW>>>

### REPLACE 2 (F7, F15: no second request from a second press; an empty field sends nothing; the PC's ids)
<<<OLD
  - PC side: the code field, a new address field (`id="address-entry"`), "Link". On Link: both read once, the code field cleared at once (as `join-line`, `app.js:74-78`); "Linking: this can take up to 10 minutes while the Mac answers."; no status polling while the join is outstanding (n-2).
OLD>>>
<<<NEW
  - PC side: the code field, a new address field (`id="address-entry"`), the note (`id="address-note"`), "Link" (`id="code-link"`). On Link: both read once, the code field cleared at once (as `join-line`, `app.js:74-78`); an empty code sends nothing (as `app.js:79`); "Linking: this can take up to 10 minutes while the Mac answers." in `code-result`; no status polling while the join is outstanding (n-2). From the press until the answer the Link button is HIDDEN (never `disabled`: the M-8 closure), so a second press cannot send a second `join_code`. The daemon would refuse it `session_active` (`engine.rs:1962-1968`, `:1611-1618` [@M]), and lk-j3's sentence would tell the owner to end the join that is under way. The Mac's `code-start` is hidden in the same way from its press until its answer. `lk_page` rows: two clicks on Link give one `cmd_join_code`; an empty field gives none; two clicks on `code-start` give one `cmd_invite_code` (red control: a `link.js` that does not hide the button).
NEW>>>

### REPLACE 3 (F4: the line buffer must be sized for code AND url, or a grown Vec leaves an unwiped copy of the code)
<<<OLD
`line`'s buffer sizing counts the code's length as it counts the blob's (`:142-148`);
OLD>>>
<<<NEW
`line`'s buffer sizing counts BOTH strings of `JoinCode`, `(code.len() + relay_url.len()) * 6 + 256` (`:142-148`): `relay_url` is serialised after the code and may be up to 256 bytes typed on the PC (R4 lk-a7), so sizing by the code alone lets the `Vec` grow after the code is in it and frees an unwiped copy; one `the_line_buffer_never_grows` row for `JoinCode` with a 5,000-byte code and a 300-byte url, each of `"\u{1}"` (`:332-341`), whose red control (sizing by the code alone) must fail;
NEW>>>

### REPLACE 4 (F10: two refusal codes of `join_code` had no row)
<<<OLD
  | `Refused("bad_args")` | the client's line (a bug of ours) | lk-j5 |
OLD>>>
<<<NEW
  | `Refused("bad_args")`, `Refused("internal")` (`engine.rs:2030`), `Refused("state_not_saved")` (`ipc.rs:89`, `engine.rs:2838`: paired but not saved), `Refused("unreadable")` (`client.rs:198-213`), any other code | the client's line | lk-j5 (one row each for `bad_args` and `internal`; `state_not_saved` from a stand-in answer) |
NEW>>>

### REPLACE 5 (F3: the `disabled` attribute must come off the two inputs in `index.html`)
<<<OLD
  - The fields are shown and hidden with `hidden`, never `disabled` (the M-8 closure, `as_short_code_is_inert.rs:9-16`, `:138-152`);
OLD>>>
<<<NEW
  - In `index.html` the `disabled` attribute is taken off `code-entry` (`index.html:78` [@W]) and off `code-show` (`:73`, which keeps `readonly`); both are pinned `disabled` today (`as_short_code_is_inert.rs:70-72`), and the page tests' stand-in document never reads `index.html` (`tests/wz_support/page.js:1-3`), so only the replacement test (R8 (f)) can catch it. The fields are shown and hidden with `hidden`, never `disabled` (the M-8 closure, `as_short_code_is_inert.rs:9-16`, `:138-152`);
NEW>>>

### REPLACE 6 (F3, F5: R8's replacement test and `lk_page` must go red on the two ways the real page breaks)
<<<OLD
   - `lk_page` (node, its OWN harness `tests/lk_support/` modelled on `tests/wz_support/page.js` [@W], which loads only `app.js` and `setup.js`:
OLD>>>
<<<NEW
   - `lk_page` (node, its OWN harness `tests/lk_support/` modelled on `tests/wz_support/page.js` [@W], which loads only `app.js` and `setup.js`; the LINK-UI harness loads `app.js`, `claude.js`, `setup.js`, `link.js` in `index.html`'s order in ONE context, so a top-level `let`/`const` of a name another script declared, a SyntaxError that stops all of `link.js` in the real web view, goes red (red control: a `link.js` that declares `let polling`, `app.js:144`); and it checks that every `$("<id>")` in `link.js` is an `id="<id>"` in `index.html` (red control: `$("adress-entry")`). Also add to R8: (f) neither `code-show` nor `code-entry` carries `disabled` in `index.html`, `code-show` is `readonly` (red control: `disabled` put back on `code-entry`); (g) the other needles of `as_short_code_is_inert.rs:112-123` (`short-code`, `".code`, `'.code`, `"input`, `'input`, `"details`, `removeattribute`, `toggleattribute`) kept for every file, `link.js` included, so `link.js` listens to no `"input"` event. Then:
NEW>>>

### REPLACE 7 (F8: the check's button and heading must be relabelled, which the draft only implies)
<<<OLD
The owner presses "Show the check words" on each machine (the existing `verify-start` button; its heading's "(placeholder)" may be reworded in `index.html`);
OLD>>>
<<<NEW
The owner presses "Show the check words" on each machine: the existing `verify-start` button, whose label "Show the three words" (`index.html:99` [@W]) is changed to `CHECK_BUTTON` "Show the check words", and whose heading "The three-word check (placeholder)" (`:98`) is changed to `CHECK_HEADING` "The check words" (`BACKLOG.md:2055` item (1)), both `pub const` in `link.rs` and checked by `lk_words`; the ids stay (`app.js:182-184` listens by id);
NEW>>>

### REPLACE 8 (F9: `lk_words` needs the three kinds of sentence, its own side finder, and the scheme-scan trap)
<<<OLD
   - `lk_words` (every `link.rs` sentence on the page exactly once on its side, as `wz_words.rs:244-278` does;
OLD>>>
<<<NEW
   - `lk_words` (the `link.rs` sentences are of three kinds, and the table in `link.rs` says which: (a) static page text (screen 1's two, `PC_ADDRESS_NOTE`, `LOCAL_ONLY_WARNING`, `CHECK_BUTTON`, `CHECK_HEADING`, the button labels) is in `index.html` exactly once on its side, as `wz_words.rs:244-278` does, with the test's OWN side finder, because the screen-6 side divs are `class="side short-code"` (`index.html:71`, `:76`) and `wz_words`' `side_at` matches only `<div class="side" data-side="` (`wz_words.rs:233-242`); (b) lines a command answers (R4 lk-a4, lk-a8; R5) are in no `ui/` file; (c) lines `link.js` writes itself (R6's Mac rules) are in `link.js` exactly once, byte-equal to their constant. No sentence of any kind holds `ws:`, `wss:`, `http:` or `//` in any letter case, because `as_web_view_rules.rs:100-116` lowercases every `ui/` file and refuses those texts anywhere ("shows:" and "Windows:" hold `ws:`);
NEW>>>

### REPLACE 9 (F6: a fourth last-line form, for the wait that ruling 10 creates)
<<<OLD
its last line always begins with one of `IN PROGRESS: `, `STOP Q<n>: `, `READY FOR QA LINK-UI` (head SHA on the line above).
OLD>>>
<<<NEW
its last line always begins with one of `IN PROGRESS: `, `STOP Q<n>: `, `READY FOR MERGE-IN LINK-UI`, `READY FOR QA LINK-UI` (each READY line with the head SHA on the line above).
NEW>>>

### REPLACE 10 (F6: Final merges the coordinator's named SHA, never `origin/main`, never after a fetch)
<<<OLD
`git -C '<worktree>' merge origin/main` (no fetch by you if the coordinator forbids it in the RULED section; else `git fetch origin main` first) and the whole suite again;
OLD>>>
<<<NEW
When every item is green and pushed: last line `READY FOR MERGE-IN LINK-UI` (head SHA on the line above), and wait. The coordinator's addendum names a main SHA: `git -C '<worktree>' cat-file -e <sha>^{commit}` (absent: `STOP Q1 AGAIN`), then `git -C '<worktree>' merge <sha>` (never `origin/main`, never a fetch) and the whole suite again;
NEW>>>

### REPLACE 11 (F10: the Mac's view type holds the code and must not print it in `Debug`)
<<<OLD
`InviteView { code, address, local_only, expires_in_s }`.
OLD>>>
<<<NEW
`InviteView { code, address, local_only, expires_in_s }`, with NO derived `Debug` (every view type in the app derives one, e.g. `views.rs:18`): a hand-written `Debug` prints the code's length only; `lk_invite_view` asserts a marker code is absent from `{:?}` and `{:#?}` (red control: a derived `Debug`). `JoinOutcome` holds no code.
NEW>>>

### REPLACE 12 (F2: the M-1 entry states a symptom; the screen rule is item (2) of the "three things" entry)
<<<OLD
M-1 (`:2075-2079`, the Mac shows done while the PC failed: the Mac's screen must not say "linked" before the check words match)
OLD>>>
<<<NEW
M-1 (`:2075-2079`, the Mac shows done while the PC failed; the entry states the symptom only, and the screen rule is item (2) of `:2055`, "linked on the Mac only" is a failure; R6's Mac rules (3) and (4) are how the screen meets it)
NEW>>>

### REPLACE 13 (F2, F13: two app behaviours this lane cannot change go to BACKLOG)
<<<OLD
4. BACKLOG (append only): the `invite_code` reply not wiped in the client's `Value`;
OLD>>>
<<<NEW
4. BACKLOG (append only): the `invite_code` reply not wiped in the client's `Value`; `app.js:46`'s "Linked (placeholder)" in `#program` whenever `connected` is true, before the check words match (an `app.js` line, outside every partition of this round); the PC's tray line set to session-on by `session_start` (`service/mod.rs:1167-1169`) even when the `join_code` that follows is refused;
NEW>>>

### REPLACE 14 (F11: the "session left open" sentence is found at the code)
<<<OLD
The drafter did not find its text: FOR THE COORDINATOR 9.
OLD>>>
<<<NEW
Its text is a tray `Line`: `Line::SessionLeftOpen`, `service/state.rs:89` [@W], set at `service/mod.rs:546`, `:638`; not a page text (second reader). A Mac with such a session gets `session_active` at the press (lk-j8). See the RULED section, point 9.
NEW>>>

### REPLACE 15 (F12: a single list word can sit in a file by chance; scan the code's own forms)
<<<OLD
its three words in no output and no file; (iii) the code an `invite_code` answers: its three words in no file under the inviter's run folder
OLD>>>
<<<NEW
the code whole and its words joined `w1-w2-w3` in no output and no file, and each word alone in no file that did not hold it before the request (the run folder scanned before and after: a list word is an ordinary English word and may sit in a path or a log by chance); (iii) the code an `invite_code` answers: the same three scans under the inviter's run folder
NEW>>>

### REPLACE 16 (F14: the model's standing rule on a second reader's addendum)
<<<OLD
- **STATUS** at least every 20 minutes while you work.
OLD>>>
<<<NEW
- **STATUS** at least every 20 minutes while you work. A second reader's findings may reach you as an addendum marked unverified by the coordinator: where one contradicts the code, follow the code and say so in STATUS (model brief, RULED D).
NEW>>>

### REPLACE 17 (the coordinator's rulings, written as the RULED section)
<<<OLD
(empty until Friday rules)
OLD>>>
<<<NEW
Ruled by Friday, 2026-12-11, after reading this brief whole. Where a line above differs from this section, THIS SECTION WINS. The words above are the drafter's; a second reader's corrections are already in the text above.

**A. FOR THE COORDINATOR TO RULE, point by point (each as the draft recommends).**
1. A new `apps/desktop/src-tauri/src/link.rs` and the one `pub mod link;` line in `lib.rs`: granted.
2. `tests/wz_words.rs`: LINK-UI changes the one placeholder array, line 302 at `00e5f63` (`    if at != ["6", "7"] {` → `    if at != ["7"] {`), and NOTHING else in that file (the comment at `:293` stays as it is), and removes screen 6's "Words to come (lane WIZARD-WORDS)" (`index.html:70`). The scope check's pattern gains `|apps/desktop/src-tauri/tests/wz_words\.rs$`. In the forbidden-set form the `wz_*` glob's only permitted hit is `wz_words.rs`, and `git -C '<worktree>' diff {{BASE}}...HEAD -- apps/desktop/src-tauri/tests/wz_words.rs` must show exactly one `-` line and one `+` line, the two above (quote it in STATUS). If the WIZARD fix round has moved that line at `{{BASE}}`: `STOP Q1`.
3. One press on the Mac: `cmd_invite_code` calls `session_start`, then `invite_code`; the order and the address comparison are in Rust (R3, lk-a4).
4. One sentence for every `invite_refused` (R5 lk-j4); the client keeps carrying no daemon text; the finer messages go to BACKLOG (append).
5. The bare IPv4 form only when the url is exactly `wss://<dotted IPv4>:7443/v1` (R4 lk-a1); any other url shown whole.
6. The owner presses "Show the check words" on each machine (R7); `link.js` never presses it.
7. `as_short_code_is_inert.rs`: content replaced at the same path, with its anti-mutant rules kept (the M-8 closure whole, and the needles of R8 (g)), and with R8's additions (a) to (g).
8. No CSS: existing classes only; a needed style is `STOP Q3`.
9. The "session left open" sentence is `Line::SessionLeftOpen`, `service/state.rs:89` at `00e5f63`, a tray line. Quote it from `{{BASE}}` in STATUS. If it is still not a page text, nothing is built for it. If at `{{BASE}}` it has become a page text: `STOP Q3`.
10. No fetch by you, ever. The merge-in is the named SHA of the coordinator's addendum, after `READY FOR MERGE-IN LINK-UI` (section 5, Final). `READY FOR QA LINK-UI` comes only after that merge and the whole suite green again.
11. The screen texts are the drafter's (and the second reader's for R6's Mac rules and the check's labels), each a `pub const` in `link.rs`, so a reword is one line; the owner reads them at the click-through (OWNER ITEM 2).

**B. OWNER ITEM 1 (the long-line boxes): build b.** The boxes stay under the CLOSED disclosure after the code fields, with the summary reworded to "If the code does not work: the long line"; `ui/app.js` is not touched; the replacement test pins the new summary and the closed state. The owner is asked on a card. If he rules a, an addendum grants `app.js` removal-only lines; until then, do nothing for a.

**C. Reading rules.** Your pane may compact: re-read this brief and your STATUS whole after any compaction and say so. STATUS is updated at least every 20 minutes while you work.
NEW>>>

## NOT READ / NOT ESTABLISHED (second reader)

- NOT READ: `ui/claude.js` and `ui/setup.js` (their top-level names, for F5; the fix is the harness, whatever the names); `ui/app.css`; `service/session.rs:87-127` (the draft's no-seal-on-a-waiting-code claim, taken as the draft says); `coagent-daemon/src/link.rs` (`mailbox_join_nameplate`, own_candidates' url); `as_daemon/mod.rs` past its function list; `tray.rs`; README; the WIZARD check verdict and the fix round's content; STATUS files; `gate_APP_FIX_verdict.md:245-246`; CLARIFICATIONS; `docs/DAEMON.md` beyond the rows at `:196-197` and the headings found by search.
- NOT ESTABLISHED:
  - that the Mac daemon's `invite_code` `relay_url` is byte-equal to the relay banner's url that `session_start` answers on the real Mac. `engine.rs:1915` takes `relays[0].url`, and `convener_relays` → `own_candidates` (`:1683`) was not followed. A test through the real service (`sv_support`, `Listen::Fixed`) would settle it; no lk test the draft names runs both steps on a real service;
  - how long the "done, not yet connected" moment lasts on a home network (F1's 60 s bound is my number, a coordinator point);
  - that M-1's cut leaves the Mac's `connected` false forever (reasoned from `engine.rs:18-19`, not run);
  - whether `coagent_ipc::recv_json_line`'s buffer is wiped;
  - whether Tauri logs invoke arguments or return values in any build.
- Every OLD text above was counted against the draft with an exact-substring count before this file was finished; each occurs once.
