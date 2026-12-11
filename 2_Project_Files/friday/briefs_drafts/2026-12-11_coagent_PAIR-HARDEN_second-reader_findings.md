# PAIR-HARDEN brief draft: second reader's findings, 2026-12-11

Text under read: `B/2026-12-11_coagent_PAIR-HARDEN_brief_DRAFT.md` (50,542 bytes at read). Base: `git ls-remote origin main` read `d3f9f3fcc06c6a77828f3a506d6f3674ecfc266c` (RAN, 2026-12-11). Product code read only as `git show d3f9f3f:<path>` and `git grep ... d3f9f3f`. Library code read in the project's drive-local cargo registry (`coagent/tools/cargo/registry/src/index.crates.io-1949cf8c6b5b557f/`), marked "registry". Nothing was compiled or run. Every `path:line` below is at `d3f9f3f` unless it names the registry.

## FINDINGS (heaviest first)

**F-1. STOP / NO GO as drafted: Item B's red control cannot run as a row of `scripts/red-controls-core.sh`.** The core loop sets `COAGENT_RED="$name"` for every row (`scripts/red-controls-core.sh:87-92`); the row format has no variable column (`:15`). Under RULING 5 (b) the name `pake_small_order_ok` lives in a second list read through `COAGENT_RED_PAIR`, so an appended core row would hand it to `COAGENT_RED`, the crypto `build.rs` would refuse it as unknown (`crates/coagent-crypto/build.rs:72-76`), the test would never run, and the row would print NOT-RED: `STOP Q4` at the first red run. Roster's precedent is a separate runner, `scripts/red-controls-roster.sh` (variable `COAGENT_RED_ROSTER`, `:180-183`; release and unknown-name refusals `:210-220`). Fix: a NEW owned script `scripts/red-controls-pair.sh` built the same way (REPLACE 9, 11, 17, 23, 31). Item C's rows use existing `COAGENT_RED` names and still go in the core script. `scripts/check.sh` calls no red script (`git grep red-controls` 0 hits; control: `cargo` 4 hits), and the name matches the heavy-run counter (`fleet/heavy_runs.sh:23`, `red-controls-[a-z-]+\.sh`).

**F-2. STOP as drafted: Item C offers "a listed integration test".** `crates/coagent-crypto/Cargo.toml` sets `autotests = false` and lists each integration test in a `[[test]]` table (`frame_decoder_prop`, `no_secret_in_debug`, `pairing`, `verify_ceremony`). A new listed test needs a manifest line, and that file is forbidden and sha-protected in section 4. The hand-rolled peer also needs crate-private items (`DeviceIdentity::noise_private`, `crates/coagent-crypto/src/identity.rs:161`, `pub(crate)`; `pake::link_keys`, `pake.rs:202`, `pub(crate)`). So the only allowed form is a `#[path]` module in `src/lib.rs`, as `src/lib.rs:39-59` does for the gate files (REPLACE 12).

**F-3. NO GO for the sister lane if copied verbatim: Item E's "Change" reads `channel_proven()` live, and that predicate falls back to false.** `Machine::channel_proven` is `live.is_some() && live_since.is_some()` (`crates/coagent-daemon/src/recovery.rs:724-731`). `drop_link` clears `live` on every link drop (`recovery.rs:1119-1140`, `self.live.take()` at `:1138`), and a hard stop sets `live = None` (`:1099-1101`). A `status` that says `"done"` only while `channel_proven()` holds would turn a long-proven link back to `"confirming"` at every relay reconnect and after a hard stop. The fact must be LATCHED: recorded once, the first time this pairing's session reports a proven channel, and kept. RULING 1 (a) says "copy Item E verbatim into that brief": the coordinator must NOT copy Item E's "Code place" bullet as it stands; the paragraph at the end of this file states the latched rule. The draft's PL-2 (`peer_present` for `channel_proven`) should be joined in that brief by a planted loosening "reads `channel_proven()` without the latch", which must FAIL on a run with a link drop after the proof.

**F-4. STOP Q4 risk: Item C (c)'s small-order STATIC must not be the all-zero key.** The red `small_order_ok` still refuses the all-zero encoding (`identity.rs:307-310`: "the broken variant only refuses the all-zero encoding"). A test that uses u = 0 stays green under its red control. The static must be a non-zero small-order u (as `crates/coagent-crypto/tests/gate_return.rs:236` uses `EIGHT_TORSION[1].to_montgomery()`). The draft's line numbers there are also off: `verify_sig` is `identity.rs:286-297`, `is_small_order` `:306-316`, `verify_device` `:319-322`. The binding signature can be made with the crate's public `DeviceIdentity::sign(SignDomain::Binding, ..)` (`identity.rs:156`), so no direct `ed25519-dalek` call is needed (REPLACE 13).

**F-5. Item 2095 (the SPAKE2 check), established: `decompress` ACCEPTS non-canonical encodings, and the check splits no two honest machines.**
- `spake2` 0.4.0 `finish` checks the length `1 + 32` and the side byte, then decodes with `CompressedEdwardsY::decompress` and nothing else, then computes `(Y + N·(-pw))·x` (registry `spake2-0.4.0/src/lib.rs:368-405`; `src/ed25519.rs:82-92`). So it takes the identity and every other small-order point today (the BACKLOG entry and probe P-3b agree [CF]).
- In `curve25519-dalek` 4.1.3, `FieldElement::from_bytes` masks the top bit and does NOT check y < p ("it will happily decode 2^255 - 18 to 1", registry `src/backend/serial/u64/field.rs:326-338`; the fiat backend the same, `fiat_u64/field.rs:203-217`). `decompress::step_2` applies the sign bit to x without refusing x = 0 (`src/edwards.rs:223-240`). So six non-canonical spellings decode to small-order points: y = p and y = p + 1, each with the sign bit clear and set (the order-4 pair and the identity), plus the sign bit set on y = 1 and on y = p - 1 (the identity and the order-2 point). With the eight canonical encodings of `EIGHT_TORSION` that makes 14 spellings to refuse. The check sees all six, because it tests the decoded point, not the bytes.
- No split: `coagent-crypto` and `spake2` both build against `curve25519-dalek 4.1.3` (`Cargo.lock:234-251`, `:1181-1190`; root `Cargo.toml:59` pins `=4.1.3`), so both machines decode with the same function. An honest element is `x·B + pw·M` written by `compress()` (`ed25519.rs:74-76`, `:94-99`), so it is always canonical. It is small-order only if its prime-order part is zero, which happens for one x in l (about 2^-252) whatever torsion M has (REASONED). `is_small_order()` (`edwards.rs:1227-1229`, `mul_by_cofactor().is_identity()`) is the right test. The draft is right to forbid `is_torsion_free()`: if M or N had a torsion part, that test would refuse honest messages.
- Placement and leakage: the check must be the first statement of `pake_raw_key` (`pake.rs:247`). Before it, `pake_finish` only clones the public context (`:241`). It reads only `peer_msg`, and it returns before `finish` touches the password scalar or the secret scalar. Its time depends only on the attacker's own bytes. The early return tells the sender that its own element was refused, which it already knows. The error is the same value `finish`'s failure maps to, `UnexpectedMessage("pake.msg")` (`pake.rs:251`). The daemon answers every error other than `PeerAborted` and `KeyConfirmFailed` with one reason text and one abort frame (`engine.rs:2640-2651`), so the peer learns nothing new except the moment of the abort (at the PAKE message rather than after Noise message 1).
- Burn or retry: the refusal burns the attempt, and that is right. Every pairing error is final (`pairing.rs:276-282`, `:25-26`); the daemon burns the mailbox (`engine.rs:2521-2535`); the joiner marks the code dead on ANY received `PakeMsg` before `handle` runs (`engine.rs:2600-2610`); the existing rule is one attempt per code (`crates/coagent-daemon/tests/pc_code.rs:635-636`). A retryable refusal would also need a new SPAKE2 state (the one `finish` takes is consumed by value). The verify attempt cap (`MAX_ATTEMPTS`, `engine.rs:2376-2379`) is for the words ceremony and is untouched.
- No existing test feeds a small-order pake element: `git grep` for `EIGHT_TORSION` and `PakeMsg` over `crates spikes` finds only the gate files' X25519 uses (`gate_r2.rs:19`, `:383`, `:451`; `gate_return.rs:16`, `:130`, `:236`) and honest or kind-only uses. So `STOP Q3` should not fire (REASONED by grep).

**F-6. Item 0 (4) is answered from the manifests.** The root `Cargo.toml:33` takes `snow = "=0.10.0"` with its default features. `snow-0.10.0/Cargo.toml` `[features]` has `default = ["default-resolver", "default-resolver-crypto", "std"]`, and `default-resolver-crypto` switches on `use-curve25519`, `use-chacha20poly1305` and `use-blake2` (registry). The lock's `snow` entry lists `chacha20poly1305`, `blake2`, `curve25519-dalek 4.1.3` (`Cargo.lock:1154-1167`). `Dh25519::dh` returns an all-zero result without an error (registry `snow-0.10.0/src/resolvers/default.rs:243-250`), so Item C's "accepted with the red on" opposites can be reached. `pub mod resolvers;` and `pub mod types;` are public (`src/lib.rs:167-168`). No feature and no lock change is needed for Item C (REPLACE 5, 7). The draft's "a ten-line scratch program, path dependency on your worktree's crate" would be a separate crate needing its own lock file; a resolver call inside Item C's in-crate test is simpler.

**F-7. RULING 5 also falsifies a sentence in the crypto `build.rs`.** "The same file is in all three CORE crates" (`crates/coagent-crypto/build.rs:5`) stops being true once crypto gains `RED_PAIR`. Roster rewrote the same sentence (`crates/coagent-roster/build.rs:5-11`). The new list also needs its own `cargo::rustc-check-cfg=cfg(coagent_red_pair, ...)` line, as roster's has (`:204-208`); without it every `cfg!(coagent_red_pair = ..)` is an unexpected cfg. `crates/coagent-proto/build.rs` is the same blob as the crypto one at base (sha256 `b99c0db5…` for both, RAN), stays untouched under (b), and belongs in the protected list (REPLACE 9, 17, 20, 21).

**F-8. Ruling 2's proposed words claim "lowercase", which is not true on every path.** The code context lowercases (`engine.rs:382-389`). The link inviter writes `format!("pin:{}", relays[0].pin)` without lowercasing (`engine.rs:1708`). The stored pin is `hex::encode` (lowercase) when the daemon takes it from its own relay (`engine.rs:1083`, `:1249`), but an external relay's pin comes from a setting (`main.rs:232`), whose case was not read. The roster test puts a host and port there (`crates/coagent-roster/tests/mesh.rs:31`). New words in REPLACE 8.

**F-9. Item 0's moved-files check would stop the cut for no reason.** It lists `crates/coagent-daemon/src/engine.rs`. Under RULING 1 (a), DAEMON-LEFTOVERS changes that file in parallel; if it lands before this cut, `STOP Q1` fires although nothing of this lane moved (REPLACE 2).

**F-10. Item F-1's `dangerously_get_raw_split` is not plainly public.** It sits behind snow's `risky-raw-split` feature (registry `snow-0.10.0/src/handshakestate.rs:506-511`, `#[cfg(feature = "risky-raw-split")]`), so that route also changes the root `Cargo.toml` (REPLACE 16).

**F-11. Entry `:225` also names the static half, and XX has a second static position.** XX message 3 carries the inviter's static, which the joiner checks through `check_hello` and `verify_device` (`pairing.rs:372-375`). That position is first contact, so RULING 8 (b) does not exclude it, but the draft does not test it. This is for the coordinator to rule; it is not written into the blocks (reply). Whatever is ruled, the appended BACKLOG entry must say the KK half stays open (REPLACE 14).

**F-12. The comment patch applies and says only true things.** Sha256 `68704f4f…a68fa1`, 3,209 bytes (RAN, matches W-6). Its claims check out at main. The inviter reports success once it has checked the joiner's confirm (pairing flow `pairing.rs:16-20`, M-1). The joiner refuses a dead code (`engine.rs:1995-1999`). Message 2's static and hello are sealed under `ee`/`es` only, and message 3's static comes before `psk` (`noise.rs:11`, the XXpsk3 pattern; `pairing.rs:309-330`). One nuance, not a falsehood: the new `handshake.rs` sentence ends by naming "the joiner's hello and the inviter's static key", but message 2 also exposes the joiner's static key. The patch is applied as it is.

**F-13. No wire byte and no public signature changes.** `pake_start`, `pake_finish` and `pake_raw_key` are used only inside `coagent-crypto` (`git grep -c`: `pairing.rs` 3, `pake.rs` 8; control: `coagent_crypto::pake` is imported in 9 files across daemon, roster and crypto tests). `pake_raw_key` is private (`pake.rs:247`); Items A and D are comments. The frames are unchanged. What changes is behaviour: after a small-order element, the inviter sends an abort instead of Noise message 1.

**F-14. The `"confirming"` readers: the full list (control searches at `d3f9f3f`).** The app reads `pairing.state` in one place, `apps/desktop/src-tauri/src/views.rs:58` (`== Some("waiting")` gives `invitation_waiting`). That feeds `service/daemon.rs:405` (`waiting`), the quit guard (`service/state.rs:62`) and the tray (`tray.rs:221`); the app tests `sv_session_order_against_real_daemons.rs:71`, `:75` and `sv_uninstall.rs:79`, `:84` read only `invitation_waiting`. Nothing in `apps/desktop/ui` or `templates` reads `pairing` (0 hits; control: `status` has 9 hits in `ui/index.html` and 2 in `ui/app.js`). Daemon tests: `pc_code.rs` (helper `:206-208`; `"waiting"` 14 lines; `"failed"` at `:631-632`, `:731`, `:1386`, `:1673`, all on failed paths before any convener confirm), `invites.rs:34-38`, `mitm.rs:277-281`, `dn_invite.rs:44`, `:63`, `:86`. `aw_off.rs:39` pins the KEY `pairing.state`, not its value; `recovery_model.rs:1724`, `:1773` use `"waiting"` as a reach label, not the status. Docs: `docs/DAEMON.md:185` (status row), `:251`, `:255`, `:262` (`"waiting"`, `"failed"` only). `"done"` is produced only at `engine.rs:1495` and read nowhere. W-3's other hits are unrelated: `link.rs:629` is a burn reason, `pk_scripts.rs:111`, `:215` are shell text. The CLI and MCP crates hold no reader (`git grep` on `crates/coagent-cli/src`, `crates/coagent-mcp/src`: 0 hits for a pairing state; control: 3 hits of `waiting` in `coagent-mcp/src/main.rs`).

**F-15. Model-rule drift (minor).** In the model, Fixtures ends "Never a recorded capture." (`2026-11-29_coagent_GATE-BIND_brief.md`, section 5); the draft dropped it. The draft's `STOP Q3` reason, its "space of not done" sentence, its daemon differential, PL-2, Final (b)/(c)/(e), the landing line (i) and the check-brief clause all still speak of Item E. Blocks 3, 4, 6, 15, 18, 19, 22 and 24 to 38 clean these up.

## REPLACE BLOCKS

### REPLACE 1 (title: Item E is not this lane's, RULING 1)
<<<OLD
# PAIR-HARDEN: the Mac stops calling a code link "done" before the PC has proven itself; a malformed SPAKE2 message is refused;
OLD>>>
<<<NEW
# PAIR-HARDEN: a malformed SPAKE2 message is refused;
NEW>>>

### REPLACE 2 (F-9: engine.rs moves in DAEMON-LEFTOVERS; it must not stop this cut)
<<<OLD
scripts/red-controls-core.sh docs/CRYPTO-GLUE.md crates/coagent-daemon/src/engine.rs | wc -c
OLD>>>
<<<NEW
scripts/red-controls-core.sh docs/CRYPTO-GLUE.md | wc -c
NEW>>>

### REPLACE 3 (headline promise is ruled now)
<<<OLD
**Headline promise (as recommended in section 8; the coordinator may narrow it):** after this lane,
OLD>>>
<<<NEW
**Headline promise (as ruled; RULED BY THE COORDINATOR at the end):** after this lane,
NEW>>>

### REPLACE 4 (RULING 1: promise 1 moves whole to DAEMON-LEFTOVERS)
<<<OLD
1. **(user-visible; BACKLOG M-1, entry `:2075`)** the convener's `status` no longer reports a code (or link) pairing as `"done"` while the joiner may have failed: from the convener's own key confirmation until the joiner has proven itself on the session (the first key exchange that installs a channel, `Machine::channel_proven`), `status.pairing.state` reads a new value (proposed `"confirming"`, RULING 4), and only then `"done"`. A keyless party on the PC's path that cuts the PC right after its confirm (the trust read's probe P-6) leaves the Mac at `"confirming"`, not `"done"`. **Only if the coordinator places this item here or in DAEMON-LEFTOVERS (RULING 1):** it is one function of `crates/coagent-daemon/src/engine.rs` and one row of `docs/DAEMON.md`.
OLD>>>
<<<NEW
1. **Not in this lane (RULING 1).** BACKLOG M-1's daemon half (entry `:2075`: the convener's `status` must not read `"done"` until the joiner has proven itself on the session; `Engine::status` in `crates/coagent-daemon/src/engine.rs`) moved WHOLE to the sister lane DAEMON-LEFTOVERS, which owns `engine.rs`. This lane builds none of it: it edits no daemon file and no `docs/DAEMON.md` row, and it runs no daemon test. The new convener state is named `"confirming"` (RULING 4); its meaning is written for the DAEMON-LEFTOVERS and LINK-UI briefs, not built here.
NEW>>>

### REPLACE 5 (W-5: the default resolver is read now, F-6)
<<<OLD
Whether the workspace's `snow` has its default resolver feature on was NOT read (Item 0 (4)).
OLD>>>
<<<NEW
The workspace's `snow` builds its default resolver with `25519`, `ChaChaPoly` and `BLAKE2s` (READ by the second reader: root `Cargo.toml:33` takes `snow` with default features; registry `snow-0.10.0/Cargo.toml` `[features]` `default` includes `default-resolver` and `default-resolver-crypto`; `Cargo.lock:1154-1167`). Item 0 (4) confirms it by a run.
NEW>>>

### REPLACE 6 (Item 0 (2): no daemon count, RULING 1)
<<<OLD
counts (and, if RULING 1 places Item E here, `-p coagent-daemon`; heavy, counter first).
OLD>>>
<<<NEW
counts.
NEW>>>

### REPLACE 7 (Item 0 (4): expectation from the manifests, confirmed inside the crate, no separate crate, F-6)
<<<OLD
4. Whether the workspace `snow` resolves `25519`, `ChaChaPoly` and `BLAKE2s` through `snow::resolvers::DefaultResolver` with the features the lock file builds (a ten-line scratch program under your scratch folder, path dependency on your worktree's `coagent-crypto` re-export or `snow` through it; no Cargo file in the worktree changes). If it does not, Item C is `STOP Q2`.
OLD>>>
<<<NEW
4. Whether the workspace `snow` resolves `25519`, `ChaChaPoly` and `BLAKE2s` through `snow::resolvers::DefaultResolver` with the features the lock file builds. Expected yes (READ by the second reader: root `Cargo.toml:33` `snow = "=0.10.0"` with default features; registry `snow-0.10.0/Cargo.toml` `default = ["default-resolver", "default-resolver-crypto", "std"]`, and `default-resolver-crypto` switches on `use-curve25519`, `use-chacha20poly1305`, `use-blake2`; `Dh25519::dh` returns an all-zero result without an error, registry `src/resolvers/default.rs:243-250`). Confirm it as the FIRST test of Item C's in-crate file (each of the three `resolve_*` calls returns `Some`), committed with Item C's tests; no separate crate, no Cargo file changes. If any returns `None`, Item C is `STOP Q2`.
NEW>>>

### REPLACE 8 (RULING 2 is (a); words without the "lowercase" claim, F-8)
<<<OLD
- If RULING 2 says so, also correct `crates/coagent-crypto/src/pake.rs:155` ("Relay host (and port), as written in the code profile or link"): both the long line and the code put `pin:<hex>` there (trust-read table (b) row `pake.rs:155-156` [CF]; `engine.rs` `code_ctx_relay` [DR]). One `///` line, words: "Which relay: the daemon writes `pin:` and the relay certificate's SHA-256 fingerprint in lowercase hex."
OLD>>>
<<<NEW
- RULING 2: also correct `crates/coagent-crypto/src/pake.rs:155` ("Relay host (and port), as written in the code profile or link"). The daemon puts `pin:` and a certificate fingerprint there, not a host: `engine.rs:382-389` (`code_ctx_relay`, a code) and `engine.rs:1708`, `:1818` (a link). The roster test puts a host and port there (`crates/coagent-roster/tests/mesh.rs:31`). Trust-read table (b) row `pake.rs:155-156` [CF]. One `///` line, words: "Which relay, as text both sides agree on (the daemon writes `pin:` and the relay certificate's SHA-256 fingerprint in hex)." Do NOT write "lowercase": the code path lowercases (`engine.rs:388`), but the link inviter writes the stored pin as it is (`engine.rs:1708`) [second reader's reading].
NEW>>>

### REPLACE 9 (Item B: placement, leakage, mapping and burn stated; RULING 5's list made exact, F-5, F-7)
<<<OLD
- Red control (name and variable per RULING 5; proposed `pake_small_order_ok`): the check skipped.
OLD>>>
<<<NEW
- Placement (F-5 of the second reader): the check is the FIRST statement of `pake_raw_key`. It reads only `peer_msg` (public bytes) and returns before `finish` touches the password scalar or the secret scalar (registry `spake2-0.4.0/src/lib.rs:368-405`), so neither its timing nor its error says anything about the words. The refusal ends the attempt like every pairing error today: the state machine fails (`pairing.rs:276-282`), the daemon sends its one abort frame and its one reason text (`engine.rs:2640-2651`) and burns the mailbox (`engine.rs:2521-2535`), and the joiner has already marked the code dead on receiving the `PakeMsg` (`engine.rs:2600-2610`). It is NOT retryable, and must not be made so.
- Red control (RULING 5): a crypto-only second list in `crates/coagent-crypto/build.rs`, `RED_PAIR = &["pake_small_order_ok"]`, switched on only by `COAGENT_RED_PAIR`, built as `crates/coagent-roster/build.rs:71-72`, `:203-230` builds `RED_ROSTER`. It has its own `cargo::rerun-if-env-changed=COAGENT_RED_PAIR` and its own `cargo::rustc-check-cfg=cfg(coagent_red_pair, values(...))`. It refuses an unknown name and a release build, as `RED` does. It prints a warning line containing `RED CONTROL BUILD (pair)`. The branch is `cfg!(coagent_red_pair = "pake_small_order_ok")`: the check skipped. The `RED` list is NOT touched (it stays the same in all three CORE crates). The crypto `build.rs` first doc paragraph says "The same file is in all three CORE crates" (`build.rs:5`), which is false after this lane: that sentence becomes "The `RED` list is the same in all three CORE crates; this crate adds a second list, `RED_PAIR`, below (switched on only by `COAGENT_RED_PAIR`)." `crates/coagent-proto/build.rs` is not touched (protected, section 4).
NEW>>>

### REPLACE 10 (Item B (c): what `decompress` does is read now; the six spellings named, F-5)
<<<OLD
  - (c) a non-canonical spelling of a small-order point (y ≥ p, or the sign bit set on y = 1): measure what `decompress` does with it at your base and assert what you measured (if it decompresses, it must be refused);
OLD>>>
<<<NEW
  - (c) the six non-canonical spellings of small-order points. READ by the second reader (registry): `curve25519-dalek` 4.1.3 `FieldElement::from_bytes` masks the top bit and does not check y < p (`src/backend/serial/u64/field.rs:326-338`; `fiat_u64/field.rs:203-217` the same), and `decompress::step_2` applies the sign bit to x without refusing x = 0 (`src/edwards.rs:223-240`). So these decode to small-order points, and `spake2` takes them today (`spake2-0.4.0/src/ed25519.rs:82-92`): y = p and y = p + 1, each with the sign bit clear and set (the order-4 pair and the identity), and the sign bit set on y = 1 and on y = p - 1 (the identity and the order-2 point). Build the six in code from p = 2^255 - 19 (little-endian; sign in bit 255). Assert that each decompresses and `is_small_order()` (so the test is about the check, not about `decompress`), then that `pake_finish` is `Err` for each, on both sides; red on (c). If any of the six does NOT decompress at your base, that is a base figure that differs: `STOP Q2`. No honest machine is refused: an honest element is written by `compress()` (canonical, `ed25519.rs:74-76`) and is small-order only with probability about 2^-252 (REASONED), and both sides decode with the same `curve25519-dalek 4.1.3` (`Cargo.lock` at `d3f9f3f`). No test on canonical encodings in general: that is not this item's space;
NEW>>>

### REPLACE 11 (Item B runner: a new script, not core rows, F-1)
<<<OLD
- Rows appended to `scripts/red-controls-core.sh` under a `PAIR-HARDEN` comment: the new red on (a) and on (d).
OLD>>>
<<<NEW
- Runner (RULING 5): a NEW script `scripts/red-controls-pair.sh`, modelled on `scripts/red-controls-roster.sh` (`:180-220`). These rows are NOT added to `scripts/red-controls-core.sh`: its loop sets `COAGENT_RED="$name"` for every row (`red-controls-core.sh:90`), so a `pake_small_order_ok` row there would be refused by the crypto `build.rs` as an unknown `COAGENT_RED` name (`build.rs:72-76`) and would read NOT-RED. The new script has one row per guard: the new red on (a), on (c) and on (d). A row is RED only if the named test FAILED, the log holds `RED CONTROL BUILD (pair)`, and the failure text holds the test's own assertion words. Then: `COAGENT_RED_PAIR=pake_small_order_ok cargo build --locked --release -p coagent-crypto` must be refused with the release text; an unknown name must be refused; and `cargo test --locked -p coagent-crypto` must pass with no control set. Exit 0 only if all hold. Start it as `bash scripts/red-controls-pair.sh` (the heavy-run counter matches that form).
NEW>>>

### REPLACE 12 (Item C: in-crate only; a listed test would need the forbidden manifest, F-2)
<<<OLD
so it can reach `pairing`'s state machine through the public API, or as a listed integration test; your choice said in STATUS), built from
OLD>>>
<<<NEW
by a `#[path]` module appended to `src/lib.rs`, so it can reach the crate-private items it needs, e.g. `DeviceIdentity::noise_private`, `identity.rs:161`, and `pake::link_keys`, `pake.rs:202`; NOT as a listed integration test: `crates/coagent-crypto/Cargo.toml` sets `autotests = false` and lists each integration test in a `[[test]]` table, so a new one needs a manifest line, and that file is forbidden and sha-protected), built from
NEW>>>

### REPLACE 13 (Item C (c): non-zero small-order static; correct lines; public signing call, F-4)
<<<OLD
  - (c) XX message 2 with a small-order joiner STATIC whose hello carries a valid binding signature over it (signed in the test with `ed25519-dalek` through the crate's `SignDomain::Binding` form; `identity.rs` `verify_sig`, `:290-297` [DR]): refused at `check_hello` by `verify_device` (`identity.rs:316-319` [DR]) with `BadKey`; with `small_order_ok` on, accepted.
OLD>>>
<<<NEW
  - (c) XX message 2 with a small-order joiner STATIC that is NOT the all-zero key. The red `small_order_ok` still refuses all-zero (`identity.rs:307-310`), so an all-zero static would leave this row green. Use a non-zero small-order u, e.g. `EIGHT_TORSION[1].to_montgomery()` as `tests/gate_return.rs:236` does. Its hello carries a valid binding signature over it, made with the crate's own `DeviceIdentity::sign(SignDomain::Binding, ..)` (`identity.rs:156`) and checked by `verify_sig` (`identity.rs:286-297`). It is refused at `check_hello` (`pairing.rs:258-273`) by `verify_device` (`identity.rs:319-322`; its `is_small_order` at `:306-316`) with `BadKey`. With `small_order_ok` on, it is accepted (the inviter sends message 3).
NEW>>>

### REPLACE 14 (RULING 8: XX only; the BACKLOG append keeps the KK half open)
<<<OLD
- KK positions (`kk.rs`) are NOT in this item unless RULING 8 adds them.
OLD>>>
<<<NEW
- KK positions (`kk.rs`) are NOT in this item (RULING 8: first contact, XX, only). The entry appended to BACKLOG for `:225` says the KK half (KK messages 1 and 2, red rows `eph_kk_msg1`, `eph_kk_msg2`) stays open.
NEW>>>

### REPLACE 15 (Item E moved whole; its text must not be copied verbatim, F-3)
<<<OLD
### Item E. The convener says "confirming" until the joiner has proven itself (entry `:2075`, trust-read M-1): ONLY AS PLACED BY RULING 1
OLD>>>
<<<NEW
### Item E. NOT IN THIS LANE (RULING 1): M-1's daemon half moved WHOLE to DAEMON-LEFTOVERS
- This lane builds none of it: no daemon file, no `docs/DAEMON.md` row, no daemon test, no daemon red name. If your work seems to need a daemon change, `STOP Q<n>`. Every bullet of this Item below this line is DEAD in this lane and is kept only as the record the coordinator drew from; its "Code place" bullet reads `channel_proven()` without a latch and is wrong (the second reader's F-3).

### (dead in this lane) The convener says "confirming" until the joiner has proven itself (entry `:2075`, trust-read M-1)
NEW>>>

### REPLACE 16 (F-1 note: the raw split needs a snow feature, F-10)
<<<OLD
(public in snow 0.10.0, READ (registry): `src/handshakestate.rs:511`)
OLD>>>
<<<NEW
(public in snow 0.10.0 only with snow's `risky-raw-split` feature switched on, READ (registry): `src/handshakestate.rs:506-511`; switching it on is a change to the root `Cargo.toml`)
NEW>>>

### REPLACE 17 (section 4 owned: as ruled; the new runner)
<<<OLD
**Owned (as recommended; RULING 1 settles Item E's two daemon paths):** `crates/coagent-crypto/src/**` (Items A to D); `crates/coagent-crypto/build.rs` (RULING 5's list only);
OLD>>>
<<<NEW
**Owned (as ruled):** `crates/coagent-crypto/src/**` (Items A to D); `crates/coagent-crypto/build.rs` (RULING 5's second list, its rerun and check-cfg lines, and the one "same file" sentence of its first doc paragraph only); new `scripts/red-controls-pair.sh` (Item B's runner, RULING 5);
NEW>>>

### REPLACE 18 (section 4 owned: no daemon grant, RULING 1)
<<<OLD
**If RULING 1 places Item E here:** `crates/coagent-daemon/src/engine.rs` (`Engine::status` only, `:1479-1590`), `docs/DAEMON.md` §3 `status` row only, new `crates/coagent-daemon/tests/ph_*.rs`, the daemon `build.rs` (one red name appended) and `scripts/red-controls-daemon.sh` (one row appended).
OLD>>>
<<<NEW
No daemon path is owned (RULING 1). Item C's rows (existing `COAGENT_RED` names) are the only rows this lane appends to `scripts/red-controls-core.sh`.
NEW>>>

### REPLACE 19 (section 4 forbidden: the whole daemon, RULING 1)
<<<OLD
`crates/coagent-daemon/**` beyond the RULING 1 grant (sister lanes:
OLD>>>
<<<NEW
`crates/coagent-daemon/**` whole, `docs/DAEMON.md` and `scripts/red-controls-daemon.sh` (RULING 1; sister lanes:
NEW>>>

### REPLACE 20 (section 4 forbidden: RULING 5 is (b))
<<<OLD
`crates/coagent-proto/build.rs` (unless RULING 5 (a)),
OLD>>>
<<<NEW
`crates/coagent-proto/build.rs` (RULING 5 is (b); protected below),
NEW>>>

### REPLACE 21 (protected list: the proto build.rs, F-7)
<<<OLD
4be8fb313d32cfd93fa6d5ff0da8ee8adb19707501f157a39e89453b2640b4bb  crates/coagent-proto/src/envelope.rs
OLD>>>
<<<NEW
4be8fb313d32cfd93fa6d5ff0da8ee8adb19707501f157a39e89453b2640b4bb  crates/coagent-proto/src/envelope.rs
b99c0db5b1d4a590cc99b2e673cf3619a8818457e3a319e626bde0082a72fe81  crates/coagent-proto/build.rs
NEW>>>

### REPLACE 22 (daemon blob-equal unconditionally, RULING 1)
<<<OLD
If Item E is not placed here, `crates/coagent-daemon/**` is blob-equal at base and head.
OLD>>>
<<<NEW
`crates/coagent-daemon/**`, `docs/DAEMON.md` and `scripts/red-controls-daemon.sh` are blob-equal at base and head (RULING 1).
NEW>>>

### REPLACE 23 (heavy list: the new runner instead of the daemon one)
<<<OLD
(`scripts/red-controls-core.sh`, `scripts/red-controls-daemon.sh`, `scripts/check.sh`,
OLD>>>
<<<NEW
(`scripts/red-controls-core.sh`, `scripts/red-controls-pair.sh`, `scripts/check.sh`,
NEW>>>

### REPLACE 24 (fixtures: the model's last sentence restored, F-15)
<<<OLD
scratch, harness copies and planted copies under `coagent/tools/tmp/ph/<6 hex>/`, never committed.
OLD>>>
<<<NEW
scratch, harness copies and planted copies under `coagent/tools/tmp/ph/<6 hex>/`, never committed. Never a recorded capture.
NEW>>>

### REPLACE 25 (the space of "refused"; no Item E)
<<<OLD
For Item B the space of "refused" is the eight torsion points and the spellings Item B (c) measured; for Item E the space of "not done" is the paths Item E's tests ran.
OLD>>>
<<<NEW
For Item B the space of "refused" is the eight canonical encodings of the torsion points and the six non-canonical spellings Item B (c) lists, as measured.
NEW>>>

### REPLACE 26 (stop frequency: no Item E)
<<<OLD
including Item 0 (4) and (5))
OLD>>>
<<<NEW
including Item 0 (4))
NEW>>>

### REPLACE 27 (STOP Q3's reason: no Item E; the grep that backs it)
<<<OLD
(none is expected: Item B changes an error's timing on one side, Item E adds a state no test reads, W-3)
OLD>>>
<<<NEW
(none is expected: Item B changes an error's timing on one side, and no existing test feeds a small-order pake element: `git grep` for `EIGHT_TORSION` and `PakeMsg` at `d3f9f3f`, by the second reader)
NEW>>>

### REPLACE 28 (section 6: no daemon differential here)
<<<OLD
- **If Item E is placed here:** the daemon's IPC answers over a corpus of honest code and long-line links, a failed code, `end` while waiting, and P-6, at base and head: 0 differences except `status.pairing.state` on the convener, which reads `"confirming"` at the head where the base read `"done"`, in rows where the session's channel is not yet proven. Everything else is a failure.
OLD>>>
<<<NEW
- No daemon differential in this lane (RULING 1: Item E and its differential row are DAEMON-LEFTOVERS').
NEW>>>

### REPLACE 29 (planted loosenings: PL-2 is the canonical-only check, which Item B (c) must catch)
<<<OLD
PL-1 the small-order check tests only the identity; PL-2 (Item E) `status` reads `peer_present` instead of `channel_proven`.
OLD>>>
<<<NEW
PL-1 the small-order check tests only the identity; PL-2 the small-order check refuses a spelling only if re-compressing the decoded point gives back the same bytes (canonical spellings only).
NEW>>>

### REPLACE 30 (Final (b): no daemon runs)
<<<OLD
; if Item E is here, `cargo clippy -p coagent-daemon --all-targets --locked -- -D warnings` and `cargo test -p coagent-daemon --locked` (heavy, counter first).
OLD>>>
<<<NEW
.
NEW>>>

### REPLACE 31 (Final (c): the new runner instead of the daemon script)
<<<OLD
If Item E is here, `bash scripts/red-controls-daemon.sh` with `RED_ONLY` set to the new row and its neighbours, then whole once.
OLD>>>
<<<NEW
Then `bash scripts/red-controls-pair.sh` WHOLE (heavy; counter first): every row RED with its first panic line quoted, release refused, unknown name refused, the green run passing.
NEW>>>

### REPLACE 32 (Final (e): no Item E test)
<<<OLD
; Item E (a) at the base (quote `"done"`).
OLD>>>
<<<NEW
.
NEW>>>

### REPLACE 33 (Final (f): items as ruled)
<<<OLD
The words as built, old and new (Items A, B, C, D, E).
OLD>>>
<<<NEW
The words as built, old and new (Items A, B, C, D).
NEW>>>

### REPLACE 34 (Final (f): NOT DONE as ruled)
<<<OLD
NOT DONE (Item F, and whatever RULINGS left out)
OLD>>>
<<<NEW
NOT DONE (Item E, moved by RULING 1; Item F, RULING 9; entry `:225`'s KK half, RULING 8)
NEW>>>

### REPLACE 35 (sister-lane note, LINK-UI: points at the paragraph)
<<<OLD
- **LINK-UI:** if Item E lands (here or in DAEMON-LEFTOVERS), the Mac's screen gets a state `"confirming"` (RULING 4) to render between the code being typed and the PC's proof; until then "linked" should not show (its own draft `:37`). The app's only reader today is `views.rs:58` (`"waiting"`).
OLD>>>
<<<NEW
- **LINK-UI:** the coordinator copies the "confirming" paragraph of the second reader's findings (`B/2026-12-11_coagent_PAIR-HARDEN_second-reader_findings.md`, section THE "confirming" PARAGRAPH) into that brief. The app's only reader today is `views.rs:58` (`"waiting"`).
NEW>>>

### REPLACE 36 (sister-lane note, DAEMON-LEFTOVERS: not verbatim; the latch, F-3)
<<<OLD
- **DAEMON-LEFTOVERS:** if RULING 1 is (a), Item E with Item 0 (5), (6) and section 6's daemon differential row.
OLD>>>
<<<NEW
- **DAEMON-LEFTOVERS (RULING 1 is (a)):** Item E with Item 0 (5), (6) and the daemon differential row, taken from this draft as it stood before the second reader's blocks. Do NOT copy the "Code place" bullet as it stood: `channel_proven()` falls back to false on every link drop (`recovery.rs:1119-1140`) and on a hard stop (`:1099-1101`). Use the latched rule of the "confirming" paragraph instead, and add a planted loosening "reads `channel_proven()` without the latch", which must FAIL on a run with a link drop after the proof.
NEW>>>

### REPLACE 37 (check brief: no Item E branch)
<<<OLD
(the small-order test in `pake_raw_key`, the `channel_proven` condition in `status` if Item E is here)
OLD>>>
<<<NEW
(the small-order test in `pake_raw_key`)
NEW>>>

### REPLACE 38 (landing line (i) is DAEMON-LEFTOVERS')
<<<OLD
- (i) (only with Item E) "When you link by code, the Mac no longer says the link is done until the PC has actually answered on the new session. If something cuts the PC off at the last step, the Mac now shows it is still confirming instead of done." Rows: Item E (a), (b).
OLD>>>
<<<NEW
- (i) Not this lane's (RULING 1: DAEMON-LEFTOVERS reports the convener's `"confirming"`).
NEW>>>

### REPLACE 39 (NOT ESTABLISHED: two items now read, F-5, F-6)
<<<OLD
whether the workspace builds `snow`'s default resolver (Item 0 (4)); what `CompressedEdwardsY::decompress` does with non-canonical encodings in 4.1.3 (Item B (c));
OLD>>>
<<<NEW
(the default resolver and `decompress`'s non-canonical behaviour are READ now: Item 0 (4), Item B (c));
NEW>>>

### REPLACE 40 (the coordinator's rulings written in at the end)
<<<OLD
- NOT copied: GATE-BIND's section 6 differential (rewritten for this lane), its Item 0 lists, its W-rows. **The seat re-runs a byte check of these rules against the ROSTER-NOTES draft's lines only if the coordinator asks; the drafter did not run one.**
OLD>>>
<<<NEW
- NOT copied: GATE-BIND's section 6 differential (rewritten for this lane), its Item 0 lists, its W-rows. **The seat re-runs a byte check of these rules against the ROSTER-NOTES draft's lines only if the coordinator asks; the drafter did not run one.**

## RULED BY THE COORDINATOR (2026-12-11; each as the draft recommended; these bind and override section 8)
1. **RULING 1 = (a).** Item E (M-1's daemon half, BACKLOG `:2075`, `Engine::status` in `engine.rs`) moves WHOLE to DAEMON-LEFTOVERS, which owns `engine.rs`. This lane builds none of it, owns no daemon path, and writes Item E under NOT DONE in STATUS.
2. **RULING 2 = (a).** Item A also corrects the false doc line at `pake.rs:155`, in the words Item A gives.
3. **RULING 3 = (a).** Entry `:211`: one doc comment, no behaviour change (Item D).
4. **RULING 4 = (a).** The new convener state is named `"confirming"`. This lane only records the name; what it means is written for the DAEMON-LEFTOVERS and LINK-UI briefs.
5. **RULING 5 = (b).** A crypto-only second red list `RED_PAIR` under `COAGENT_RED_PAIR`, run by the new `scripts/red-controls-pair.sh` (Item B).
6. **RULING 6 = (a).** `docs/CRYPTO-GLUE.md` is granted: G-5, G-7 and the library-limits paragraph only.
7. **RULING 7.** Entry `:1939` is not this lane's.
8. **RULING 8 = (b).** Small-order tests for first contact (XX) only.
9. **RULING 9 = (a).** The three design notes (entries `:172`, `:196`, `:2080`) are written later by a coordinator drafter. This seat records Item F in STATUS and appends nothing for them.
- **OWNER items, at their safe defaults; nothing built for any:** O-1 nothing built, first contact's wire unchanged; O-2 as today, the Mac keeps the contact and the session until `end`; O-3 recorded only, no dependency change.
NEW>>>

## THE "confirming" PARAGRAPH (for the other two briefs)

For DAEMON-LEFTOVERS and LINK-UI (the coordinator's RULING 4: the new convener state is named `"confirming"`; facts read at `d3f9f3f`). `Engine::status` (`crates/coagent-daemon/src/engine.rs:1479`, its `pairing` map `:1491-1502`) must answer `status.pairing.state` as follows. `"waiting"` for `PendState::Waiting` and `"failed"` (with its error) for `PendState::Failed` stay as they are. The joiner's `"done"` (set in `on_welcome`, `:2833`) stays as it is. For the convener (`role` `"inviter"`, `PendState::Done`, set in `convener_setup` at `:2780-2782`, reached by both the code link and the long-line link) the answer is `"confirming"`, with `error` null, until the joiner has proven itself on the session, and `"done"` from then on. "Proven" means: the session's machine has reported `Machine::channel_proven()` true at least once for this pairing's session (`recovery.rs:724-731`, a key exchange installed a channel; the pairing channel alone does not count, `docs/DAEMON.md:463-464`). That fact must be LATCHED where the engine processes the machine's events, not read live inside `status`. `channel_proven()` falls back to false on every link drop (`drop_link` clears `live`, `recovery.rs:1119-1140`) and on a hard stop (`:1099-1101`), so a live read would show `"confirming"` again for a long-proven link after any relay reconnect. A latch set only inside `status` would also miss a proof that came and went between two polls. `peer_present` is not the signal: it is an unauthenticated relay hint (`recovery.rs:951-955`). `end` does not touch a convener's `Done` pairing (`cmd_end` aborts only `Waiting`, `engine.rs:2447-2454`), and nothing clears `pend` before the next invite (its only writes are `:516` `None` at start and `:1736`, `:1832`, `:1918`, `:2034`). So a convener whose session ends unproven keeps reading `"confirming"`, never `"done"`. Whether it should read `"failed"` then is the owner's (O-2; safe default: stays `"confirming"`). After a daemon restart `pairing` is null (`pend: None`, `:516`). The `pairing` object keeps its three keys (`aw_off.rs:39` pins the key names, not the values). Who reads the word today: the app reads only `"waiting"`, in one place (`apps/desktop/src-tauri/src/views.rs:58`, which gives `invitation_waiting`; that feeds `service/daemon.rs:405` `waiting`, the quit guard `service/state.rs:62` and the tray `tray.rs:221`; the tests `sv_session_order_against_real_daemons.rs:71`, `:75` and `sv_uninstall.rs:79`, `:84` read only that flag). So `"confirming"` reaches the app exactly as `"done"` does today: not waiting, with the live session handled by `session.ended`. In the daemon, `session_active` counts only `Waiting` plus a live session (`engine.rs:1611-1618`). The daemon's tests read only `"waiting"` and `"failed"` (`pc_code.rs` helper `:206-208`, `"waiting"` 14 lines, `"failed"` at `:631-632`, `:731`, `:1386`, `:1673`; `invites.rs:34-38`; `mitm.rs:277-281`; `dn_invite.rs:44`, `:63`, `:86`), all on paths that fail before the convener's confirm. `"done"` is produced only at `engine.rs:1495` and read nowhere (`git grep '"done"'`, control `"waiting"`). The docs name `"waiting"` and `"failed"` only (`docs/DAEMON.md:251`, `:255`, `:262`), and the §3 `status` row (`:185`) lists no states: DAEMON-LEFTOVERS adds the list there. While the convener reads `"confirming"` and `session.ended` is false, the linking screen (LINK-UI) must NOT say linked or done. It shows that this Mac checked the code and is waiting for the other computer to finish, and it keeps the end-session control. If `session.ended` becomes true while `"confirming"`, it shows the link as not completed. The words for both are LINK-UI's to draft and the owner's to approve; the joiner's screen is unchanged.

## NOT READ / NOT ESTABLISHED
- NOT READ: the draft's W-7 line claims for `gate_r2.rs:229-257` and `gate_adversarial.rs` (Item D is doc only, so they do not bear on what is built); `channel_map.rs` beyond `:222-260`; `kk.rs`, `sas.rs`, `channel.rs`; `docs/CRYPTO-GLUE.md` (the draft's G-5, G-7, G-8 lines were not re-checked); the trust-read verdict, its probes and every STATUS file the draft cites (its [CF] lines are taken as "the draft says"); the CLARIFICATIONS file; `engine.rs` beyond the line ranges cited; `recovery.rs` beyond `:718-732`, `:945-972`, `:1092-1142`; `scripts/red-controls-daemon.sh`; `scripts/red-controls-core.sh` beyond `:1-160`; the LINK-UI and DAEMON-LEFTOVERS drafts beyond grep hits (DAEMON-LEFTOVERS R13 grants that lane the §3 `status` row of `docs/DAEMON.md`, `:261`); `spake2-0.5.0-pre.0`; snow's handshake code beyond `handshakestate.rs:500-515`; the GATE-BIND model beyond its header and section 5; the ROSTER-NOTES draft's rule lines (not byte-compared).
- NOT ESTABLISHED: whether `spake2`'s M and N are torsion-free (not needed: `is_small_order()` does not depend on it, F-5); the case of an external relay's pin as the setting gives it (`main.rs:232`, F-8); whether `FieldElement::from_bytes` behaves the same in the 32-bit backends (`u32`, `fiat_u32`, not read; the 64-bit ones were read); the honest time to `channel_proven` (now DAEMON-LEFTOVERS' Item 0 (5)); where in `engine.rs` the latch is best set (DAEMON-LEFTOVERS' choice within its own functions).
- Shell-rule note: during this read one scratch copy of `Cargo.lock` at `d3f9f3f` was written to the session scratch folder outside the repository (to grep it). That breaks the "one file" rule of the commission; nothing else was written.
