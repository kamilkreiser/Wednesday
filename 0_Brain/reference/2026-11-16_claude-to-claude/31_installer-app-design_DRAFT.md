---
date: 2026-12-06
type: design-draft
source: drafter seat for Friday; read-only. Product read at commit 740903aebd9d0d8fe98dd08911f953236abc2cea with `git show` / `git grep` only (checkout `!CODING/Claude to Claude/coagent/2_Project_Files`, whose own HEAD is 18005d6; every code line cited below is at 740903a). Nothing built, run or changed in the project. Web pages read 2026-12-06 (URLs in section 3).
status: DRAFT, for the coordinator; no card posted, no lane launched
project: General / Claude to Claude (CoAgent), no client
answers: the owner's request of 2026-12-06 ("an application that can be installed on the mac and PC … a clean visual installer with a wizard … After installation, it should launch whichever services are required")
---

# CoAgent installer application: design

Tags. A path with `:n` is a line read at `740903a`. "Sheet" = `30_T-session-sheet_REHEARSED_2026-12-01.md` in this folder; "road map" = `25_road-to-production-ready_DRAFT.md`. READ = read in a file; SEEN = in a rehearsal or PC results file; MEASURED = I ran it today; REASONED = my argument; NOT READ / NOT ESTABLISHED = said so.

## 1. For the owner (one screen)

**What you get.** One app called CoAgent, the same on both machines.
- **Mac:** a `CoAgent.dmg`. Double-click it, drag CoAgent to Applications, open it.
- **PC:** a `CoAgent-setup.exe`. Double-click it. It installs for you only, with no administrator password.

**The wizard, in order (both machines unless marked):**
1. **Welcome.** What CoAgent does, and what it does NOT do on this machine (the Windows screen says plainly: nothing on this PC is checked by CoAgent; section 6).
2. **Claude Code check.** It finds Claude Code and shows its version. If it is missing it tells you how to install it and waits; if the version is one the gate was not checked on, it says so (Mac).
3. **Your work folder.** The folder the Mac's Claude may work in (the gate needs one) and, optionally, a sub-folder it must never touch. On the PC: the folder the PC's Claude works in.
4. **Install.** Copies the programs and the Claude Code add-on into CoAgent's own folder. Nothing is written into your Claude Code settings.
5. **Start at login?** Yes/No for the small CoAgent icon in the menu bar (Mac) or tray (PC).
6. **Link the two machines** (can be done now or later from the icon): the Mac shows a code, you type it on the PC, then both screens show three words and you confirm they match.
7. **Done.** A "Start Claude with CoAgent" button opens a Claude Code window already wired up.

**What runs afterwards.** The CoAgent icon (menu bar / tray). When you link: on the Mac, CoAgent's program with the gate and the audit log, plus the meeting point (relay) on the home network, **only while a session is on**, as you ruled for home-network tests; on the PC, CoAgent's program without gate or log. "End session" in the icon menu stops the relay and the session. The icon's window shows the activity list you saw in Terminal window 4.

**Linking without a USB stick.** Today's invitation line is about 360 characters (the file on the stick was 360 bytes in the rehearsal, `30b_STATUS…:45`): too long to type. It works once and for 10 minutes (sheet step 6). The product already contains a short-code form, `7-harbor-violin-mango` style (three words from a 1,296-word list plus a number, `crates/coagent-crypto/src/pake.rs:3-8`), which is safe to type because a guess can be tried only once against a live pairing [**AMENDED 2026-12-07 (Friday): the Opus trust-step read found this false as built at `c5aba93`; by Kam's ruling on card `general-c2c-pair-code-trust-read-broken-1207` = a the promise is "at most one guess per machine per code", with the exception that a restart of CoAgent on the PC while the code is live forgets the failure; the fix is in build and unchecked at this amendment (see `03_architecture-design.md`, the PAKE row)**]; the relay already supports it (`crates/coagent-relay/src/frame.rs:325-330`). The daemon does not use it yet: it pairs only with the long line (`crates/coagent-daemon/src/engine.rs:1620`, `:1748`). Wiring the short code into the daemon is new code (lane PAIR-CODE, section 7). Until then the app can carry the long line for you (copy and paste, or saved to and read from a stick by the app, no terminal). Either way the three-word check that already exists (`docs/DAEMON.md:430-437`) runs on both screens afterwards.

**Your decisions** (each: question, options, my recommendation):
1. **Must the first click-through test wait for the short code?** a) yes, the first test uses the short code; b) no, the first test carries the long line by copy/paste or stick inside the apps, and the short code follows. **Recommend b**: the installer, services and wizard are most of the work and you can test them sooner; the pairing screen is swapped later.
2. **Where is the CoAgent add-on loaded into Claude Code?** a) only in Claude windows opened by CoAgent's "Start Claude with CoAgent" button (the way it was rehearsed); b) installed into your Claude Code for one folder; c) installed for every Claude session. **Recommend a**: today a plugged-in session blocks every Claude Code settings change and is blocked completely when CoAgent's program stops (`docs/DAEMON.md:819-821`, `:828`); b and c were never measured.
3. **The PC's Claude: skip all permission prompts as in the tests (your card C-1), or ask as normal?** a) ask as normal (default); b) skip, with a red warning in the wizard, for development only. **Recommend a** for the installer; b stays available behind a setting.
4. **Signing for the first test.** a) unsigned, you click past one warning per machine (section 7 says exactly what you will see); b) wait for signatures. **Recommend a.**
5. **Signing for anyone else.** Apple: the Apple Developer Program, USD 99 a year (Apple page, read today). Windows: Microsoft's service (formerly Trusted Signing, now "Artifact Signing") is open to **individuals only in the US and Canada**; in Australia only an organisation can use it (Microsoft page, read today). Your earlier ruling named Microsoft's service (road map row G62). a) Apple yes, Windows through a registered business of yours with Microsoft's service; b) Apple yes, Windows with a certificate bought from a certificate authority (prices not read); c) stay unsigned, private use only. **Recommend c until a second person is invited, then a** (if you have or want a business entity), else b.
6. **Does the app check for updates?** a) never; b) it checks only when you press "Check for updates", shows what changed, and installs only on your yes; c) automatic. **Recommend b** (the design already says "never updates itself silently", road map G62).
7. **Uninstall: keep or delete the filed audit logs?** a) always ask; b) always keep. **Recommend a**, with "keep" pre-selected (the program never deletes filed logs, `crates/coagent-daemon/src/main.rs:53-54`).

## 2. The manual steps today, and who does each one in the application

"Installer" = done once at install. "Wizard" = a screen the owner clicks. "Service" = the app does it in the background. "Owner" = still the owner, and why.

| Step today (sheet section 3, and the preparation before it) | Who does it in the application |
|---|---|
| Coordinator: clone and build the four programs (`coagentd`, `coagent`, `coagent-mcp`, `coagent-hook`; sheet line 16) | Build pipeline (section 7); the installer ships them inside the app |
| Coordinator: `preview/demo/setup.sh <root> <bin>` (folders `ws-h`, `ws-h/secret`, plugin folders; `preview/demo/setup.sh:31-34`) | Installer + wizard screen 3 (work folder, excluded sub-folder) |
| Coordinator: plugin folder by `preview/make-plugin.sh` (absolute paths baked into `.mcp.json` and `hooks/hooks.json`; `preview/plugin-template/.mcp.json.tmpl:4-5`, `hooks/hooks.json.tmpl:10`, `:22`) | Installer (the app renders the same two templates in Rust; section 5) |
| Coordinator: `model.txt` with the model id (sheet step 10) | Gone: the app starts Claude Code without `--model` (your default model), unless you set one |
| PC helper: re-prepare work order (bundle, build, tests, hand-written MCP-only plugin, `start-T.txt`, `join.cmd`, `run-agent.cmd`, fake `USERPROFILE`; `2_Project_Files/friday/briefs_drafts/2026-12-01_windows-pc_WO-T_reprepare_at-740903a.md` steps 1-9) | Installer on the PC (programs, MCP-only plugin, data folder inside the real profile). The fake `USERPROFILE=C:\wdcU\prof` is not needed: the app's data folder is inside the real profile (section 4) |
| Step 1: start the relay on the Mac's home-network address, `--allow-non-loopback`, `--identity-file` | Service, started at "Link" / "Start session", stopped at "End session" (your ruling, card `general-c2c-win-mac-relay-home-network-1120`) |
| macOS "incoming connections" dialog (sheet step 1) | Owner, once: only macOS can ask it. The Mac's firewall read "disabled" on 2026-11-22 (`17_C1-first-link-sheet-2026-11-23.md:70`); the home-network listen was never rehearsed |
| Step 2: start `coagentd --gate --workspace … --exclude … --gate-dir … --audit --relay-url … --relay-pin …` | Service (the app reads `url:` and `fingerprint:` from the relay as the sheet's `sed` did) |
| Step 3: status check `gate: on audit: on` | Service; shown as a green line in the icon's window |
| Step 4: PC, start `coagentd` | Service on the PC (no `--gate`, no `--audit`: refused there, `main.rs:118`, `:136`) |
| Step 5: make the invitation, write it to the stick; clear an old one with `end` | Wizard screen 6 (Mac): "Link a computer" makes the invitation; if one is waiting, the app offers "replace it" (it sends `end`, then `invite`, as the sheet's recovery block did) |
| Step 6: carry the stick | Wizard: copy/paste or app-handled stick (first test); typed short code (after PAIR-CODE) |
| Step 7: PC `join.cmd` | Wizard screen 6 (PC): paste box or code box; the app sends `join` |
| Step 8: `connected: True` | Service; both screens turn green; then the three-word check (wizard) |
| Step 9: `coagentd watch` | The icon's activity window (same data: the `activity` request, `docs/DAEMON.md:180`) |
| Steps 10-11: `claude --model … --plugin-dir …` in the work folder; trust-folder question; `/mcp` check | "Start Claude with CoAgent" button opens a Terminal (Mac) or console window (PC) running `claude --plugin-dir <app's plugin folder>` in the work folder. **Owner:** answers Claude Code's own trust-folder question once and signs in if asked: these are Claude Code's screens, not ours. `/mcp` check: the app checks instead that the program saw the tools load (REASONED; the exact signal is NOT ESTABLISHED) |
| Step 12: PC `run-agent.cmd` (headless agent, prompts skipped) | "Start Claude with CoAgent" on the PC, an interactive window by default (decision 3) |
| Steps 13, 15: prompts pasted into Claude | **Owner**: talking to his own Claude is the product, not set-up |
| Step 13: answering the gate's questions | **Owner**: that is the protection; nothing in the app may answer them |
| Step 14: read the activity window | Owner reads the icon's window |
| Steps 17-20: count, grep, seal, grep the audit log | Icon menu "File away the log (seal)" sends `audit_seal`. Showing the previews has no product command today (L6, `crates/coagent-daemon/src/ipc.rs:34-48`): first test shows count and "filed" state only; a viewer is a later lane |
| Steps 21-25: Ctrl-C in four windows in order | "End session" in the icon menu: the app stops the PC's daemon, then the Mac's daemon, then the relay (the sheet's order), and tells the owner to close the Claude windows it opened, which are blocked once the Mac's daemon has stopped (`docs/DAEMON.md:819-821`). The Claude windows are the owner's; the app does not close them |
| Delete the line file on the stick | Gone (the app never writes the line to disk in the copy/paste or code paths) |

## 3. Shape of the application

### Facts the choice rests on (web, read 2026-12-06)

| Fact | Source |
|---|---|
| Tauri core crate latest listed: v2.13.0, released 28 Nov (year not shown on the page) | https://github.com/tauri-apps/tauri/releases |
| Tauri v2 bundles extra programs as "sidecars": `bundle.externalBin`, each file named with a `-<target triple>` suffix, started from Rust with `app.shell().sidecar("name")`, permission `shell:allow-spawn` | https://v2.tauri.app/develop/sidecar/ |
| Tauri v2 Windows installers: WiX `.msi` (built only on Windows) or NSIS `-setup.exe`; NSIS installs per user by default into `%LOCALAPPDATA%` and "does not require Administrator privileges"; WebView2 options from a download bootstrapper to a 127 MB offline installer | https://v2.tauri.app/distribute/windows-installer/ |
| Tauri v2 macOS: app bundle and DMG; "distributing outside the App Store also requires notarization" | https://v2.tauri.app/distribute/ |
| Tauri updater: its own signing key pair, signature check "cannot be disabled"; the app calls `check()` itself, so a manual "check for updates" is possible | https://v2.tauri.app/plugin/updater/ |
| Apple Developer Program: "$99 annual membership"; Developer ID and notarisation for distribution outside the Mac App Store | https://developer.apple.com/programs/ |
| An app that is not notarised: System Settings, Privacy & Security, "Open Anyway" (available about an hour after the first try), then the login password; the page's version selector shows macOS 27 | https://support.apple.com/guide/mac-help/open-a-mac-app-from-an-unknown-developer-mh40616/mac |
| Artifact Signing (formerly Trusted Signing): "Public Trust certificates are available to organizations in the United States, Canada, the European Union, the United Kingdom, Australia, … Individual developers must be located in the United States or Canada"; needs a paid Azure subscription; identity validation 1 to 30 business days for organisations | https://learn.microsoft.com/en-us/azure/artifact-signing/quickstart ; https://learn.microsoft.com/en-us/azure/artifact-signing/faq |
| Artifact Signing "Starts at $9.99/month"; SmartScreen: an unsigned file shows "Windows protected your PC" and the user "must choose 'Run anyway'"; a signed new file is still "flagged as unrecognized until reputation accumulates" (weeks, hundreds of installs); "EV certificates no longer bypass SmartScreen"; on Windows 11 "Smart App Control will block execution of unsigned files unless the file has a positive reputation" | https://learn.microsoft.com/en-us/windows/apps/package-and-deploy/smartscreen-reputation |
| Claude Code plugins: `${CLAUDE_PLUGIN_ROOT}` resolves in hook `command`/`args` and MCP `command`/`args`; `engines.claude-code` semver range (needs Claude Code 2.1.323+); `defaultEnabled`; `claude plugin install --scope user|project|local` | https://code.claude.com/docs/en/plugins-reference ; https://code.claude.com/docs/en/plugins/cli-reference.md |

Not read: the Apple notarisation documentation page (it did not render; what I know of hardened runtime and `notarytool` is general knowledge, NOT READ); Artifact Signing's own pricing page (it shows no figure); any OV certificate vendor's price; Tauri tray-icon page; Rust GUI crates' current versions.

### Three ways to build it

| | A. Tauri 2 app, the four programs as sidecars | B. Native Rust tray app (pure Rust GUI, e.g. egui or Slint, plus tray crates) | C. Platform installers (.pkg; WiX MSI or Inno Setup) around a local web wizard served on 127.0.0.1 |
|---|---|---|---|
| What the owner sees | A normal app with a polished wizard window and a menu-bar/tray icon; DMG on the Mac, setup.exe on the PC | The same icon; a plainer wizard window | The OS's own installer screens, then a browser tab for the wizard; an icon only if a tray program is added anyway |
| Build effort | One app for both systems; Rust back end that can call the daemon through the existing `coagent-ipc` crate (as `coagentd ctl` does, `main.rs:283-310`); a small web UI (a second language in the repository) | All Rust; every screen drawn by hand; installers still needed (A's bundler is not there) | Two installer projects plus a hardened loopback web server (the road map puts that server in the CONSOLE lane, G60, with its own G1 check) |
| What must be signed | The app bundle and every sidecar inside it (Mac: Developer ID + notarisation; PC: the setup.exe and the .exe files) | The same | The same, plus the `.pkg` with an installer certificate (general knowledge, NOT READ) |
| Size | NOT MEASURED. Known today: debug builds on the Mac were `coagentd` 24,290,304 bytes, `coagent` 10,217,376, `coagent-mcp` 3,228,896, `coagent-hook` 2,529,712 (`30b_STATUS_T_REHEARSAL_3_2026-12-01.md:127`); release builds were never measured; Tauri adds the app itself; on Windows WebView2 is a download or up to 127 MB if bundled | NOT MEASURED; no web view | NOT MEASURED |
| Updates | Tauri updater (own key pair) behind a button | Hand-built | OS installer re-run |
| Risk | A web view in a security product (it must load only bundled pages, never remote content); Tauri's dependency tree must pass `deny.toml`'s licence allow-list (NOT READ against it) | GUI polish and accessibility cost; the owner asked for a "clean visual installer" | A browser tab that any local page could try to talk to; macOS `.pkg` installs usually ask for an administrator password (general knowledge) |

**Recommendation: A, Tauri 2.** It is the only one that gives both a polished wizard and per-user installers on both systems from one project; its sidecar model matches a product that is already four separate programs; the Windows NSIS installer needs no administrator rights (Tauri page above), which matters because CoAgent's data folder and pipe are per user (section 4). Keep its build in its own Cargo workspace (section 7) so the product's `Cargo.lock` and licence check are not changed by the app's dependencies. Rules for the web view, as G1 items: load only bundled files; no remote URL ever; peer text never shown in it (the activity window shows only what `coagentd watch` shows, escaped by the same rule, `crates/coagent-daemon/src/watch.rs:10-12`).

## 4. Services after installation

### What must run, where

| Machine | Program | When | Why there |
|---|---|---|---|
| Mac | the CoAgent app (icon) | at login, if chosen at wizard screen 5 | it starts and stops everything else |
| Mac | `coagent relay --listen <home address>:7443 --allow-non-loopback --identity-file <data>/relay.id` | **only while a session is on** | the PC's program cannot host a relay ("This build cannot host a relay", `main.rs:61`, `:14`); your ruling: home-network listen only during a session (sheet line 26). The daemon's own relay child listens on `127.0.0.1` only (`crates/coagent-daemon/src/relay_child.rs:314-315`), which is why the sheet runs a separate relay. `--identity-file` keeps the fingerprint the same across sessions (`crates/coagent-cli/src/args.rs:14-16`), so the daemon's `--relay-pin` stays valid |
| Mac | `coagentd --data-dir <data> --gate --workspace <folder> [--exclude <glob>] --gate-dir <plugin folder> --audit --relay-url … --relay-pin … --idle-exit-secs <n>` | first deliverable: during a session, started after the relay (the sheet's order); later: always on | the gate needs `--workspace` and `HOME` (`main.rs:244-255`); a Claude session opened with the add-on is blocked when this program is not running (`docs/DAEMON.md:819-821`) |
| PC | `coagentd.exe --data-dir <data>` (no `--gate`, no `--audit`) | during a session | both flags are refused on Windows (`main.rs:118`, `:136`; texts `engine.rs:98`, `crates/coagent-daemon/src/audit.rs:55`) |
| PC | Claude Code with the MCP-only add-on | when the owner presses the button | — |

The PC opens no listening port: it connects out to the Mac's relay. No firewall prompt came on the PC in the two-machine runs (`windows/2026-11-23_WO-7_part2_results.md:7`, `windows/2026-11-23_WO-14_4_results.md:7`).

### How they are started and kept running

- **Mac, first deliverable:** the app starts the relay and the daemon as its own child processes at "Start session" and stops them at "End session". The app itself starts at login through a per-user launchd agent in `~/Library/LaunchAgents/` (or the system's login-item list; REASONED; which one Tauri's autostart uses is NOT READ). Later, when the daemon should run between sessions, it gets its own per-user launchd agent with `KeepAlive` and an explicit `HOME` in the agent file (whether launchd sets `HOME` for agents: NOT ESTABLISHED, so set it).
- **Two things in the daemon need new code before it can run as a background service** (lane DAEMON-SERVICE, section 7): (1) it exits after `--idle-exit-secs` with no session and no client (default 600 s, `engine.rs:198`, checked at `engine.rs:3005`), so a kept-alive service would restart every ten minutes; it needs a "never idle-exit" setting (the sheet used 86400). (2) On Windows it stops cleanly only on Ctrl-C (`engine.rs:555-575`); a background child has no console to receive one, and killing it is the crash path ("closing its window does not [stop it cleanly] (that is the crash path; not run on Windows)", `main.rs:63-64`). The IPC command list has no stop command (`ipc.rs:34-48`, 13 names). A same-user `shutdown` request is the smallest fix.
- **Windows: why not a Windows service.** The pipe admits only the logon session that created it: its access list has one entry, the logon SID of the daemon's own process token (`crates/coagent-ipc/src/windows.rs:14-17`, `:170-175`). A Windows service runs in another logon session, so the owner's Claude Code could not reach it (REASONED from those lines), and its `USERPROFILE` would not be the owner's, which the data-folder rule needs (`docs/DAEMON.md` §6a rule 5, lines 573-592). **Recommendation:** the tray app starts at login from the per-user `Run` key (or Startup folder) and starts `coagentd.exe` as its child, in the owner's own logon session. A per-user scheduled task "at log on" may run in the same logon session or not: NOT ESTABLISHED, so not chosen.
- **Windows data folder:** `%USERPROFILE%\AppData\Local\CoAgent\data`, built from the text of `USERPROFILE` itself, because the rule compares the profile part byte for byte and refuses a different letter case (`docs/DAEMON.md:573-592`). The walk refuses reparse points (`docs/DAEMON.md:595-601`), so a folder redirected by a sync service is refused; `AppData\Local` was not checked on the owner's PC: NOT ESTABLISHED.
- **Mac data folder:** `~/Library/Application Support/CoAgent/data`. The socket path must stay at or under 103 bytes (`preview/demo/setup.sh:14`); this path's length depends on the user name (REASONED; checked by the app at install).

### How the owner sees and stops them

The icon menu: "Session: on/off", "Link a computer", "Start Claude with CoAgent", "Activity", "File away the log (Mac)", "End session", "Quit CoAgent". The Activity window polls the `activity` request (`docs/DAEMON.md:180`) and prints what `coagentd watch` prints, starting with "Only you see this. Nothing here is sent to the other side." (sheet step 9). Open item carried from the road map: another program of the same user can write onto a terminal viewer (G39); the app's own window removes that particular route, but the window itself is a new surface to check (G1).

The app must not offer a "send" button: a send over IPC is not gated (L5; `docs/DAEMON.md:888-896`).

### Firewall

Mac: the relay is the only listener on the network; macOS may ask once whether CoAgent may accept incoming connections (only if its firewall is on; it read "disabled" on 2026-11-22). Whether macOS also asks a local-network permission for the app's children: NOT ESTABLISHED; the first test records it. PC: none expected (above).

### Clean uninstall

Mac: icon menu "Uninstall CoAgent…": stops everything, removes the launchd agent(s), the plugin folder and the app; asks about the data folder (decision 7). PC: the NSIS uninstaller in Settings, Apps: removes the `Run` entry, programs and plugin folder; asks about the data folder. Neither touches Claude Code's settings, because the install never wrote there (section 5).

## 5. Claude Code integration

- **Finding Claude Code.** The app runs `claude --version` through the owner's login shell on the Mac (an app started from the Dock does not get the shell's search path: general knowledge) and from the `Path` on the PC, then a short list of usual install places (NOT ESTABLISHED for these two machines; the wizard lets the owner point to it). Seen versions: 2.1.330 on the PC on 2026-11-21 (`windows/2026-11-21_machine-report.md:57`); 2.1.333 in the rehearsal (sheet L16); **2.1.337 on this Mac today** (MEASURED, `claude --version`, 2026-12-06).
- **Missing.** The wizard shows where to get Claude Code and a "Check again" button. It does not install Claude Code itself (that is someone else's installer and the owner's sign-in).
- **Version the gate was not measured on.** The read path was measured on 2.1.332 only; "on them a read may be refused (fail closed: nothing is handed out)" (`docs/DAEMON.md:878-886`). The rehearsal's 2.1.333 released both reads (sheet L16). The wizard shows a yellow line: "This Claude Code version (x) was not checked with CoAgent. If the agent's reads are refused, nothing is lost; tell the coordinator." It does not refuse to install. The plugin's floor: the hook's `onFailure: "block"` needs Claude Code 2.1.295 or later (`preview/demo/setup.sh:44`); the plugin can state this in `engines` (needs 2.1.323+, docs above).
- **Where the add-on lives and how it is loaded (decision 2).** The app writes the plugin into its own folder (Mac: `~/Library/Application Support/CoAgent/plugin`; PC: `%LOCALAPPDATA%\CoAgent\plugin`) from the two templates, with absolute paths to the bundled programs (as `make-plugin.sh` does, `preview/make-plugin.sh:4-6`; it refuses a folder under `~/.claude` or `$CLAUDE_CONFIG_DIR`, `:8-10`, and the app keeps that rule). "Start Claude with CoAgent" opens a terminal window in the work folder running `claude --plugin-dir <that folder>`. Reasons: `--plugin-dir` is the only load path measured with the gate (`docs/DAEMON.md:884-886`); a session that loads the plugin is always decided and is blocked when the daemon stops (`:819-821`), and every settings change in it is blocked (`:828`), so installing it for every session would put all of the owner's Claude work behind CoAgent; the preview's own rule was settings checksums equal before and after (`preview/demo/setup.sh:46-47`, `:90-91`). **This departs from the brief's wording** ("installs or registers the plugin … for the owner's own Claude Code sign-in folder"): nothing is registered there; the owner's own sign-in is used because the window runs his own `claude`.
- **Mac plugin:** `.mcp.json` plus `hooks/hooks.json` (`PreToolUse` matcher `*` and `ConfigChange`, 30 s, `onFailure: "block"`; `preview/plugin-template/hooks/hooks.json.tmpl:4-28`).
- **PC plugin: MCP only, no hooks.** The Windows hook template, if loaded, "BLOCKS EVERY TOOL CALL" because the gate is refused there (`preview/plugin-template-windows/README.md:20-24`); the PC's working entry was written by hand as MCP-only (`…/README.md:17-18`; work order step 8d).
- **Paths.** The renderer is ported into the app in Rust; `preview/lib/pvpaths.py` needs `python3`, which the app should not depend on (REASONED). Whether to use `${CLAUDE_PLUGIN_ROOT}` instead of absolute paths: not for a `--plugin-dir` folder the app writes (absolute paths are what was measured).
- **Permission mode.** The Mac window starts Claude Code with no permission flag; the rehearsal's Claude Code started in "auto" mode and the gate still asked before each call (sheet L14). The PC window: decision 3.

## 6. What the wizard must say (from the sheet's limits)

Each line is shown where it applies, in plain words, never implying a protection that is absent.

| Limit | Where | Words (draft) |
|---|---|---|
| L1, L2 | PC welcome, PC "done", PC icon window header | "On this PC CoAgent does not check what Claude does and keeps no log. Claude Code's own permission questions are the only check here." |
| L3 | Mac, log screen | "The log keeps what this Mac sent (kind and a short blanked preview). It does not keep what the PC sent, or your answers to the gate." |
| L4 | Mac, "Start Claude with CoAgent" | "Every Claude window opened from CoAgent is checked, linked or not. If CoAgent stops, those windows are blocked until it starts again. Claude windows you open yourself are not checked." |
| L5 | Mac, activity window footer | "A message sent by another program running as you is not checked." |
| L6 | Mac, log screen | "There is no way yet to verify the log." |
| L7 | both, header | "CoAgent mode: APPROVE (asks before each action). ALLOW is not available yet." |
| L8 | activity window | "This list is lost when CoAgent stops. It shows what CoAgent decided, not what then ran." |
| L9 | Mac, about | "Unread messages from the PC are kept in a file only you can read until Claude reads them." |
| L10 | log screen | "Email addresses are blanked in the log, not on screen." |
| L11 | Mac, before first session | "Nothing you send is scanned for secrets. Each send asks you first." |
| L12 | both, session screen | "If CoAgent or the network stops during a session, end it and link again." |
| L13 | log screen | "A message recorded and then not delivered still shows as sent." |
| L14-L16 | Mac, Claude Code check | the version line of section 5 |
| relay | Mac, session screen | "While a session is on, this Mac listens on your home network on port 7443." |

## 7. Build plan

### Lanes (disjoint file sets)

| Lane | Owns | New or touched | Check | Order |
|---|---|---|---|---|
| APP-SHELL | `apps/desktop/**` (new Tauri project in its own Cargo workspace; depends on `crates/coagent-ipc` by path); root `Cargo.toml` `exclude` gets one entry | new; one line touched | G2 + a G1 read of the web-view rules and the IPC client (it must offer no `send`) | first |
| PLUGIN-RENDER | `apps/desktop/src-tauri/src/plugin/**`, `apps/desktop/templates/**` (copies of the two templates; Windows MCP-only) | new | G2: rendered files byte-compared with `make-plugin.sh`'s output on the Mac and with the PC's hand-written `.mcp.json` | parallel with APP-SHELL (separate module folder; APP-SHELL does not edit it) |
| DAEMON-SERVICE | `crates/coagent-daemon/src/ipc.rs`, `main.rs`, `engine.rs` (a `shutdown` request; an idle-exit "never"), new tests `ds_*`, `docs/DAEMON.md` §3/§7 | touched | G1 + PC run (Windows stop path) | parallel with the two above |
| PACKAGING | `apps/desktop/src-tauri/tauri.conf.json`, `apps/desktop/scripts/**` (build the four programs in release, copy them with the target-triple suffix), autostart and uninstall code `apps/desktop/src-tauri/src/service/**` | new | G2 + a click-through on each machine | after APP-SHELL's skeleton |
| WIZARD-WORDS | `apps/desktop/ui/text/**` | new | R, then the owner reads the screens | parallel |
| PAIR-CODE | `crates/coagent-daemon/src/engine.rs`, `invite.rs`, `ipc.rs` (an `invite {code: true}` and `join {code, relay}`), tests `pc_*`; crypto and relay unchanged | touched | G1 | after DAEMON-SERVICE merges (same files) |

Toolchain note: Tauri's MSI is built only on Windows; NSIS can cross-build from macOS but is "less tested" (Tauri page). Build the PC installer on the PC by a work order, as the programs were built there before (`windows/2026-11-21_machine-report.md:11`: MSVC and the Windows SDK present).

### First deliverable (D1): the smallest pair that replaces the whole sheet on the home network

Contents: APP-SHELL, PLUGIN-RENDER, PACKAGING, WIZARD-WORDS, DAEMON-SERVICE. Pairing by the long line carried inside the apps (decision 1 b). On the Mac: the wizard, relay and daemon started and stopped by the app, "Start Claude with CoAgent", activity window, seal button. On the PC: the wizard, daemon started and stopped by the app, MCP-only plugin, "Start Claude with CoAgent". Acceptance: the sheet's exchange (C2T-1 to C2T-4) runs with no terminal typed by the owner except his own words to Claude; the five gate questions appear as in the sheet; `audit: on`, two own entries, sealed.

**Unsigned for D1, and what the owner will see:**
- **Mac,** if the app is built on this Mac: a file made locally carries no download mark, so Gatekeeper normally does not ask (general knowledge, NOT ESTABLISHED for this build). If it arrives by download or AirDrop: macOS refuses the first open; the owner goes to System Settings, Privacy & Security, clicks "Open Anyway" (offered for about an hour), enters his password, and opens it again (Apple page above).
- **PC,** if the setup.exe is built on the PC by the helper: no download mark, normally no SmartScreen screen (general knowledge, NOT ESTABLISHED). If downloaded: "Windows protected your PC"; he clicks "More info", then "Run anyway" (the Microsoft page names "Run anyway"; the "More info" link is general knowledge). If Smart App Control is on, unsigned files are blocked with no way past (Microsoft page above); unsigned programs built there have run many times in the work orders, which suggests it is off (REASONED; its state was not read).

## 8. NOT READ / NOT ESTABLISHED, and contradictions

**Contradictions with the brief, said plainly:**
1. The brief asks the installer to register the plugin and gate hook "for the owner's own Claude Code sign-in folder". The code makes that costly: a session with the plugin is blocked when the daemon stops and blocks every settings change (`docs/DAEMON.md:819-821`, `:828`), and only `--plugin-dir` was measured (`:884-886`). This design loads the plugin per window instead (decision 2).
2. "After installation, it should launch whichever services are required": the owner's own ruling keeps the Mac's relay on the home network only while a session runs, so the relay is not an always-on service. The always-on part is the app (and later the daemon).
3. The road map's signing line ("Windows through Microsoft's service", G62, note 05:38) cannot be met by the owner as an individual in Australia: Microsoft's page limits individuals to the US and Canada.
4. A short code without a stick needs new daemon code: the short code exists in the crypto crate and the relay, not in the daemon (section 1).

**Not read:** `crates/coagent-daemon/src/engine.rs` beyond the lines cited (in particular whether the daemon starts cleanly with `--relay-url` when the relay is not yet up, and how `verify_start` is wired; the three-word check is cited from `docs/DAEMON.md:430-437` and `ipc.rs:41-43` only); `relay_child.rs` beyond the listen lines; `coagent-relay`'s client: whether it checks the certificate name or only the pin (matters if the app connects the Mac's daemon to its own relay by loopback while the invitation names the home address); `deny.toml` against Tauri's dependencies; `docs/WINDOWS-TESTS.md`; the windows work-order results beyond the files cited; notes 03, 05, 15 directly (only as quoted in the road map); the Apple notarisation page; any certificate vendor's price; Tauri's tray, autostart and single-instance pages.

**Not established:** release sizes of the four programs and of the app; whether WebView2 is present on the owner's PC (Windows 11 normally has it: general knowledge); whether Smart App Control is on there; whether macOS asks a local-network permission for the app's children; whether launchd sets `HOME`; whether a logon scheduled task shares the interactive logon SID; whether `AppData\Local` on the PC passes the reparse-point walk; how the app detects that Claude Code loaded the tools (the sheet's `/mcp` check); the short code's exact discovery of the Mac's relay address and pin (my proposal: the PC wizard asks for the code and finds or is told the Mac's address; the pin is taken from the first connection and is bound into the pairing context, `crates/coagent-crypto/src/pake.rs:10-14`, `docs/DAEMON.md:471-472`, so a wrong relay makes pairing fail rather than succeed; this argument is REASONED and must be the PAIR-CODE lane's G1 subject); the line length of a home-network invitation (360 bytes was the loopback one). The checkout's HEAD (18005d6) is not 740903a; I read 740903a by object only.
