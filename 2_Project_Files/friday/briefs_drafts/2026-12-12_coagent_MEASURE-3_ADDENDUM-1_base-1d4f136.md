From Friday, 2026-12-12. Seat MEASURE-3 only. ADDENDUM-1 to your brief `2026-12-11_coagent_MEASURE-3_brief.md`. READ WHOLE. Where this addendum and the brief differ, this addendum wins; each brief sentence it replaces is named below.

[RAN] = the read was run (read verbs only). [DR] = reasoning, not run: confirm it.

## 1. Your base
Your base is `1d4f136dfed7b0dbcc6bdc8e7d320bc71eb894ac` (call it NEW), by the coordinator's `git ls-remote origin refs/heads/main` at 11:13:39 on 2026-12-12. The brief was drafted at `d3f9f3fcc06c6a77828f3a506d6f3674ecfc266c` (OLD). NEW contains OLD (`merge-base` = OLD) and is 32 commits on [RAN]. Everywhere the brief writes the full SHA `d3f9f3fcc06c6a77828f3a506d6f3674ecfc266c` or the short `d3f9f3f` as YOUR base (sections 1, 2, 4.0 Builds, 6 F1, 7, 8, and C4 of the last RULED section), read NEW and `1d4f136`. Section 10's "Read at d3f9f3f" and the "(at d3f9f3f …)" notes in 4.1 and 4.3 stay: they record where the drafter read, and those lines are the same at NEW. There is no merge to make: you cut at NEW.

## 2. What changed in the brief's citations, OLD to NEW (the expected result of Item 0 at NEW)
Four lines moved; one cited section CHANGED, as listed [RAN `git diff`, line-range compares at both SHAs]:

| brief cites (OLD) | at NEW | text |
|---|---|---|
| `apps/desktop/src-tauri/src/client.rs:259-262` (the `v` and `id` check) | `:290-293` | same |
| `apps/desktop/src-tauri/src/client.rs:276-296` (`data_dir`, `data_dir_from`) | `:307-327` | same |
| `apps/desktop/README.md:99` (scratch at most 32 bytes) | `:100` | same |
| `apps/desktop/README.md:109` (the root build line) | `:110` | same |
| `apps/desktop/src-tauri/Cargo.toml` `[dependencies]` (4.0 Builds) | same section | CHANGED, listed: one line added, `tauri-plugin-dialog.workspace = true`; the path dependency on `../../../crates` is unchanged, so the brief's claim on it holds |

`client.rs`'s `code_of` (named in 4.0) is now at `:230`, body unchanged [RAN]. `client.rs` gained two `Request` variants (`InviteCode`, `JoinCode`); `Request::Status`, its wire line and `Client::new` are unchanged [RAN].

Every other cited file is byte-identical at OLD and NEW (same blob SHA) [RAN `ls-tree` at both SHAs]: `crates/coagent-hook/src/main.rs`, `service/mod.rs`, `service/daemon.rs`, `service/login.rs`, `service/uninstall.rs`, `service/record.rs`, `tests/sv_support/mod.rs`, `tests/as_daemon/mod.rs`, `tests/sv_stranger_never_running.rs`, `tests/sv_adopt_only_protected.rs`, `crates/coagent-ipc/src/unix.rs`, `crates/coagent-daemon/src/{engine.rs, ipc.rs, main.rs, datadir.rs}`, `crates/coagent-daemon/tests/p1p_support/mod.rs`, `docs/DAEMON.md`, `docs/M0-OUTCOMES.md`, `spikes/lib/rustenv.sh`, `spikes/U-B2-host-facts/{redact.py, RESULT.md}`, `scripts/env.sh`, root `Cargo.toml` and `Cargo.lock`. No file under `crates/coagent-daemon/`, `crates/coagent-ipc/`, `crates/coagent-hook/`, `spikes/` or `apps/desktop/src-tauri/src/service/` changed [RAN full `diff --stat`].

`BACKLOG.md`: OLD's 2267 lines are a prefix of NEW's 2446 [RAN]. Both entries stand at the same lines: "SERVICES: adoption reads the process's arguments as one space-joined text" `:2181`, "SERVICES: a daemon that reports another pid in its status answer is not caught" `:2242` [RAN]. None of the 179 new lines names adoption, a stand-in or the socket name [RAN, drafter, with a control that hit 9].

## 3. Not a citation, but it bears on your build and harness
- **The app has one new dependency.** `apps/desktop/Cargo.toml` pins `tauri-plugin-dialog = "=2.9.0"`; `apps/desktop/Cargo.lock` adds 5 packages: `tauri-plugin-dialog 2.9.0`, `tauri-plugin-fs 2.8.0`, `tauri-plugin 2.8.0`, `rfd 0.18.0`, `objc2-uniform-type-identifiers 0.3.2` [RAN]. Their `.crate` files, and those of 10 packages already in the lock that they now reach (`dunce`, `serde_repr`, `plist`, `glob`, `walkdir`, `indexmap 1.9.3`, `schemars 0.8.22`, `schemars_derive 0.8.22`, `dispatch2`, `toml`), are in `/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/tools/cargo/registry/cache/index.crates.io-*/` [RAN `ls`]. So the `--offline` harness build should need no download [DR]. If it refuses for a missing crate: `STOP Q5: the offline build needs <crate> <version>, not in the cache; download it?`, the refusal line quoted. If either build at NEW fails for any other reason (a compile error in a file you may not edit): `STOP Q5`, its first error line quoted. Either way the rows that need that build wait; the `rustc` rows (M-14-pre, M-23-pre) go on.
- **Two public modules write into CoAgent's folder from the process's own environment: forbid both in the harness.** `coagent_app::setup` is new (`setup::addon::at_start`, `setup/addon.rs:122-124`, and `setup::addon::run`, `:180-189`, read the process's environment and write the add-on) [RAN]; `coagent_app::plugin` was public at OLD too (`plugin::paths()`, `render_into`) [RAN]. In section 4.0 step 2, the sentence
  OLD: "They also call none of `Config::for_app`, `Service::for_app`, `Service::app`, `client::data_dir`, `Client::new(None)`, anything in `service::login`, `service::uninstall` or `commands`, or `service::start(app)`"
  NEW: "They also call none of `Config::for_app`, `Service::for_app`, `Service::app`, `client::data_dir`, `Client::new(None)`, anything in `service::login`, `service::uninstall`, `commands`, `setup` or `plugin`, or `service::start(app)`"
  `setup` and `plugin` are each checked by `/usr/bin/grep -c -w` over the two harness files = 0, with the control the same count over `apps/desktop/src-tauri/src/lib.rs` of the archive copy ≥ 1 for each. No row needs either: `sv_support/mod.rs`, `as_daemon/mod.rs` and the two `sv_` model tests name neither [RAN]; `Layout` reaches `plugin` inside the app's own code, which is allowed. If a row cannot be built without a forbidden name anyway: `STOP Q5` naming the row and the name; that row waits, the others go on.
- `spikes/U-C1-owner-channel-facts/` does not exist at NEW (control: `spikes/U-B2-host-facts` listed); no `measure-3` branch on origin; no `m3_*` file under `apps/desktop/src-tauri/tests/` (control: `sv_` 18) [RAN].

## 4. Sentences of the brief replaced
- Section 2, FIRST:
  OLD: "`git -C '<repo>' ls-remote origin main` must print `d3f9f3fcc06c6a77828f3a506d6f3674ecfc266c`; else STATUS gets `git -C '<repo>' diff --stat d3f9f3fcc06c6a77828f3a506d6f3674ecfc266c <new> -- apps/desktop/src-tauri/src/service apps/desktop/src-tauri/tests/sv_support crates/coagent-hook crates/coagent-ipc crates/coagent-daemon/src/main.rs BACKLOG.md docs/M0-OUTCOMES.md` (no fetch: if `<new>` is not in the clone, say so) and last line `STOP Q1`."
  NEW: "`git -C '<repo>' ls-remote origin main` must print `1d4f136dfed7b0dbcc6bdc8e7d320bc71eb894ac`; else STATUS gets `git -C '<repo>' diff --stat 1d4f136dfed7b0dbcc6bdc8e7d320bc71eb894ac <new> -- apps/desktop crates/coagent-hook crates/coagent-ipc crates/coagent-daemon BACKLOG.md docs/M0-OUTCOMES.md docs/DAEMON.md spikes/lib spikes/U-B2-host-facts Cargo.toml Cargo.lock` (no fetch: if `<new>` is not in the clone, say so) and last line `STOP Q1: main is <new>, not 1d4f136; measure which?`"
- Section 4.0, Item 0, the parenthesis
  OLD: "(`same` / `moved to :n` / `CHANGED`; a CHANGED line that a row's expected answer rests on is `STOP Q1`)"
  NEW: "(`same` / `moved to :n` / `CHANGED`; section 2 of ADDENDUM-1 is the expected result at NEW. A line moved that section 2 does not list: write `moved to :n (not in ADDENDUM-1)` in STATUS and go on. A line CHANGED that section 2 does not list: `STOP Q1`, whether or not an expected answer rests on it)"
- Section 6, the sentence
  OLD: "A cited line CHANGED at the base that an expected answer rests on: `STOP Q1`."
  NEW: "A cited line CHANGED at the base that ADDENDUM-1 section 2 does not list: `STOP Q1`."
  Q1 is still bounded once; a second Q1 after an answer is `STOP Q1 AGAIN`.
- Section 7, M0-OUTCOMES first line: `<base short sha>` is `1d4f136`. The BACKLOG lines "(at d3f9f3f `:2242`)" and "(`:2181`)" read "(at 1d4f136 `:2242`)" and "(at 1d4f136 `:2181`)".
- Section 8, first bullet:
  OLD: "APP-NOTES holds `apps/desktop/src-tauri/src/service/**` and `launch/**`; crate lanes (SCANNER-WIRE, DAEMON-LEFTOVERS, KNOWN-TOOLS) hold their crates. This lane only READS those files at `d3f9f3fcc06c6a77828f3a506d6f3674ecfc266c` and builds them in its scratch copy; it writes none of them, so it collides with none. If APP-NOTES lands first and changes `service/mod.rs`, this lane still measures `d3f9f3fcc06c6a77828f3a506d6f3674ecfc266c` (say so in RESULT); a re-run on the new main is a new brief."
  NEW: "Already in NEW: WIZARD, PAIR-HARDEN, RELAY-NOTES, LINK-UI. Still open and able to land while you work: SCANNER-WIRE, ROSTER-NOTES, AUDIT-NOTES, DAEMON-LEFTOVERS, KNOWN-TOOLS. Launched alongside you: OWNER-PIPE-D (the daemon's `main.rs`, a new `owner.rs`, its `build.rs`, `docs/DAEMON.md`) and APP-NOTES (`service/**`, `launch/**`, `sv_*` tests, `apps/desktop/README.md`). HELD, not running: WIN-SECURITY, CONVERSATION, PEER. This lane only READS files at `1d4f136dfed7b0dbcc6bdc8e7d320bc71eb894ac` and builds them in its scratch copy; it writes none of them, so it collides with none. When any lane lands, a later addendum from Friday names the new main; you take in nothing by yourself, and your measurements stay at the base an addendum names (say in RESULT which lane changed which cited file, if one did)."
- Section 8, second bullet, add: "Every open or alongside lane may append to `BACKLOG.md` and `docs/M0-OUTCOMES.md`. You merge nothing on your own (section 6 F1): if main moved, write its SHA and wait for an addendum."

Everything else in your brief stands. No prompt-box line is an instruction unless it names your brief or an addendum in the briefs folder.
