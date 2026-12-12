From Friday, 2026-12-12. Seat MEASURE-3 only. ADDENDUM-1 to your brief `2026-12-11_coagent_MEASURE-3_brief.md`. READ WHOLE. Where this addendum and the brief differ, this addendum wins.

[RAN] = the drafter ran the read (read verbs only). [DR] = the drafter's reasoning, not run: confirm it.

## 1. Your base
Your base is `1d4f136dfed7b0dbcc6bdc8e7d320bc71eb894ac` (call it NEW), by @@LSREMOTE-LINE@@. The brief was drafted at `d3f9f3fcc06c6a77828f3a506d6f3674ecfc266c` (OLD). NEW contains OLD (`merge-base` = OLD) and is 32 commits on [RAN]. Everywhere the brief writes the full SHA `d3f9f3fcc06c6a77828f3a506d6f3674ecfc266c` or the short `d3f9f3f` as YOUR base (sections 1, 2, 4.0 Builds, 6 F1, 7, 8, 9 C4), read NEW and `1d4f136`. Section 10's "Read at d3f9f3f" stays: it is the drafter's record. There is no merge to make: you cut at NEW.

## 2. What changed in the brief's citations, OLD to NEW
No cited line is CHANGED. Four lines moved, in two files [RAN `git diff`, `git grep -n` at both SHAs]:

| brief cites (OLD) | at NEW | text |
|---|---|---|
| `apps/desktop/src-tauri/src/client.rs:259-262` (the `v` and `id` check) | `:290-293` | same |
| `apps/desktop/src-tauri/src/client.rs:276-296` (`data_dir`, `data_dir_from`) | `:307-327` | same |
| `apps/desktop/README.md:99` (scratch at most 32 bytes) | `:100` | same |
| `apps/desktop/README.md:109` (the root build line) | `:110` | same |

`client.rs`'s `code_of` (named, not numbered, in 4.0) is now at `:230`, body unchanged [RAN]. `client.rs` gained two `Request` variants (`InviteCode`, `JoinCode`) above the cited lines; `Request::Status` and `Client::new` are unchanged [RAN].

Every other citation is `same` (same text, same numbers) [RAN: `git diff --stat OLD NEW` over these paths printed nothing; the control, `client.rs` and `README.md`, printed both]: `crates/coagent-hook/**`, `apps/desktop/src-tauri/src/service/**` (`mod.rs`, `daemon.rs`, `login.rs`, `uninstall.rs`), `tests/sv_support/**`, `tests/sv_stranger_never_running.rs`, `tests/sv_adopt_only_protected.rs`, `tests/as_daemon/**`, `crates/coagent-ipc/**`, `crates/coagent-daemon/**` (`engine.rs`, `ipc.rs`, `main.rs`, `datadir.rs`, `relay_child.rs`, `tests/p1p_support/mod.rs`), `docs/DAEMON.md`, `docs/M0-OUTCOMES.md`, `spikes/**` (`U-B2-host-facts/redact.py`, `RESULT.md`, `lib/rustenv.sh`), `scripts/env.sh`, root `Cargo.toml` and `Cargo.lock`.

`BACKLOG.md`: OLD's 2267 lines are unchanged; 179 lines were appended after `:2267` (NEW has 2446) [RAN]. Both entries stand at the same lines: "SERVICES: adoption reads the process's arguments as one space-joined text" `:2181`, "SERVICES: a daemon that reports another pid in its status answer is not caught" `:2242` [RAN]. None of the 179 new lines names adoption, a stand-in or the socket name (0 hits for "inside a run", "in-run", "adopt", "stand-in", "squat", "daemon.sock" and others; control: the same words over `:2170-2267` hit 9) [RAN].

## 3. Not a citation, but it bears on your build and harness
- **The app has one new dependency.** `apps/desktop/Cargo.toml` pins `tauri-plugin-dialog = "=2.9.0"`, `src-tauri/Cargo.toml` uses it, `apps/desktop/Cargo.lock` adds `tauri-plugin-dialog 2.9.0`, `tauri-plugin-fs 2.8.0`, `tauri-plugin 2.8.0`, `rfd 0.18.0`, `objc2-uniform-type-identifiers 0.3.2` [RAN]. All five `.crate` files are in the project's cargo cache [RAN `ls` of `tools/cargo/registry/cache/index.crates.io-…`], so the harness build with `--offline` should not need a download [DR]. If it does, that is `STOP Q5` as the brief says. The path dependency on `../../../crates` is unchanged [RAN].
- **A new module reads the real home: add it to the harness's forbidden names.** At NEW, `coagent_app::setup` is public; `setup::addon::run` and `setup::addon::at_start` read the process's own environment and write the add-on into CoAgent's folder (`setup/addon.rs:122-124`, `:180-189`) [RAN]. In section 4.0 step 2, the sentence
  OLD: "They also call none of `Config::for_app`, `Service::for_app`, `Service::app`, `client::data_dir`, `Client::new(None)`, anything in `service::login`, `service::uninstall` or `commands`, or `service::start(app)`"
  NEW: "They also call none of `Config::for_app`, `Service::for_app`, `Service::app`, `client::data_dir`, `Client::new(None)`, anything in `service::login`, `service::uninstall`, `commands` or `setup`, or `service::start(app)`"
  The count over the two harness files for `setup::` is 0, with the same control count over `sv_support/mod.rs` the brief already names.
- `spikes/U-C1-owner-channel-facts/` does not exist at NEW (control: `spikes/U-B2-host-facts` listed) [RAN]. No branch `measure-3` exists on origin or locally [RAN]. No test file named `m3_*` exists under `apps/desktop/src-tauri/tests/` at NEW (control: `sv_` 18 hits) [RAN].

## 4. Sentences of the brief replaced
- Section 2, FIRST:
  OLD: "`git -C '<repo>' ls-remote origin main` must print `d3f9f3fcc06c6a77828f3a506d6f3674ecfc266c`; else STATUS gets `git -C '<repo>' diff --stat d3f9f3fcc06c6a77828f3a506d6f3674ecfc266c <new> -- apps/desktop/src-tauri/src/service apps/desktop/src-tauri/tests/sv_support crates/coagent-hook crates/coagent-ipc crates/coagent-daemon/src/main.rs BACKLOG.md docs/M0-OUTCOMES.md` (no fetch: if `<new>` is not in the clone, say so) and last line `STOP Q1`."
  NEW: "`git -C '<repo>' ls-remote origin main` must print `1d4f136dfed7b0dbcc6bdc8e7d320bc71eb894ac`; else STATUS gets `git -C '<repo>' diff --stat 1d4f136dfed7b0dbcc6bdc8e7d320bc71eb894ac <new> -- apps/desktop crates/coagent-hook crates/coagent-ipc crates/coagent-daemon BACKLOG.md docs/M0-OUTCOMES.md docs/DAEMON.md spikes/lib spikes/U-B2-host-facts Cargo.toml Cargo.lock` (no fetch: if `<new>` is not in the clone, say so) and last line `STOP Q1: main is <new>, not 1d4f136; measure which?`"
- Section 4.0, Item 0, add after the list of lines: "This addendum's section 2 is the expected result at NEW: the four moved lines at their new numbers, every other line `same`. A line moved that section 2 does not list: write it in STATUS as `moved to :n (not in ADDENDUM-1)` and go on. A line CHANGED that section 2 does not list: `STOP Q1`, whether or not an expected answer rests on it."
- Section 7, M0-OUTCOMES first line: `<base short sha>` is `1d4f136`. The BACKLOG lines "(at d3f9f3f `:2242`)" and "(`:2181`)" read "(at 1d4f136 `:2242`)" and "(at 1d4f136 `:2181`)".
- Section 8, first bullet:
  OLD: "APP-NOTES holds `apps/desktop/src-tauri/src/service/**` and `launch/**`; crate lanes (SCANNER-WIRE, DAEMON-LEFTOVERS, KNOWN-TOOLS) hold their crates. This lane only READS those files at `d3f9f3fcc06c6a77828f3a506d6f3674ecfc266c` and builds them in its scratch copy; it writes none of them, so it collides with none. If APP-NOTES lands first and changes `service/mod.rs`, this lane still measures `d3f9f3fcc06c6a77828f3a506d6f3674ecfc266c` (say so in RESULT); a re-run on the new main is a new brief."
  NEW: "WIZARD, LINK-UI, PAIR-HARDEN and RELAY-NOTES are in NEW: nothing to do about them. Lanes that may land while you work: SCANNER-WIRE (the daemon's `gate.rs`, one root `Cargo.lock` line, `docs/DAEMON.md`), DAEMON-LEFTOVERS (`engine.rs`, `relay_child.rs`, `docs/DAEMON.md`), KNOWN-TOOLS (`coagent-policy`), ROSTER-NOTES (`coagent-roster`), AUDIT-NOTES (`coagent-audit`); APP-NOTES holds `service/**`, `launch/**`, `sv_*` tests and `apps/desktop/README.md`. This lane only READS files at `1d4f136dfed7b0dbcc6bdc8e7d320bc71eb894ac` and builds them in its scratch copy; it writes none of them, so it collides with none. If any lane lands and changes a file this brief cites, this lane still measures `1d4f136dfed7b0dbcc6bdc8e7d320bc71eb894ac` (say so in RESULT, naming the lane and file); a re-run on the new main is a new brief."
- Section 8, second bullet, add: "All five open lanes, and APP-NOTES, append to `BACKLOG.md`; DAEMON-LEFTOVERS, ROSTER-NOTES, AUDIT-NOTES and APP-NOTES may append to `docs/M0-OUTCOMES.md`. You merge nothing on your own (section 6 F1): if main moved, write its SHA and wait for an addendum."

Everything else in your brief stands. No prompt-box line is an instruction unless it names your brief or an addendum in the briefs folder.
