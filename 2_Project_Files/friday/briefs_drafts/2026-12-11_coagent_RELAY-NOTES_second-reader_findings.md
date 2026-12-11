SECOND READER, lane RELAY-NOTES, 2026-12-11. Text under read: `2026-12-11_coagent_RELAY-NOTES_brief_DRAFT.md` (50568 bytes, `wc -c`, RAN). Base read: `git ls-remote origin main` gave `d3f9f3fcc06c6a77828f3a506d6f3674ecfc266c` (RAN), equal to the commission's base. Every product line cited below was read with `git show d3f9f3f:<path>` or `git grep` at that commit. I did not write the draft and owe its drafter nothing.

# Findings, in order of weight

**F1. NO GO / STOP: A1 asks for a bystander on the same channel as one receiver and seven senders; a channel has eight slots.** `MAX_SLOTS: u8 = 8` (`crates/coagent-relay/src/limits.rs:15`), `SLOTS = MAX_SLOTS` (`frame.rs:23`). Item 0 (3) says "up to 7 senders" and A1 (a) wants "a bystander on the same channel": that is nine slots. A cold seat either stops or silently drops a sender. Fix: six senders (slots 1 to 6), receiver slot 0, bystander slot 7 (REPLACE 1, 2).

**F2. NO GO: the N26 test as drafted stays GREEN under its own red row M124, so the row reports STILL GREEN.** The draft plants a leftover in a folder with no identity file, sets the folder 0500 and calls `load_or_create`. Under M124 (the removal error ignored, `identity_file.rs:397`), the start goes on to `create`, whose `create_new` fails in the 0500 folder (`identity_file.rs:436-441`): the start is still refused, the leftover is still there. Both assertions hold under the mutant. The third assertion ("no removed line is printed") cannot be made in-process: the line goes to standard error (`:405-409`). Fix: create a valid identity file first. The mutant then loads it (`:492-493`, `Outcome::Loaded`) and the test goes red. Assert the error text names `remove the leftover temporary file` (REPLACE 4).

**F3. STOP: A4 (a)'s first test contradicts the rule the coordinator ruled.** The test says "a start with `RELAY.IDENTITY` removes `.relay.identity.tmp-1-2`". The ruled rule removes a case-variant leftover only when both spellings exist and share an inode. Cleanup runs BEFORE the file is looked up or created (`identity_file.rs:491` against `:492-502`). So in a folder holding only the leftover, nothing confirms it and it must be KEPT. The test as written would go red at the head. Also, M126's red test ("a case-variant leftover belongs to a DIFFERENT existing file") cannot be built on a case-insensitive file system, where two spellings are one file. The worktree's file system is probably that kind (APFS default, verdict R2-6). The "no file exists" case is a red test that works on both kinds (REPLACE 7, 9).

**F4. NO GO risk: the R-4 fix as drafted edits `is_temp_name_of`, which a FORBIDDEN test pins by its `&str` signature.** `pub fn is_temp_name_of(candidate: &str, name: &str)` (`identity_file.rs:339`) is called by `the_leftover_pattern_is_exact` in `crates/coagent-cli/tests/identity_file.rs:303-321`. Section 4's "used as follows" list does not include that file. If the signature moves to bytes, that test breaks. Fix: keep it, and add a private byte matcher.
- **Anchors.** The fix adds a `symlink_metadata` and an `is_file` check inside `remove_leftovers`. The natural spellings `match fs::symlink_metadata(path) {` (M90, `run.py:207-208`) and `if !ft.is_file() {` (M112, `run.py:261-262`) are run.py anchors that must occur exactly once (`run.py:302-304`). A second copy turns those rows into PROBLEM. The draft says "keep every anchor byte-identical" but not "do not duplicate one".
- **README.** Under (a), the README "Known limits" bullet `:86-88` ("does not remove that file's leftovers; they stay until a start uses the original spelling") becomes false. The draft only says what happens to it under (b) (REPLACE 7).

**F5. R-4 fix safety (asked): no path removes or damages a key file it should keep, provided the rule is written as REPLACE 7 writes it.** REASONED from `identity_file.rs:351-415`, `:417-464`, `:466-506`:
- Only entries whose names have the temporary shape `.<B>.tmp-<d>-<d>` are ever removed. The identity file at `path`, and the other spelling `dir/<B>`, never have that shape, so neither can be removed.
- A kill during cleanup leaves some leftovers removed and some kept; it never touches the identity file.
- A kill during create, before the link: the temporary file holds a key that was never published (the banner prints after `Relay::start`, `relay_cmd.rs:179-189`). Removing it loses nothing.
- A kill after the link and before the temporary name is dropped (`:447-462`): the temporary file is a second name of the identity file's inode. Removing it leaves the identity file.
- A symbolic link at either spelling: with `symlink_metadata` and "both regular files" required, the link's own inode differs from the file's, so the leftover is kept. With following `metadata`, a link `relay.identity -> RELAY.IDENTITY` would confirm, which is harmless but looser. REPLACE 7 requires `symlink_metadata`.
- Two spellings that are two files (a case-sensitive file system): different inodes, so the leftover is kept.
- Two spellings hard-linked to one file: confirmed, so the leftover of `relay.identity` is removed. A start under that spelling would remove it today anyway.
- Remaining race: the other spelling swapped between the inode check and the removal. That needs write access to the user's own 0700 folder; not a new exposure.
- What the fix still misses: names differing in a non-ASCII letter's case or in Unicode normalisation. ASCII case folding does not cover them. This must be said in the README (REPLACE 7).

**F6. The R-1 ruling is right, but one detail it carries is wrong at the code: blind acknowledgements are the wrong first design for A1.**
- The draft's receiver "never polls its reading side but sends a `ChanAck` for every sequence number". The server reads a connection's incoming frames only between writes: `Conn::run` is one `select!` loop, and a write is awaited inside its branch (`crates/coagent-relay/src/server.rs:476-517`, `:496`). So once the write toward the receiver stalls, its acks are not read.
- Blind acks are exactly what lets queued bytes outlive their pair-buffer entries (the comment at `state.rs:57-61`), i.e. what re-opens the queue path W-4 wants shut.
- With NO acknowledgement, every frame queued toward the receiver is still in a pair buffer. So the queue is bounded by (senders × `pair_max_bytes`), and `Limits::validate` already requires `out_queue_bytes ≥ 7 × pair_max_bytes` and `out_queue ≥ 7 × pair_max_frames + 64` (`limits.rs:199-207`). The queue path is then excluded by construction [REASONED; byte size of a queued item against a buffered one not compared].
- The receiver can be made unable to read at all with the existing public `RelayConn::into_raw_tls()` (`client.rs:493-496`). That settles W-6's open question without a measurement.
- The draft also omits the third queue cut: the item count, `tx.try_send` (`state.rs:132`), sized by `out_queue`. It raises only the two byte caps.
- BACKLOG `:155` says the M1-RELAY seat found "loopback socket buffers are too large to stall a write in a bounded test" ([CF], not re-measured). Item 0 (3) should therefore step `pair_max_bytes` up, with the fields `validate` ties to it, and respect `channel_max_bytes` (64 MiB default, `limits.rs:23`).
- REPLACE 1 does this. **Coordinator: please confirm the order (no acknowledgement first, blind acknowledgements second). It refines R-1 (a) and does not change it.**

**F7. A1 (c) can be settled now: the relay exposes no queue figure.** `StatsSnapshot` (`server.rs:115-128`) has connections, channels, buffered frames and bytes, routed counts, tracked addresses and cuts, but no queued bytes. `ConnHandle::queued_bytes` (`state.rs:119-122`) cannot be reached from `RelayHandle`. The draft's hedge becomes a fixed statement (REPLACE 3).

**F8. Flake and hang (asked).**
- *Hang: low.* `wait_until` gives up at 10 s (`tests/common/mod.rs:48-59`). `RelayHandle::shutdown` waits at most 3 s per task (`server.rs:266-274`). `Drop` aborts tasks (`:277-284`). So M122 (3600 s timeout) turns the test red in about 10 s and does not hang run.py's 900 s cargo call. The one hang path is an unbounded client await in the new file (for example a sender's `send_data` with nobody draining that sender). REPLACE 2 bounds every await.
- *Flake: real.* Three sources:
  - (i) `write_timeout: 500 ms` while A1 (b)'s honest reader runs on a machine with several seats. One scheduling stall over 500 ms and the honest reader is cut: (b) red with no bug.
  - (ii) A1 (a) asserts "within write_timeout plus a bound you measured". A bound measured on a quiet run, asserted under load, is a flake.
  - (iii) Senders that never read their own side can, in principle, become slow readers themselves. That adds `slow_reader` cuts that are not the receiver's.
- REPLACE 1 and 2: `write_timeout` 2 s, only the 10 s ceiling asserted (times quoted, not asserted), senders drain their side and stop at their first `full`, the file's tests run one at a time.

**F9. FROZEN list incomplete (asked; read `apps/desktop/src-tauri/src/service/relay.rs`, `mod.rs:1305-1350` and `crates/coagent-daemon/src/relay_child.rs` at `d3f9f3f`).** Missed:
- (a) The daemon cuts the port out of the url: the text after the last `:` up to the first `/`, parsed as `u16` (`relay_child.rs:397-401`). So the `url:` form `wss://<addr>:<port>/v1` (`server.rs:237-240`) is load-bearing.
- (b) The daemon hands the fingerprint text to `Fingerprint::from_str` WITHOUT trimming (`relay_child.rs:367-368`; the app trims, `relay.rs:62-63`). Trailing text on the `fingerprint:` line would break the daemon only.
- (c) The guard's own stdout line `relay-guard: relay pid <n>` is parsed by the daemon (`:363-364`). The relay's stdout is inherited by the guard (`:634`), and the guard passes the relay's exit code on (`:671`).
- (d) The app SIGKILLs a relay that does not stop in 5 s (`relay.rs:304-319`), and at every app start reaps a relay left by a killed app the same way (`reap`, `:339-371`). So "killed while creating the identity file" is a normal app path, and the next start's cleanup (`identity_file.rs:491`) is what clears it. That is directly relevant to R-4.
- (e) The app copies every stdout line to `relay.out` (`relay.rs:262-264`).
- (f) The public API "the daemon uses (Z2's list)" covers only identity items. The daemon's source also uses `client::{Candidate, connect_candidates, connect_learning_pin, RelayConn, ServerEvent}`, `frame::{decode_data, encode_client, encode_data, encode_server, from_hex, MailboxRef, SlotUpdate}`, `ChanId`, `ClientFrame`, `ErrorCode`, `ServerFrame`, `Token`, `TokenHash`, `Fingerprint`, `limits::MAX_FRAME_BYTES` (`engine.rs:40-41`, `:2885`, `link.rs:13-15`, `:109`, `:284`, `:540`). Twenty daemon test files name `coagent_relay` (`git grep -c`, RAN). The app crate names none directly (same grep, no `apps/` hit).
- Minor: the banner is `relay_cmd.rs:31-58` and the stop hint `:61-70` (the draft says `:31-63`).
- REPLACE 12, 13, 14.

**F10. A3 cannot be done inside "`USAGE` lines `:20-21` only".**
- The O-1 sentence is about 150 characters longer than the old one. The old one already wraps across `args.rs:20-21` and README `:49-50`, so the paragraph must be re-wrapped (USAGE `:17-22`, README `:46-52`).
- The pinned test folds every run of whitespace to one space (`identity_cli.rs:762-763`). The new pinned string must be written in folded form, and the three other pinned strings (`:766-768`) must still match after the re-wrap.
- REPLACE 6, 11.

**F11. M123's mutation is not executable as written** ("compare the line with its trailing `\r\n` folded to `\n`" gives no anchor). `if line == IDENTITY_BLOB_HEADER {` occurs once in `tls.rs` (`grep -c -F`, RAN: 1; control: `IDENTITY_BLOB_HEADER` 7). REPLACE 8 gives anchor and replacement. The other anchors were checked by count (RAN):
- M122's `match tokio::time::timeout(self.sh.limits.write_timeout, self.ws.send(m)).await {`: 1 (control: `write_timeout`, 2).
- The neighbour `self.kill.trigger(CutReason::SlowReader);`: 1 in `state.rs` (control: `CutReason::SlowReader`, 3).
- M124's `failed = Some(io_err("remove the leftover temporary file", p)(e));`: 1.
- M125's `bytes_read: counter.load(Ordering::SeqCst),`: 1.
- M124 compiles: an unused `e` and an unneeded `mut` are warnings, and there is no `deny(warnings)` in `lib.rs:5` or the workspace lints (`Cargo.toml:67-68`) [REASONED].

**F12. The N33 test as drafted races under load.**
- The byte count is read when the deadline passes (`identity_stdin.rs:109-112`). With 300 ms on a loaded machine, the reading thread may not have handed out N bytes yet. Expected N, got less: a flake, not a bug.
- `read_to_end` may offer small buffers, so the reader must hand out `min(left, buf.len())` per call.
- REPLACE 5: deadline 2 s, the whole call inside a 10 s timeout.

**F13. Settled: the heavy-run counter does not see this lane's heavy runs.** `heavy_runs.sh:23` matches only command lines beginning `bash scripts/(check|red-controls-*|test-daemon|test-p1p|windows/build).sh` or `bash crates/coagent-<x>/red-controls.sh`. Neither `python3 crates/coagent-relay/red-controls/run.py` nor `cargo test` is counted. The relay has no such script (`ls-tree crates/coagent-relay/`, RAN), and `scripts/**` is forbidden. Other seats cannot see this seat's runs (REPLACE 15). **For the coordinator:** accept that, or arrange a counted wrapper in another lane.

**F14. FOR THE COORDINATOR: STOP Q1 and the protected list name paths that other lanes hold this round.**
- The cut check (draft line 3) STOPs if `git diff d3f9f3f origin/main` touches `Cargo.toml Cargo.lock`, `apps/desktop/src-tauri/src/service` or `crates/coagent-daemon/src/relay_child.rs`. Those are SCANNER-WIRE's lock, the app lanes' ground and DAEMON-LEFTOVERS' file.
- The protected sha256 list (draft lines 108-123) includes `Cargo.lock`, `relay_child.rs`, `service/relay.rs` and `apps/desktop/Cargo.lock`.
- If any of those lanes merges before this seat cuts, the seat stops at Q1, or fails its protected check, although its own ground is unchanged.
- Options: (a) keep it (a stop costs nothing built); (b) cut from `d3f9f3f` itself rather than `origin/main`; (c) STOP only on the two owned crates, and for the others quote the diff and STOP only if it touches a FROZEN item. I recommend (b) for this round, since a merge-in addendum follows the check anyway. No replace block: this is the coordinator's choice.

**F15. Standing rules against the model (`2026-11-29_coagent_GATE-BIND_brief.md` `:3`, `:158-171`, `:180-187`, `:222-224`, read).**
- The draft dropped, and its GATING RULES COPIED does not declare:
  - the redaction line's "(plain, backslash-escaped, URL-encoded, slug)";
  - the stop-bounds line's "a question written anywhere else is not seen";
  - Final's "(never an amend, never a force push)";
  - PARALLEL SEATS' "The seats share no mailbox; each reads only its own brief".
- REPLACE 16, 17, 18, 23 restore them.
- The first paragraph's worktree, cut, upstream-must-fail, ancestor check and STATUS last-line forms match the model's `:3` with the lane names changed.

**F16. Small, each a cold-seat guess.**
- (a) `crates/coagent-relay/red-controls/OUTPUT.txt` is under OWNED but not addressed. It is a 2026-11-17 record holding M119 and M120 but not M121 (`grep -c`, RAN: 2 of the 3 ids; control M01/M02: 2). Say it stays untouched (REPLACE 11).
- (b) Section 6's frozen-interface run uses "the app's argument form" on a loopback address. Name port 0, not 7443 (REPLACE 24).
- (c) Final (d) says A4 (a)'s tests fail at the base "with the matching survivor planted". They fail at the base unplanted (REPLACE 20).
- (d) Final (c)'s row count must be base + 5 now that R-4 is (a) (REPLACE 19).
- (e) R-9 ruled (a): A6's M0-OUTCOMES clause goes (REPLACE 10).

**F17. Part Z (G23) is inert until the coordinator's word (asked): confirmed by reading.**
- Its heading says NOT in this round (draft line 86).
- Section 4 lists its files "on the addendum only" (line 97).
- Part A's blob-equal list keeps `tls.rs`, `identity_stdin.rs`, `relay_cmd.rs` and both `Cargo.toml` equal (line 125). The protected list keeps `Cargo.lock` (line 109).
- Final counts no Part Z row.
- The landing lists the wipe as a remaining limit (line 178).
- R-4 (a) owns `identity_file.rs`, but only `remove_leftovers` and a new matcher; Z2's lines `:307-310` are outside it.
- Z1's lock arithmetic checks out: `coagent-cli` and `coagent-relay` dependency lists at `Cargo.lock:224-231` and `:330-344`, with `zeroize` sorting last in both (RAN, read); `zeroize 1.9.1` locked at `:1538-1542`. Neither tree test forbids `zeroize` (`hygiene.rs:148-156`, `cli.rs:351-358`, read).

**Checked and true** (no change needed):
- W-2's commit list was not re-run. W-3's lines are true: `relay.rs:202-213`, `:216-218`, `relay_child.rs:622-630`.
- W-4: `server.rs:538-544`, `:585-591`, `state.rs:130-136`.
- W-5: `limits.rs:90-134`, `:186-222`, `server.rs:376-378`.
- W-9: `identity_cli.rs:753-780`, `:1242-1244`.
- W-10's M87 anchor: `run.py:199-200`.
- W-11: `run.py:300-301`, `:332-334`.
- BACKLOG 2267 lines, and the W-1 line numbers 153-157, 530-569, 794-798 (RAN).
- `blob_header` gives `UnknownVersion` for a CR LF v3 line (`tls.rs:310-327`).
- The N26 0500 way passes `check_parent` (`identity_file.rs:240-246`).
- `read_blob`'s pattern lines (`tests/identity_file.rs:221-241`).

# Replace blocks

### REPLACE 1 (F1, F6, F8: six senders, no-acknowledgement receiver first, every queue cut sized, write timeout 2 s)
<<<OLD
3. **The stall figure (unmeasured; it decides A1's sizes).** In a scratch test (not committed), with `Limits { write_timeout: 500 ms, out_queue_bytes and out_queue_total_bytes large (e.g. 256 MiB), byte and frame budgets raised so no budget cut fires, ..default }`: one receiver attached that never polls its reading side but sends a `ChanAck` for every sequence number its senders used; up to 7 senders sending frames of `max_frame_bytes`. Measure, five runs: the bytes pushed before the first `slow_reader` cut, the time to the cut, and that `relay.stats()` shows no other cut reason. Also establish that a held `RelayConn` that only `send`s does not read (W-6): if it does, build the stalled receiver from `tokio-tungstenite` directly in the test (an existing dependency, no new crate). If no stall happens within 64 MiB pushed or 20 s, write the figures and `STOP Q2` (do NOT fall back to a test-only transport or to editing `server.rs`).
OLD>>>
<<<NEW
3. **The stall figure (unmeasured; it decides A1's sizes).** In a scratch test (not committed), over the real relay (`tests/common/mod.rs` `start`, `make_channel`, `attach`).
   - **Receiver.** Slot 0, attached with `attach`, then turned into its raw TLS stream with `RelayConn::into_raw_tls()` (`client.rs:493-496`) and held: NEVER read, never written. This settles W-6 by construction: no WebSocket layer is left that could read.
   - **Senders.** Slots 1 to 6: SIX, not seven. A channel has 8 slots (`limits.rs:15`, `frame.rs:23`), and slot 7 is A1's bystander. Each sends frames of `max_frame_bytes` to slot 0 until its first `error full`. Each drains its own incoming side (`next_error`, bounded), so no sender becomes a slow reader itself. Nobody sends an acknowledgement.
   - **`Limits`.** Keep every relation of `Limits::validate` (`limits.rs:186-222`); the test asserts `validate()` is `Ok`.
     - `write_timeout` 2 s.
     - `pair_max_bytes` = P: the default 2 MiB first, then 4 and 8 MiB, until a stall is seen.
     - `out_queue_bytes` ≥ 7 × P, and `out_queue_total_bytes` ≥ `out_queue_bytes`.
     - `out_queue` ≥ 7 × `pair_max_frames` + 64. The item count (`state.rs:132`) is the third way the queue cuts, beside the two byte caps.
     - `channel_max_bytes` ≥ 6 × P + 4 × `max_frame_bytes` (default 64 MiB, `limits.rs:23`).
     - `total_buffer_bytes` left at its default unless 6 × P exceeds it.
     - Byte and frame budgets, per connection and per address, raised so no budget cut fires. Every connection comes from 127.0.0.1, so the per-address budgets carry all six senders.
   - **Why the queue cannot cut.** With no acknowledgement, every frame queued toward the receiver is still in a pair buffer. So that queue is bounded by 6 × P, which `validate` already keeps under `out_queue_bytes` (`limits.rs:205`) [DR].
   - **Measure**, five runs per P tried:
     - the bytes accepted before the first `slow_reader` cut;
     - the time from the first send to the cut;
     - that `relay.stats()` shows exactly one `slow_reader` cut and no other cut reason.
   - **Why P is stepped.** BACKLOG `:155` says an earlier seat found loopback socket buffers too large to stall a write in a bounded test ([CF]).
   - **Second variant: blind acknowledgements (W-6).** Tried ONLY if no P up to 8 MiB stalls. The server reads a connection's incoming frames only between writes (`server.rs:476-517`, the write awaited inside its branch at `:496`). Blind acknowledgements also let queued bytes outlive their buffer entries (`state.rs:57-61`), i.e. they re-open the queue path. Under this variant, set `out_queue_bytes`, `out_queue_total_bytes` and `out_queue` to 256 MiB, 256 MiB and 1 000 000.
   - **Stop.** If neither variant stalls within 64 MiB accepted or 20 s, write the figures and `STOP Q2`. Do NOT fall back to a test-only transport or to editing `server.rs`.
NEW>>>

### REPLACE 2 (F1, F8: the bystander's slot, timing quoted not asserted, every await bounded, tests serialised)
<<<OLD
  - (a) a receiver that stops reading while its senders keep sending is cut as `slow_reader` within `write_timeout` plus a bound you measured and quote; its connection count drops by one; the relay keeps serving: a bystander on the same channel and a fresh connection still exchange a frame after the cut.
OLD>>>
<<<NEW
  - (a) A receiver that stops reading while its senders keep sending is cut as `slow_reader`.
    - Its connection count drops by exactly one, and `relay.stats()` shows exactly one `slow_reader` cut and no other cut reason.
    - The relay keeps serving after the cut. The bystander (slot 7 of the same channel; six senders, Item 0 (3)) and one sender exchange a frame. Two fresh connections attach to a second channel (`make_channel` with another id) and exchange a frame.
    - **Timing.** The time from the first send to the cut is QUOTED in STATUS (twenty runs, Final (b)). The test asserts only that the cut comes within `wait_until`'s 10 s (`tests/common/mod.rs:48-59`). No lower bound and no tight upper bound is asserted: the machine runs several seats, and a tight bound is a flake.
    - **No hangs.** Every await on a client in the file is bounded (`recv_timeout` or `tokio::time::timeout`), so a mutant can only fail the test, never hang it. `relay.shutdown()` is bounded already (3 s per task, `server.rs:266-274`).
    - **One at a time.** The file's tests run serially: each holds one `static` `tokio::sync::Mutex`, or one test function runs (a) then (b). Two copies pushing tens of MiB at once is the load that would flake (b).
NEW>>>

### REPLACE 3 (F7: the relay exposes no queue figure; settle the hedge)
<<<OLD
  - (c) the path is the timeout's: `relay.stats()` shows the queued bytes toward the receiver stayed under `out_queue_bytes` [assert what you can observe; if the relay exposes no such figure, say so and rely on the mutation pair of A5].
OLD>>>
<<<NEW
  - (c) The path is the timeout's. The relay exposes no per-connection queue figure to a black-box test: `StatsSnapshot` (`server.rs:115-128`) has none, and `ConnHandle::queued_bytes` (`state.rs:119-122`) is not reachable from `RelayHandle`. So nothing is asserted here. The proof is Item 0 (3)'s construction (no acknowledgement, so queued ≤ buffered ≤ 6 × P < `out_queue_bytes`) plus A5's pair (M122 red, the by-hand neighbour green). Say so in STATUS and in the BACKLOG resolution.
NEW>>>

### REPLACE 4 (F2: as drafted the N26 test stays green under M124; an existing identity file makes it red)
<<<OLD
  - N26: a leftover that cannot be removed refuses the start, is still there, and no "removed" line is printed. Way [DR]: plant a valid leftover `.<name>.tmp-1-2` (0600, yours), then set the folder to 0500 (no group or other bit, so `check_parent` passes, `identity_file.rs:227-248`), call `load_or_create`; `remove_leftovers` meets the failed removal (`:391-401`) and returns the error (`:411-414`). Restore 0700 in a guard. If the test runs as user id 0 the check cannot fail: skip with a printed reason and say so in STATUS.
OLD>>>
<<<NEW
  - N26: a leftover that cannot be removed refuses the start and is still there, and the identity file next to it is untouched. Way [DR]:
    1. Create a valid identity file in a 0700 folder of yours: `load_or_create` once, `Outcome::Created`. Record its bytes and `(dev, ino)`.
    2. Plant a valid leftover `.<name>.tmp-1-2` (0600, yours).
    3. Set the folder to 0500. It has no group or other bit, so `check_parent` passes (`identity_file.rs:227-248`).
    4. Call `load_or_create` again. At the base, `remove_leftovers` meets the failed removal (`:391-401`) and returns the error (`:411-414`).
    5. Assert: the call returns `Err`; its text contains `remove the leftover temporary file`; the leftover is still there; the identity file's bytes and `(dev, ino)` are unchanged.
    - **Why the existing file is needed.** With no identity file, a start whose removal error is ignored goes on to `create`. Its `create_new` fails in the 0500 folder (`:436-441`), so the start is refused either way and the test would stay green under M124. With the file present, the mutant loads it (`:492-493`, `Outcome::Loaded`) and the test goes red.
    - The "removed" line (`:404-410`) goes to standard error and is not asserted in this in-process test.
    - Restore 0700 in a guard that runs on panic. If the test runs as user id 0 the removal cannot fail: skip with a printed reason and say so in STATUS.
NEW>>>

### REPLACE 5 (F12: partial reads and a 300 ms deadline race under load)
<<<OLD
  - N33: the deadline message carries the true byte count: `read_blob` over a reader that hands out N bytes and then blocks, deadline 300 ms (the pattern of `crates/coagent-cli/tests/identity_file.rs:222-233`), answers `StdinError::Deadline { bytes_read: N }` and its text contains `(N bytes, then no end of file)` (`identity_stdin.rs:51-55`, `:110-112`).
OLD>>>
<<<NEW
  - N33: the deadline message carries the true byte count.
    - **The reader.** It hands out N bytes in total, then blocks for good (the pattern of `Silent`, `crates/coagent-cli/tests/identity_file.rs:221-241`). Each `read` returns at most `min(left, buf.len())`, because `read_to_end` may offer small buffers. Take N between 1 and `IDENTITY_BLOB_MAX`, e.g. 1000.
    - **The call.** `read_blob` with a 2 s deadline, the whole call inside a 10 s `tokio::time::timeout`. Not 300 ms: the counter is read when the deadline passes (`identity_stdin.rs:109-112`), and on a loaded machine the reading thread may not have run within 300 ms.
    - **Assert.** It answers `StdinError::Deadline { bytes_read: N }`, and its text contains `(N bytes, then no end of file)` (`identity_stdin.rs:51-55`).
NEW>>>

### REPLACE 6 (F10: the new sentence needs the paragraph re-wrapped, and the pinned string must be in folded form)
<<<OLD
In `USAGE` (`crates/coagent-cli/src/args.rs:20-21`) and the CLI README (`crates/coagent-cli/README.md:49-50`), replace
OLD>>>
<<<NEW
In `USAGE` (`crates/coagent-cli/src/args.rs:17-22`, the "What is checked" paragraph, re-wrapped to its present indent and width) and the CLI README (`crates/coagent-cli/README.md:46-52`, the same paragraph, re-wrapped), replace
NEW>>>

### REPLACE 7 (F3, F4, F5: A4 (a) as ruled: the exact rule, the public matcher kept, the anchors not duplicated, tests that agree with the rule, the README limit rewritten)
<<<OLD
  - (a) Case-insensitive names (BACKLOG `:555-559`; verdict R2-6). If R-4 is (a): in `remove_leftovers` (`identity_file.rs:353-415`) and `is_temp_name_of` (`:339-349`), compare names as bytes (`OsStrExt::as_bytes`), not through `to_string_lossy` (`:360`, `:365`); and treat an entry whose base name equals `name` ignoring ASCII case as a leftover of `path` ONLY when `dir/<that base>` and `path` both exist and have the same `(dev, ino)` (the file system says they are one name). Every other rule of the function unchanged (the checks `:375-386`, the report `:404-410`, the refusal on a suspicious leftover). Tests: on the machine's file system as Item 0 (5) found it, both outcomes asserted: case-insensitive → a start with `RELAY.IDENTITY` removes `.relay.identity.tmp-1-2`; case-sensitive → it creates a second file and keeps the leftover; plus a non-UTF-8 pair on a file system that accepts such names (APFS refuses them, verdict R2-6: then say so). If R-4 is (b): no code; README "Known limits" `:86-88` stays; the BACKLOG entry gets the appended "stated limit" resolution.
OLD>>>
<<<NEW
  - (a) Case-insensitive names (BACKLOG `:555-559`; verdict R2-6). **RULED R-4 (a): fix it.**
    - **Bytes.** In `remove_leftovers` (`identity_file.rs:353-415`), compare names as bytes (`OsStrExt::as_bytes` on `path.file_name()` and on each entry's `file_name()`), not through `to_string_lossy` (`:360`, `:365`). Do it with a new PRIVATE byte-level matcher.
    - **Keep the public matcher.** `pub fn is_temp_name_of(candidate: &str, name: &str)` (`:339-349`) keeps its signature and behaviour; it may call the new matcher. `the_leftover_pattern_is_exact` (`crates/coagent-cli/tests/identity_file.rs:303-321`, a file this lane may not edit) calls it with `&str`.
    - **The case-variant rule.** Take an entry shaped `.` + B + `.tmp-<digits>-<digits>`, where B equals the file name ignoring ASCII case but is NOT byte-equal to it. It is a leftover of `path` ONLY when all three hold:
      - `fs::symlink_metadata(dir.join(B))` and `fs::symlink_metadata(path)` both succeed;
      - both are regular files;
      - their `(dev, ino)` are equal.
      In every other case (either name missing, either a link or not a regular file, different inodes, any error), the entry is not a leftover of `path`: skip it without examining or reporting it, and the start goes on as today.
    - **Exact names.** A byte-equal name is handled exactly as today, with no inode condition.
    - **Everything else unchanged.** The checks `:375-386` apply to a case-variant leftover too. The removal loop `:389-401`, the report `:404-410` and the refusal on a suspicious leftover are unchanged.
    - **Anchors.** The new code must not contain the text of any run.py anchor in this file: that row's anchor count would become 2 (`run.py:302-304`). In particular, write no second copy of any of these:
      - `match fs::symlink_metadata(path) {` (M90)
      - `if !ft.is_file() {` (M112)
      - `if (fmd.dev(), fmd.ino()) != (md.dev(), md.ino()) {` (M101)
      - `if let Some(why) = why {` (M109)
      - `if removed > 0 {` (M116)
      - `} else if left.uid() != uid {` (M117)
      - `} else if left.mode() & 0o077 != 0 {` (M118)

      Count every anchor of M84-M93, M101, M105, M106, M108, M109, M112-M114 and M116-M119 in the edited file by program (each exactly 1) and quote the counts.
    - **Tests** in `crates/coagent-cli/tests/rn_identity_notes.rs`. Each test first finds the file system's kind in its own scratch folder (create `a`, stat `A`), prints it, and asserts the outcome for that kind:
      - **T-a1** (both kinds). A start with `relay.identity` creates it. Plant `.relay.identity.tmp-1-2` (0600). Then start with `RELAY.IDENTITY`.
        - Case-insensitive: the leftover is gone; `Outcome::Loaded`; removed count 1; the identity file's bytes, `(dev, ino)` and fingerprint are unchanged.
        - Case-sensitive: the leftover is kept; `RELAY.IDENTITY` is created as a second file; `relay.identity` is unchanged.
      - **T-a2** (both kinds; M126's red test). There is NO identity file under any spelling. Plant `.relay.identity.tmp-1-2`. Start with `RELAY.IDENTITY`: the leftover is kept (no file confirms it), `RELAY.IDENTITY` is created, and nothing else in the folder changes. On a case-insensitive file system only, a second start with `RELAY.IDENTITY` now removes the leftover (the file now confirms it).
      - **T-a3** (case-sensitive only). `relay.identity` is a symbolic link to an existing `RELAY.IDENTITY`. A start with `RELAY.IDENTITY` keeps `.relay.identity.tmp-1-2`. On a case-insensitive file system the two names cannot coexist: say so and skip.
      - **Non-UTF-8.** A non-UTF-8 pair, only where the file system accepts such names. APFS refuses them (verdict R2-6): then say so.
    - **Words.**
      - The README "Known limits" bullet `:86-88` is false as written once this is built. Rewrite it to what was built: a start given the path in another letter case removes that file's leftovers when the file system confirms that the two spellings are one file. A name that differs in a non-ASCII letter's case or in Unicode normalisation is still not matched: its leftovers stay until a start uses the original spelling, which fails safe.
      - The "Bounds" row `:80` says names are compared as bytes, plus the confirmed case-variant rule.
NEW>>>

### REPLACE 8 (F11: M123 given an anchor that occurs once)
<<<OLD
  - `M123` N07: `blob_header` accepts the CR LF v3 line (mutation: compare the line with its trailing `\r\n` folded to `\n`). Red on A2's N07 test.
OLD>>>
<<<NEW
  - `M123` N07: `blob_header` accepts the CR LF v3 line.
    - Anchor: `if line == IDENTITY_BLOB_HEADER {`. It occurs once in `tls.rs` at `d3f9f3f` (RAN by the second reader). M94's anchor `let rest = blob_header(blob)?;` is a different line.
    - Replaced by `if line == IDENTITY_BLOB_HEADER || line == b"coagent-relay-identity v3\r\n" {`. In run.py's Python literal, write the backslashes doubled.
    - Red on A2's N07 test (`--test rn_identity_blob`).
NEW>>>

### REPLACE 9 (F3: M126's red test is one that exists on both kinds of file system)
<<<OLD
  - `M126` (only if R-4 (a)): the inode confirmation removed (any case-variant name removed). Red on a test where a case-variant leftover belongs to a DIFFERENT existing file. Opposite: the confirmed case removes.
OLD>>>
<<<NEW
  - `M126` (R-4 is ruled (a)): the inode confirmation removed, so every case-variant name of the pattern is taken as a leftover.
    - Red on T-a2: no file confirms the leftover, and it must be kept. T-a2 exists on both kinds of file system. A "different existing file" under the other spelling does not: a case-insensitive file system cannot hold one.
    - Opposite: T-a1's confirmed case removes the leftover (case-insensitive) and stays green.
    - The anchor is the confirmation condition you wrote; check by count that it is unique in the file.
NEW>>>

### REPLACE 10 (R-9 ruled (a))
<<<OLD
`docs/M0-OUTCOMES.md`: one appended paragraph with A1's measured stall figures, if the coordinator wants measurements there (R-9).
OLD>>>
<<<NEW
`docs/M0-OUTCOMES.md`: nothing. R-9 is ruled (a): the stall figures go in STATUS and the BACKLOG resolution only.
NEW>>>

### REPLACE 11 (F4, F10, F16 (a): OWNED as ruled; the re-wrap range; the public matcher kept; OUTPUT.txt untouched)
<<<OLD
`crates/coagent-cli/src/args.rs` (`USAGE` lines `:20-21` only); `crates/coagent-cli/README.md`; `crates/coagent-cli/tests/identity_cli.rs:769` (the one string of A3); `crates/coagent-cli/src/identity_file.rs` only if R-4 is (a) (`is_temp_name_of`, `remove_leftovers`);
OLD>>>
<<<NEW
`crates/coagent-cli/src/args.rs` (`USAGE` lines `:17-22` only, the A3 paragraph re-wrapped); `crates/coagent-cli/README.md`; `crates/coagent-cli/tests/identity_cli.rs:769` (the one string of A3); `crates/coagent-cli/src/identity_file.rs` (R-4 ruled (a): `remove_leftovers` and one new private matcher; `is_temp_name_of` keeps its signature and behaviour); `crates/coagent-relay/red-controls/OUTPUT.txt` stays untouched (a record of an earlier run, M01-M120; not this lane's to refresh);
NEW>>>

### REPLACE 12 (F9 (a)-(c): the daemon's two load-bearing parses and the guard's own line)
<<<OLD
- The daemon's relay guard (`crates/coagent-daemon/src/relay_child.rs`): arguments `relay --listen <addr> --status-secs 0 --identity-stdin` (`:622-630`), environment cleared, working folder `/`, the blob on piped standard input then closed; it reads stdout for `url: ` and `fingerprint: ` (parsed by `Fingerprint::from_str`) within 10 s (`:356-379`); the 5 s standard-input deadline (`identity_stdin.rs:23`).
OLD>>>
<<<NEW
- The daemon's relay guard (`crates/coagent-daemon/src/relay_child.rs`):
  - Arguments `relay --listen <addr> --status-secs 0 --identity-stdin` (`:622-630`); environment cleared, with no `PATH` at all; working folder `/`; the blob on piped standard input, then closed (`:649-652`).
  - The relay's stdout is inherited by the guard (`:634`). The daemon also reads the guard's own line `relay-guard: relay pid <n>` (`:363-364`), and reads stdout for `url: ` and `fingerprint: ` within 10 s (`:356-379`).
  - **The url parse is load-bearing.** The port is cut from the url as the text after its last `:` up to the first `/`, and must parse as a number (`:397-401`). So the `url:` line keeps the form `wss://<addr>:<port>/v1` (`server.rs:237-240`).
  - **The fingerprint parse is load-bearing.** The fingerprint text is handed to `Fingerprint::from_str` WITHOUT trimming (`:367-368`; the app trims, `relay.rs:62-63`). So the `fingerprint:` line carries nothing after the value.
  - The guard passes the relay's exit code on as its own (`:671`).
  - The 5 s standard-input deadline (`identity_stdin.rs:23`).
NEW>>>

### REPLACE 13 (F9 (f): the daemon uses far more of the relay's public API than Z2's list)
<<<OLD
- The public relay API the daemon uses (Z2's list): no signature, field visibility or enum variant changes.
OLD>>>
<<<NEW
- The public relay API: no `pub` item of `crates/coagent-relay/src/**` changes its signature, field visibility or enum variants. Part A changes no file there at all.
  - The daemon's source uses, beyond Z2's list: `client::{Candidate, connect_candidates, connect_learning_pin, RelayConn, ServerEvent}`, `frame::{decode_data, encode_client, encode_data, encode_server, from_hex, MailboxRef, SlotUpdate}`, `ChanId`, `ClientFrame`, `ErrorCode`, `ServerFrame`, `Token`, `TokenHash`, `Fingerprint`, `limits::MAX_FRAME_BYTES`, `TlsIdentity`, `IdentityBlobError` (every variant named, `store.rs:999-1006`) and `IDENTITY_BLOB_MAX`. Sources: `engine.rs:40-41`, `link.rs:13-15`, `:284`, `:540`, `relay_child.rs:38`, `store.rs:70`, `:613`.
  - Twenty daemon test files name `coagent_relay` (`git grep -c`, RAN by the second reader).
  - The app's crate names none directly.
NEW>>>

### REPLACE 14 (F9 (d), (e): the app kills its relay as a normal path, so the leftover cleanup is in that path)
<<<OLD
it makes the identity folder `<CoAgent>/relay` 0700 before starting (`mod.rs:1311-1317`).
OLD>>>
<<<NEW
it makes the identity folder `<CoAgent>/relay` 0700 before starting (`mod.rs:1311-1317`); it stops its relay with SIGTERM, then SIGKILL after 5 s (`relay.rs:304-319`), and at every app start it stops a relay left by a killed app the same way (`reap`, `:339-371`). So a relay killed while creating its identity file is a normal app path, and the next start's leftover cleanup (`identity_file.rs:491`) is what clears it. It copies every stdout line into `relay.out` (`relay.rs:262-264`).
NEW>>>

### REPLACE 15 (F13: settled; the counter does not see this lane's runs)
<<<OLD
Whether the counter recognises `python3 crates/coagent-relay/red-controls/run.py` as heavy: NOT ESTABLISHED (the drafter did not read the counter); say what it counted.
OLD>>>
<<<NEW
The counter does NOT see this lane's heavy runs. Its pattern (`heavy_runs.sh:23`, read by the second reader) matches only command lines that begin `bash scripts/check.sh`, `bash scripts/red-controls-*.sh`, `bash scripts/test-daemon.sh`, `bash scripts/test-p1p.sh`, `bash scripts/windows/build.sh` or `bash crates/coagent-<name>/red-controls.sh`. Neither `python3 crates/coagent-relay/red-controls/run.py` nor `cargo test` is counted, and this lane may not add a script. So other seats cannot see your runs: count before each, keep to one at a time, and write in STATUS when each starts and ends.
NEW>>>

### REPLACE 16 (F15: the model's spelling list restored)
<<<OLD
No person's name, account name, machine name, mail address, home path or workspace path, in any spelling, in any committed file or commit message.
OLD>>>
<<<NEW
No person's name, account name, machine name, mail address, home path or workspace path, in any spelling (plain, backslash-escaped, URL-encoded, slug), in any committed file or commit message.
NEW>>>

### REPLACE 17 (F15: the model's clause restored)
<<<OLD
**What wakes the coordinator:** the last line of your STATUS file.
OLD>>>
<<<NEW
**What wakes the coordinator:** the last line of your STATUS file; a question written anywhere else is not seen.
NEW>>>

### REPLACE 18 (F15: the model's clause restored)
<<<OLD
- (f) `git ls-remote origin relay-notes main` recorded. New commits only.
OLD>>>
<<<NEW
- (f) `git ls-remote origin relay-notes main` recorded. New commits only (never an amend, never a force push).
NEW>>>

### REPLACE 19 (F16 (d): R-4 is ruled (a))
<<<OLD
(base count + 4, or + 5 with R-4 (a))
OLD>>>
<<<NEW
(base count + 5: M122 to M126, R-4 being ruled (a))
NEW>>>

### REPLACE 20 (F16 (c): which test fails where)
<<<OLD
- (d) Each new test against its old self: A2's three tests and A4 (a)'s (if built) FAIL in a scratch tree at the base with the matching survivor planted (N07, N26, N33 as the verdict describes them) and PASS at your head.
OLD>>>
<<<NEW
- (d) Each new test against its old self:
  - A2's three tests PASS at the base unplanted, and FAIL in a scratch tree at the base with the matching survivor planted (N07, N26, N33: the mutations of M123, M124, M125).
  - On a case-insensitive file system, T-a1 and T-a2's second start FAIL at the base unplanted (the base does not match case variants) and PASS at your head.
  - T-a2's first start and T-a3 PASS at both.
NEW>>>

### REPLACE 21 (the coordinator's rulings written in; the options kept as the record)
<<<OLD
## 8. FOR THE COORDINATOR TO RULE (each with options and the drafter's recommendation)
OLD>>>
<<<NEW
## 8. RULED BY THE COORDINATOR (2026-12-11; the drafter's options are kept below as the record)
- **R-1: (a).** A black-box test against the real relay, with `Limits` set by the test. If Item 0 (3) produces no stall, `STOP Q2`. `Conn` is never made generic, and `server.rs` is not edited. Item 0 (3) tries the no-acknowledgement receiver first and blind acknowledgements second.
- **R-2: (b).** Parent only, closed as a stated limit by an appended BACKLOG resolution.
- **R-3: (a).** A stated limit, plus one README "Known limits" bullet (A4 (c)).
- **R-4: (a), fix it,** as A4 (a) states: byte comparison; a different-case leftover is removed only when the file system confirms by inode that both spellings are one file.
- **R-5: (a).** Tests only; no new error variant.
- **R-6: (a).** A source test of each key holder's type, plus a red row; the wipe stated as REASONED.
- **R-7: (a).** The coordinator's Part Z addendum names who writes the app lock's line; not this seat.
- **R-8: (a).** Left out, kept recorded.
- **R-9: (a).** STATUS and the BACKLOG resolution only.
- **O-1:** the lane builds the drafter's default; the owner sees it later.

### The drafter's options (record)
NEW>>>

### REPLACE 22 (O-1 ruled)
<<<OLD
The lane builds the default; the coordinator shows the two sentences (old, new) to the owner at landing.
OLD>>>
<<<NEW
The lane builds the default (ruled 2026-12-11); the coordinator shows the two sentences (old, new) to the owner at landing.
NEW>>>

### REPLACE 23 (the PARALLEL SEATS section as the coordinator gave it, plus the model's mailbox line)
<<<OLD
The coordinator fills this in: which lane holds `Cargo.lock` this round, and the other seats' worktrees and scratch prefixes. Shared: the heavy-run counter, and `BACKLOG.md` and `docs/M0-OUTCOMES.md` on different branches (the coordinator's merge-in addendum settles them). A `coagentd`, relay or test process you did not start is never yours to stop.
OLD>>>
<<<NEW
Other lanes build side by side this round. None of their ground is yours; each holds what is named here:
- **SCANNER-WIRE** holds the root `Cargo.lock` this round, and `crates/coagent-daemon/src/gate.rs`, the daemon's `Cargo.toml` and `build.rs` appends.
- **WIN-SECURITY:** `crates/coagent-ipc/**`, `crates/coagent-daemon/src/datadir.rs`.
- **DAEMON-LEFTOVERS:** `crates/coagent-daemon/src/engine.rs`, `relay_child.rs`, `link.rs`, `recovery.rs`, `invite.rs`. `relay_child.rs` is one of the two consumers section 4 freezes, and the frozen list is read at `d3f9f3f`. A change there is that lane's and the coordinator's merge-in, never yours to follow or to edit.
- **ROSTER-NOTES:** `crates/coagent-roster/**`.
- **AUDIT-NOTES:** `crates/coagent-audit/**`.
- **KNOWN-TOOLS:** `crates/coagent-policy/**`.
- **PAIR-HARDEN:** `crates/coagent-crypto/**`, `crates/coagent-proto/**`.
- **The app lanes:** `apps/desktop/**`, the other consumer section 4 freezes.

Each lane has its own worktree and scratch prefix; yours are `coagent/worktrees/relay-notes` and `coagent/tools/tmp/rn/`. The seats share no mailbox: each reads only its own brief, by its file name, and its own STATUS file.

Shared: the heavy-run counter (which does not see this lane's runs, section 5), and `BACKLOG.md` and `docs/M0-OUTCOMES.md` on different branches (the coordinator's merge-in addendum settles them). A `coagentd`, relay or test process you did not start is never yours to stop.
NEW>>>

### REPLACE 24 (F16 (b): no fixed port in the frozen-interface run)
<<<OLD
(loopback address in place of the home-network one, `--allow-non-loopback` kept)
OLD>>>
<<<NEW
(`127.0.0.1:0` in place of the home-network `<addr>:7443`, `--allow-non-loopback` kept)
NEW>>>

### REPLACE 25 (F7: settled, so no longer NOT ESTABLISHED)
<<<OLD
whether `relay.stats()` exposes queued bytes per connection (A1 (c)); 
OLD>>>
<<<NEW
(settled by the second reader: `relay.stats()` exposes no per-connection queue figure, A1 (c)); 
NEW>>>

### REPLACE 26 (F13: settled, so no longer NOT ESTABLISHED)
<<<OLD
whether the heavy-run counter sees `run.py`; 
OLD>>>
<<<NEW
(settled by the second reader: the heavy-run counter does not see `run.py` or `cargo test`); 
NEW>>>

# NOT READ / NOT ESTABLISHED

- **NOT READ:**
  - note 25, note 26, note 33 (the commission did not ask, and the draft's citations of them were not re-checked);
  - `CLARIFICATIONS.md`;
  - the STATUS files;
  - the verdicts beyond `gate_M1_RELAY_IDENTITY_r2_verdict.md:36-44` and `:262-296`;
  - `meter.rs` (`Metered`, `FrameWatch`);
  - `state.rs` beyond `:57-175`;
  - `identity_cli.rs` beyond `:745-785` and `:1230-1250`;
  - `crates/coagent-cli/tests/support/**`;
  - `apps/desktop/src-tauri/src/service/` files other than `relay.rs` and `mod.rs:1305-1350` (`grep` over the folder only);
  - the installer lanes and `apps/desktop/scripts/**` beyond `grep`;
  - `rustls-pki-types` source;
  - the WIZARD model brief;
  - the model's sections other than `:1-8`, `:158-188`, `:214-240`.
- **NOT RE-CHECKED:**
  - W-2's commit list;
  - W-12's PAIR-CODE note;
  - section 4's protected sha256 values;
  - `git grep` counts of the card ids in section 5.
- **NOT ESTABLISHED:**
  - that any P up to 8 MiB stalls a loopback write (BACKLOG `:155` suggests it may not; Item 0 (3) measures);
  - that a queued item's byte size equals the size it holds in a pair buffer (the "queue ≤ buffered" bound of REPLACE 1 is [DR]);
  - that `remove_file` in a 0500 folder of one's own fails on the seat's file system;
  - the worktree's file system kind;
  - that tokio-tungstenite's `send` never reads (moot under REPLACE 1's raw-stream receiver);
  - F14's question, which is the coordinator's.
