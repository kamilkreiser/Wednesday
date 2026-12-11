# Portability checklist — bringing Wednesday up on another Mac

DevMASTER is the master copy (Kam, 2026-08-25 — one drive for Wednesday and the dev
code; before that the T9 SSD was the master, 2026-07-31 rule). Plug it into any Mac and
everything should be here. These are the ONLY machine-local dependencies; run
through this list on a new machine.

| # | Dependency | On a new Mac | Degrades to |
|---|---|---|---|
| 1 | Claude Code CLI + Kam's login | Install Claude Code, log in to the Max account | Nothing works without it |
| 2 | "Matilda (Premium)" voice (Kam's pick, 2026-07-31) | System Settings → Accessibility → Spoken Content → System Voice → Manage Voices… → English (Australia) → download Matilda (Premium). **macOS 26.6 (2026-09-02): the pane did not show the download option on the new laptop — try System Settings → Accessibility → Read & Speak → System Voice → Manage Voices, or skip; the fallback chain works** | speak.sh falls back: Matilda Enhanced → Moira Enhanced → compact Moira (robotic) |
| 3 | Volume name/mount path | Drive must mount as `/Volumes/DevMASTER` (default since 2026-08-25; was `/Volumes/KK_T9_External_HDD`). If renamed, launcher still works (self-locating) but memory notes referencing the path go stale | — |
| 4 | DevMASTER workspace | Optional read-only context; launcher reports "NOT mounted" and continues | Reduced cross-project awareness |
| 5 | git + ssh | Xcode CLT (`xcode-select --install`). Deploy key lives ON the drive (`3_Access_Keys/github_deploy_rw`, gitignored) — no keychain dependency, portable by design | — |
| 6 | Claude Code auto-memory | Lives in `~/.claude` per machine — NOT portable. Wednesday's real memory is `0_Brain/` (on-drive) by design; treat auto-memory as a cache | — |

Keep this file updated whenever a new machine-local dependency appears.

> **TUESDAY's machine (the Datasec seat): run `Launch_New_Machine.command` (added 2026-11-09, Kam's M5 Studio
> move).** It installs everything below that Tuesday and the Datasec projects use — Xcode CLT, Homebrew,
> the formulae and apps measured on Kamils-Mac-mini, Docker's first launch, the tree's modes and hook,
> Playwright browsers, the `com.tuesday.*` jobs, no-sleep — and lists the steps only Kam can do.
> `--check` measures without changing anything; `--dry-run` prints the plan. **When a new machine-local
> dependency is added here for Tuesday, add it to that script in the same session.**
| 7 | `claude` CLI for the coordination harness's claude seat | Install Claude Code on the new machine (`~/.local/bin/claude`); Max login is per-machine | claude seat fails; gpt seat still works |
| 8 | Codex CLI (gpt seat) | ON-DRIVE: binary at `2_Project_Files/tools/codex-cli/`, auth at `4_Credentials/.codex/` (CODEX_HOME) — portable across Apple-Silicon Macs. npm package bundles per-platform binaries; on a different architecture re-run `npm install` in that folder | gpt seat fails until reinstall |
| 9 | Python for the coordination venv | venv at `2_Project_Files/coordination/.venv` is machine-tied (symlinks to system python). Recreate on a new machine: `python3 -m venv .venv && .venv/bin/pip install treequest` (needs Python 3.11+) | harness won't run until recreated |
| 10 | `wednesday` terminal command | Machine-local: `/opt/homebrew/bin/wednesday` (execs the on-drive launcher; fails politely if T9 unmounted). Recreate on a new machine by copying that 6-line script | typed command won't exist until recreated |
| 11 | Media pipeline (course ingestion) | ON-DRIVE: yt-dlp + faster-whisper venv at `2_Project_Files/tools/media/`; whisper model downloads into `tools/media/models/` (on-drive, portable). Needs machine ffmpeg (`brew install ffmpeg`) | transcription fails until ffmpeg installed |
| 12 | Daily-rhythm scheduler (WED-16) | Machine-local: three launchd plists in `~/Library/LaunchAgents` (com.wednesday.shiftchange 05:30 fleet wrap, com.wednesday.wake 06:00, com.wednesday.close 23:00). Re-run `2_Project_Files/scheduler/install_scheduler.command` **from the drive** on the new Mac (plists embed the drive path at install time). ⚠️ **AND RE-RUN IT WHENEVER THE DRIVE'S MOUNT PATH CHANGES ON AN EXISTING MACHINE — this item said “on the new Mac” only, and that omission is what bit on 2026-09-07:** the plists were installed 2026-09-02 pointing at `/Volumes/KK_DEV_Local/…`, the drive later mounted elsewhere, and all three jobs failed every fire with exit 127 for two days while `doctor.sh` ticked them green. **doctor now stats the plist's script path and warns by name (fixed 2026-09-08), so this can no longer be silent.** Kam ruled 2026-09-08: leave dead jobs dead, re-install on the target machine as a bring-up step — never re-arm session-spawning jobs mid-migration. Optional for true sleep-wake: `sudo pmset repeat wakeorpoweron MTWRFSU 05:28:00` | no scheduled shift-change/wake/close until installer re-run; scripts guard against odd-hour coalesced fires |

13. **tmux** (machine-local, brew): `brew install tmux` — the fleet cockpit
    engine (2_Project_Files/fleet/cockpit/). Scripts are pure shell + tmux
    CLI and travel with the drive; only the binary is machine-local.
14. **iTerm2** (machine-local, brew cask): `brew install --cask iterm2` —
    the cockpit glass. View: `tmux -CC attach -t fleet`. Optional `it2`
    Python API not currently load-bearing.
15. **Scheduler TCC grant (machine-local, GUI-only — REQUIRED for WED-16):**
    launchd-spawned background jobs are DENIED access to removable volumes by
    macOS TCC (no prompt is ever shown; bash exits 126 "Operation not
    permitted" reading anything on the T9 — diagnosed 2026-08-04 23:4x after
    both scheduled fires failed). One-time fix per machine: System Settings →
    Privacy & Security → Full Disk Access → add `/bin/bash` (or at minimum
    grant it Removable Volumes access), then `launchctl kickstart
    gui/$UID/com.wednesday.close` to verify exit 0. ALSO machine-local:
    launchd stdio logs live at `~/Library/Logs/wednesday_{close,wake}.{out,err}`
    (launchd cannot even open stdio paths on the external drive — plists +
    installer point there since 2026-08-04; the scripts' own logs still land
    on-drive in scheduler/logs/ once execution is possible).
15a. **NAS push TCC prompt (2026-10-05, Studio):** the first launchd run of `scheduler/nas_push.sh` (03:30) raised a
    macOS privacy consent request for the homebrew rsync (adhoc-signed) reaching the NAS; the dialog waited on screen and
    rsync blocked 4 h. Fix per machine: answer that dialog with Allow (or grant Full Disk Access to
    `/opt/homebrew/bin/rsync`). Since 2026-10-05 the script stops a silent run after 15 min (rc 7, state `STALLED`), so an
    ungranted machine fails loud and short.
16. **Executable bits on scripts (check after every copy of the project):**
    copying the project through anything that doesn't preserve POSIX
    permissions (cloud-sync round trip, archive extraction, some copy tools)
    strips `chmod +x` from every `.sh`/`.command` file. Symptom: Finder says
    "could not be executed because you do not have appropriate access
    privileges" when double-clicking a launcher (hit 2026-08-05 on
    KK_DEV_Local). Fix from the project root:
    `find . -name "*.sh" -o -name "*.command" | xargs chmod +x`
17. **jq** (statusline dependency) — `tools/statusline.sh` (drive-local copy of
    the DevMASTER shared helper, added 2026-08-05) needs `jq` on each machine:
    `brew install jq`. doctor.sh checks it; missing = statusline degrades to
    the bare `[Wednesday]` label. Launcher refreshes the drive-local copy from
    DevMASTER when mounted and falls back to it when not.
18. **Calendar TCC grant (per machine, per terminal host):** the dashboard's
    `tools/calendar_probe` (EventKit, read-only, compiled on-drive) needs a
    one-time "Allow Full Access" calendar prompt approved on each machine —
    granted on the laptop 2026-08-05; the Studio will prompt on first run.
    doctor.sh warns if the probe can't read calendars.

## Tailscale remote dashboard access (added 2026-08-20)
- **Machine-local:** Tailscale.app (v1.98.2 at install), its login state
  (Kam's Apple-ID private-relay identity, tailnet `tail99c01e.ts.net`), and
  the serve config (`--http=80 / → 127.0.0.1:47787`).
- **New machine bring-up:** `brew install --cask tailscale` → open the app,
  log into the SAME tailnet (Kam authenticates — identities float, never
  assume) → `/Applications/Tailscale.app/Contents/MacOS/Tailscale serve --bg
  --http=80 --set-path=/ http://127.0.0.1:47787`.
- **Known limit:** the GUI-app variant starts at LOGIN, not boot — after a
  reboot the dashboard is tailnet-unreachable until someone logs in (same
  window as the WED-117 scheduler gap). doctor.sh warns when the backend is
  not Running. Serve config itself persists across restarts (proven 2026-08-20
  by a down/up cycle).
- HTTP-not-HTTPS is deliberate for v1: traffic rides inside WireGuard; the
  `tailscale serve` HTTPS-cert path hung on the tailnet's cert toggle
  (admin-console setting) and can be upgraded later if Kam enables it.

17. **File modes after a drive sync (found 2026-08-25, DevMASTER relocation):** Kam's
    unison engine (`!SYNC FILES/devnas-sync.sh`, `perms = 0`) does not carry modes, so
    a synced copy lands scripts non-executable AND the deploy key as 0644 — ssh refuses
    the key and every push fails "publickey". After ANY sync into a copy you will run
    from: `chmod 600 3_Access_Keys/* 4_Credentials/.env` and re-set exec bits
    (`doctor.sh` now checks both). `.git` never syncs — seed it once by copy, then it
    lives by git; `core.sshCommand` in `.git/config` names the key by ABSOLUTE path and
    must be re-pointed when the mount path changes (done 2026-08-25 for DevMASTER).

18. **Stale absolute pointers after moving to another drive/machine (found 2026-08-25,
    first travel session — full write-up in
    `0_Brain/learnings/2026-08-25_travel-drive-stale-pointers.md`):** the sync copies
    credentials perfectly but freezes every stored ABSOLUTE PATH pointing at the old
    volume. Four classes found day one: per-project repo `core.sshCommand` (6 repos
    pointing at unmounted DevMASTER + 2 at a drive dead since May; most launchers
    self-heal at launch, Secuura's only with keychain seeded or
    `SECUURA_ALLOW_ONDISK_KEY=1`); `fleet/cockpit/launchers.conf` (fixed permanently —
    cockpit.sh falls back to the running drive); hardcoded facts in collectors; strict
    parser contracts. **Post-sync ritual on the other machine: run `doctor.sh` — its
    `travel-pointers` check sweeps all project repos' core.sshCommand and warns on
    dangling pointers. Route warnings to the projects' own launchers/agents; never edit
    their repos from Wednesday's hands.**

19. **Laptop sleep kills in-flight agent turns (found 2026-08-25 evening — two s66
    wrap-turn deaths, one a 5-hour lid-closed gap):** the Studio never sleeps; the
    laptop defaults to sleeping on lid-close/idle, and every running Claude turn dies
    with "Your computer went to sleep mid-response". On the laptop, arm
    `caffeinate -dims -t <seconds>` alongside any fleet launch (same action, not
    afterwards). Recovery for a slept turn: re-verify the dead turn's writes, then
    mirror mail + resume tap (the 08-24 dead-turn rule).

20. **Case-consistency of replica names BEFORE any sync leg (found 2026-08-26 — the
    2026-08-25 NAS leg deleted six `!CODING/` folders from DevMASTER):** the NAS share's
    real directory is `!CODING/datasec` while DevMASTER/KK_DEV have `Datasec`. macOS SMB
    resolves both spellings to the same folder, unison compares case-sensitively, and the
    profile runs `prefer = newer` with `confirmbigdel = false` — so the "reconciliation"
    is a mass delete. Before "Sync All Drives" (or any single leg): diff the REAL names
    (`python3 -c 'import os; print(sorted(os.listdir(r)))'` per replica root and per
    `!CODING/`), and after every leg grep its log for `[BGN] Deleting` before trusting
    `Sync finished`. A leg cut by a shutdown writes no summary — read the body. Learning:
    `0_Brain/learnings/2026-08-26_a-sync-that-cannot-refuse-a-deletion.md`. The NAS leg
    stays OFF until the case is fixed (Kam's card `nas-case-fold-datasec`).
21. **Report PDFs — md2pdf deps (added 2026-08-28):** `2_Project_Files/tools/md2pdf/md2pdf.sh`
    renders every report in the house style Kam asked to keep ("The PDF looks great. Keep
    this style going forward"). Machine-local: `pandoc` (brew), **Google Chrome** (headless
    print-to-pdf), `pdftoppm` (brew `poppler`, for the eyeball raster). doctor.sh warns when
    any is missing. Fallback if Chrome is absent: `soffice --headless --convert-to pdf` on
    the pandoc HTML (uglier, still a PDF).

22. **`com.<agent>.chatsync` — Kam's ONE page, and it is MACHINE-LOCAL (added 2026-09-09 on his
    instruction: *"both pages were automatically synced without agent intervention"*).**
    `2_Project_Files/tools/chat_sync.sh` runs every 60s under launchd and does exactly two
    things: `git pull --rebase` then `chat_streams.py`. Before it, Tuesday's replies reached
    Kam's page only when a Wednesday seat happened to pull — a person standing in for a
    mechanism. **The plist does NOT travel** (`~/Library/LaunchAgents/com.wednesday.chatsync.plist`
    here, `com.tuesday.chatsync.plist` on hers); the LABEL is derived from the checkout's folder
    name, so a seat can never run the other seat's job from the wrong tree. On a new machine:
    `launchctl load ~/Library/LaunchAgents/com.<agent>.chatsync.plist`. doctor.sh checks it is
    loaded AND that its log has moved in the last 10 minutes, because loaded is not running.
    **Deliberately no `--autostash`:** on 2026-09-09 a routine `pull --rebase --autostash` on a
    dirty tree left conflict markers in Kam's rulings store and in the chat log, twice in one
    day. A dirty tree makes the cycle SKIP and retry; it never reaches into the working tree.
    The script is self-locating, so it is correct in either agent's checkout unchanged.

## New-Mac bring-up, done end to end (2026-09-02 — Kam's laptop died; replacement MacBook Pro from the KK_DEV_Local travel drive)

The order that worked, so the next dead machine costs an hour, not an evening. Items 1–21
above are the per-dependency detail; this is the run-sheet.

1. **Already there on a firmware-fresh Mac with Kam's Apple ID:** Xcode (so git/CLT), Chrome,
   Brave, Claude.app + `~/.local/bin/claude`, Superwhisper, Office, `jq` (macOS 26 ships it).
   Python is the system 3.9 — not enough for the venvs (item 9/11).
2. **Homebrew needs Kam's password** — the only sudo step. `/bin/bash -c "$(curl -fsSL
   https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"` in a Terminal window
   he can type into (an agent's shell has no TTY for the prompt; opening the window for him via
   `osascript … do script` worked). Then `eval "$(/opt/homebrew/bin/brew shellenv)"` in
   `~/.zprofile`.
3. **GUI apps that need NO password** (download + copy into /Applications, clear quarantine):
   Docker Desktop (`desktop.docker.com/mac/main/arm64/Docker.dmg`), iTerm2
   (`iterm2.com/downloads/stable/latest`), VS Code
   (`update.code.visualstudio.com/latest/darwin-arm64/stable`), Obsidian (GitHub releases —
   the `latest` release is the ANDROID apk; take the newest release whose asset ends in `.dmg`;
   the DMG mounts with a space in its volume name).
4. **Brew formulae, non-interactive:** `node gh azure-cli unison tmux pandoc poppler ffmpeg
   python@3.14 uv git-crypt` — ~4 min. `python@3.14` is what BOTH on-drive venvs
   (`tools/media/.venv`, `coordination/.venv`) point at via `/opt/homebrew/opt/python@3.14`;
   once it exists they work unchanged (proven: faster_whisper + treequest import).
5. **Tailscale is a pkg cask = sudo:** `brew install --cask tailscale-app` in Kam's Terminal.
   First launch then needs TWO GUI approvals — the VPN configuration, then Log in to the
   tailnet (`tail99c01e.ts.net`; the Studio is `mac-studio`). Until both, the CLI BLOCKS
   (doctor's call is now bounded to 4 s).
6. **Docker first launch:** `open -a Docker`, Kam accepts the terms + helper prompt; the
   `/usr/local/bin/docker` symlink appears after that. Fallback added to `~/.zprofile`:
   `PATH=$PATH:/Applications/Docker.app/Contents/Resources/bin` (compose v2 is bundled there).
7. **`wednesday` command:** `/opt/homebrew/bin/wednesday` recreated (execs the launcher on
   DevMASTER, else KK_DEV_Local, else fails politely).
8. **Kam's own credential bundle:** `Setup and System/Machine_Credentials/install_credentials.command`
   (his 2026-06-10 design; interactive passphrase prompts → he double-clicks it). Captured
   tokens age — expect `gh auth login` / `az login` afterwards.
9. **Still GUI-only, per machine:** Matilda Premium voice (item 2); scheduler + its TCC grant
   (items 12/15) — installed on the laptop 2026-09-02 on Kam's word: installer → first kickstart
   exits 126 → Full Disk Access for `/bin/bash` (System Settings → Privacy & Security → Full Disk
   Access → + → Cmd+Shift+G `/bin/bash`) → re-kickstart exits 0 and the on-drive log shows the
   script ran. Known consequence: with the travel drive in the laptop at home at 06:00, the
   laptop AND the Studio each boot a Wednesday; unmounted drive = the laptop's jobs no-op.
   Calendar TCC was already granted on this machine.
10. **Verify:** `doctor.sh` (now also checks node/npm/gh/az/unison/docker), then
    `git -C WEDNESDAY pull --rebase` (the drive's repo lags origin by the Studio's last commits;
    stash the sync churn first — never drop it).

## Machine-local: the repo pre-commit hook (added 2026-09-02 19:4x)

`.git/hooks/pre-commit` (untracked by design) carries TWO refusals: the 2026-08-04 artifact
classes (`__pycache__`/`.pyc`/`.pkl`/`logs/`/`state/`/`out*/`/`seat_scratch/`/`node_modules/`)
and, since 2026-09-02 (ledger w=5, conflict markers reached origin twice in one day through a `;`
chain), **any staged text file carrying a `<<<<<<< ` / `=======` / `>>>>>>> ` line**. After any
fresh clone or a `.git` that did not travel, re-create it.

**SUPERSEDED 2026-09-08 — there is now a TRACKED master copy, so this is one command:**

    cp 2_Project_Files/fleet/hooks/pre-commit .git/hooks/pre-commit && chmod +x .git/hooks/pre-commit

The old instruction ("copy the body from the Studio, or from the 2026-08-04 history entry plus
the 2026-09-02 daily note") asked a stranded seat to reconstruct a guard from a month-old commit
message — a mechanism recorded by its story rather than its path. `doctor.sh` now warns when the
hook is missing AND when it has DRIFTED from the tracked master, because an armed-looking hook
that no longer matches is worse than an absent one. Exercised in all four states 2026-09-08.

---

## Kamils-Mac-mini — Tuesday's machine, brought up 2026-09-09 (what is machine-local HERE)

**This is the record of an actual bring-up, so the next one is a checklist and not an investigation.**
Fresh macOS 27.0 install, arm64. `doctor.sh` went **19 warnings -> 3**. Kam's hands were needed
exactly ONCE.

**The only step that needed his password:** the Homebrew installer. An agent shell has no TTY for a
sudo prompt, so this is his by construction, not by policy:
`/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"`

**`~/.zprofile` DID NOT EXIST and the Homebrew installer does not create it.** It prints the
instruction and leaves it. Without it `brew` and everything it installs vanish from PATH at the next
shell. Written 2026-09-09 with `eval "$(/opt/homebrew/bin/brew shellenv)"` plus the Docker bundle-path
fallback, and **verified by sourcing a fresh login shell** rather than by reading it back.

**Installed by Homebrew (all verified by RUNNING them, not by brew's exit code):** `node` 26.8.1 ·
`npm` 11.19.0 · `gh` 2.100.0 · `az` 2.90.0 · `unison` · `tmux` · `pandoc` 3.11 · `poppler` ·
`ffmpeg` 9.0.1 · `uv` 0.12.10 · `git-crypt` 0.8.0 · `python@3.14` (3.14.7 — what both on-drive venvs
point at).

**GUI apps installed WITHOUT a password — `/Applications` is admin-writable, so an agent can do these:**
Superwhisper 2.18.3 · iTerm2 3.7.0 · VS Code · Google Chrome · Docker Desktop · Obsidian 1.13.7.
**Every one had `spctl -a -vv -t exec` run against it BEFORE the copy** — all returned
`accepted / Notarized Developer ID`. Verify before installing, never after.
**Superwhisper's download URL is not in its web page** (JS app). Get it from the Homebrew cask API
instead — `https://formulae.brew.sh/api/cask/superwhisper.json` gives the exact build URL and the
target app name. Ask the resolver, not the text.

**Voice:** Matilda is NOT available on this machine and the System Voice picker shows a short list.
The fuller list is **System Settings -> Accessibility -> Spoken Content -> (i) beside System Voice ->
Manage Voices**. Kam chose **Moira**, then installed **Moira (Enhanced)** (en_IE) on 2026-09-09;
`speak.sh`'s fallback chain selects it automatically. Doctor's `Matilda Premium not downloaded`
warning is therefore EXPECTED on this machine.

**Scheduler:** `install_scheduler.command` is agent-aware from 2026-09-09 (Kam ruled `parameterise`).
Run it with `WED_AGENT=tuesday`; it refuses an unknown agent and refuses if the matching
`Launch_<Agent>.command` is absent. It arms `com.tuesday.shiftchange/.wake/.close/.nassync` and
**writes `WED_AGENT` into each plist**, because launchd does NOT inherit the environment and a correct
label with a defaulting script still boots the wrong seat.
**Known collision, unresolved and Kam's:** `com.tuesday.close` and `com.tuesday.nassync` both fire at
**23:00** — his "sync at 11pm" predates Tuesday having a close ritual at all. 23:30 for the sync is
the recommendation; his time was left alone.

**Docker:** the first launch prompts are Kam's. Docker Desktop **no longer creates
`/usr/local/bin/docker`** unless the optional admin prompt is accepted; the CLI lives in the app
bundle and reaches PATH only through `~/.zprofile`. `doctor.sh` was corrected 2026-09-09 to ask
Docker itself (daemon probe) rather than to test PATH.

🔴 **THE TRAP THIS MACHINE TAUGHT — read before running `install_credentials.command` anywhere.**
The bundle restores CONFIG, never tokens (Keychain does not sync), and it was captured **2026-06-10**,
so `gh` and `az` come back UNAUTHENTICATED — expected, not broken. Worse: **the June bundle predates
the 2026-06-25 Secuura decommission, so it restored the DEAD tenant `4012a4e8…` as the default
subscription in `~/.azure`, and `kksecura` as the global `gh` account — onto a Datasec-only machine.**
Both were inert (no valid token). The seat was unaffected because the launcher scopes
`AZURE_CONFIG_DIR` / `GH_CONFIG_DIR` to `4_Credentials/`, which is that pattern earning its keep.
**Cause and durable fix:** [[0_Brain/learnings/2026-09-09_quarantine-by-rename-is-not-removal-on-an-additive-sync]]
— quarantine by MOVING into an ignored directory, and fix the BUNDLE, not the machine, or the next
restore repeats it.

**Deliberately NOT on this machine:** Tailscale (Kam, 2026-09-09: *"no tailscale needed on this
machine for now"*) — so the mini is LAN-reachable only. Office, Brave, and the Matilda voice are also
absent; none is needed by the fleet.

**Still GUI-only and still Kam's, unchanged from the run-sheet:** the scheduler's Full Disk Access
grant for `/bin/bash`, Calendar TCC, auto-login and sleep settings for headless use.

## Headless second agent (TUESDAY) — bring-up (added 2026-09-08, Kam's two-machine commission)

**Read `0_Brain/tasks/FIRST-BOOT-TUESDAY.md` first — it is what SHE reads. This is what KAM does.**

🔴 **CORRECTED 2026-09-09 08:0x by Tuesday's first boot, by measurement.** This section used to
open *"the machine is a Time Machine restore of the Studio, so items 1–9 of the run-sheet above
are already satisfied."* **On the machine that actually arrived — `Kamils-Mac-mini`, macOS 27.0,
arm64 — that is false in every part.** Kam's own words at 07:5x: *"this is a new machine freshly
installed."* Measured in the same action as this sentence: **no Homebrew** (`/opt/homebrew` absent),
**no node, npm, gh, az, tmux, unison, docker, pandoc, poppler**, python is the system **3.9.6** (the
venvs need `python@3.14`), and **`/Applications` held only `Claude.app`, `Safari.app` and
`Utilities`** — no Chrome, no Office, no Superwhisper. Xcode CLT and Apple git 2.54.0 WERE present,
and `jq` ships with the OS; those two lines of item 1 survive.

**So the rule is: do not assume the restore happened.** A bring-up section whose first sentence
asserts a provenance ("this machine is a restore of X") is asserting a fact about hardware nobody
has measured — and it silently excuses the next reader from running items 1–9. **Run `doctor.sh`
FIRST and let it tell you which of items 1–9 are actually satisfied on the machine in front of you;
it checks node/npm/gh/az/unison/docker/tmux/homebrew by name.** On 2026-09-09 it printed 19
warnings on a machine this file called ready.

**The full run-sheet above (items 1–10) therefore APPLIES on a fresh install.** What follows is
what is Tuesday-specific ON TOP of it — the gaps that exist whether the machine was restored or
built from nothing:

1. **The drive.** Tuesday's tree is `/Volumes/KK_T9_External_HDD/TUESDAY` (2.1 GB, provisioned
   2026-09-08). It is a working copy of the SAME repo — not a fork — so it pulls and pushes to
   `kamilkreiser/Wednesday` like any other clone.
2. **Her Claude account — the only true blocker, and only Kam can do it.** The keychain entry is
   machine-local; the config dir travels, the secret does not.

       CLAUDE_CONFIG_DIR=/Volumes/KK_T9_External_HDD/TUESDAY/4_Credentials/.claude claude

   then `/login` with the **Datasec** Claude account. Once per machine per agent. Tested
   2026-09-08: an empty config dir answers *"Not logged in · Please run /login"* and builds its
   own `.claude.json`/`projects`/`sessions`, so the namespaces are genuinely separate.
3. **Launch her with `Launch_Tuesday.command`** in that folder — never `Launch_Wednesday.command`,
   which would boot her as Wednesday, reading Wednesday's ledger and Wednesday's inbox. (The
   hostname map is only a fallback; the launcher FILE is what decides.)
4. **Her credentials are deliberately narrow.** She holds the shared fleet keys only (Linear WED
   workspace, AgentMail). **She does NOT hold `MSGRAPH_*`** for the Datasec mailbox/calendar —
   arguably hers, but moving a client's credentials into a seat is Kam's call and it is still open.
   She does not hold the other client's calendar feed and never should.
5. **Her inbox is `tuesday-agent@agentmail.to`** (created 2026-09-08). `inbox_digest.sh` and her
   boot prompt are keyed on the agent, so she never polls Wednesday's.
6. **The `.git/hooks/pre-commit` gap applies to her** — see the section above; one command.
7. **Verify the ssh pointer heals.** Her `.git/config` inherited a key path under `/Volumes/DevMASTER`.
   With DevMASTER unmounted (the normal state on her machine) the launcher rewrites it to her own
   tree's key at boot and prints `[repo] HEALED core.sshCommand`. If DevMASTER happens to be
   mounted the pointer resolves and the heal correctly does nothing.
8. **Headless specifics, all GUI, all Kam's:** auto-login ON (Tailscale's GUI variant starts at
   LOGIN, not boot — without auto-login the machine is unreachable after a reboot) · sleep OFF ·
   Screen Sharing ON so a monitor is optional · ~~Tailscale's two approvals and tailnet login~~ ·
   Matilda Premium voice · Calendar TCC if she is to read one · Docker's first-launch prompts.

   🔴 **TAILSCALE RULED OUT 2026-09-09 by Kam, verbatim: *"no tailscale needed on this machine
   for now."*** So `doctor.sh`'s `⚠ Tailscale.app missing` on `Kamils-Mac-mini` is an EXPECTED
   state, not an open gap — **do not re-raise it, and do not install it on this machine without
   his word.** `doctor.sh` is a shared file both seats run and Tailscale IS wanted on the Studio,
   so the check was deliberately left alone rather than suppressed.

   **What his ruling costs, stated so he can correct it in seconds rather than discover it:**
   Tailscale was the remote-access path for this box. Without it the mini is reachable only on
   the local network (Screen Sharing / SSH over LAN), so **if it is ever run genuinely headless
   and away from Kam, there is no way in.** That is the condition that reopens this — not a date.
   *"For now"* is his scope word and it carries no expiry he set
   ([[0_Brain/learnings/2026-09-06_a-scoped-override-carries-its-own-expiry]]); the trigger to ask
   again is **"this machine needs to be reached from outside the LAN"**, and nothing else.
9. **She does NOT serve a dashboard.** Kam asked for one website; it is served from the Studio and
   her stream renders there under the TUESDAY toggle. `WED_DASHBOARD=1` overrides that if a lone
   Tuesday machine ever genuinely needs its own.
10. **The travel case, which is the weak one.** Both agents from one drive on one machine: the
    physical separation disappears and only `pathguard.py` remains — and it gates WRITES, never
    reads. Test it deliberately before relying on it: run both seats from the single drive and
    verify the toggle still separates them, the guard still refuses, and neither corrupts the
    other's chat stream.

## Nightly NAS sync (added 2026-09-08, s153 — Kam's 14:57 commission)

11. **The launchd job is MACHINE-LOCAL and does not travel.** `com.wednesday.nassync` fires
    `2_Project_Files/scheduler/nas_sync.sh` at **03:30** on the Studio; Tuesday's machine gets
    `com.tuesday.nassync` at **23:00**. Both are installed by the same self-locating
    `scheduler/install_scheduler.command`, which picks the hour from `WED_AGENT` and puts the agent
    in the label so two machines cannot collide in `launchctl`. **On any new machine, or after any
    drive move, re-run that installer** — the plists point at absolute on-drive paths and a stale
    one fires a script that is not there. `doctor.sh` sweeps the job for this seat's agent and warns
    if it is not loaded (exercised both ways 2026-09-08).
12. **`confirmbigdel = true` lives in Kam's file, not this repo** —
    `/Volumes/DevMASTER/!SYNC FILES/devnas.prf`, changed on his explicit authorisation 2026-09-08
    15:37, backup beside it as `.pre-confirmbigdel-2026-09-08`. **It is not carried by this repo and
    it is not carried by the drive sync** (`!SYNC FILES` syncs, but a fresh workspace built any
    other way will not have it). **Check it on any new workspace:** with `batch = true` it ABORTS the
    run on a whole-replica delete, which is the whole point of an unattended job. Its honest scope:
    whole-replica only — the gradual case is `nas_sync.sh`'s deletion alarm.
13. **The alarm's recovery path is per-machine.** Deleted files land in `~/.unison/backup` on
    whichever Mac ran the leg (`backup = Name *`, `maxbackups = 5`, `backuploc = central`) — **not on
    the drives**. So a deletion propagated from Tuesday's machine is recoverable only there. Worth
    knowing before assuming the T9 holds a copy.

14. **⏸ PARKED 2026-09-14 14:2x — Kam, panel 14:25: "Please remove Quen from the system as we won't use it going forward." Model removed (`ollama rm`), server stopped, `models/` empty; the harness + checkers under `2_Project_Files/local-model/` stay for a future trial; `doctor.sh` prints one INFO line (`LM_UNPARK=1` re-enables the check). Nothing below is required on a new Mac while parked.** Local model — ollama + Qwen3 (added 2026-09-14, Kam's panel 11:26 commission: "download
    and implement Qwen 3 30b and use it within the workflow ... assign simple and manageable
    tasks to it").** `2_Project_Files/local-model/`.
    - **Machine-local (Homebrew, per-Mac):** `ollama` itself — `brew install ollama`. The
      `ollama serve` daemon is a plain process, not (yet) a launchd job; start it detached on a
      new machine with `OLLAMA_MODELS=/Volumes/DevMASTER/WEDNESDAY/2_Project_Files/local-model/models
      ollama serve` (background it — macOS has no `setsid`, use Python's
      `subprocess.Popen(..., start_new_session=True)` or `nohup ... &`).
    - **On the drive, portable:** the model weights themselves — `OLLAMA_MODELS` is pointed at
      `2_Project_Files/local-model/models/` so `qwen3:30b-a3b` (~18 GB Q4) travels with the drive
      and does not need re-pulling on a machine that already has this checkout. That directory
      (and `local-model/logs/`) is gitignored — too large/too runtime-local for GitHub.
    - **On a new Mac:** install ollama, start `ollama serve` with `OLLAMA_MODELS` pointed at the
      on-drive path above, confirm with `ollama list` (or `curl http://127.0.0.1:11434/api/tags`)
      that `qwen3:30b-a3b` shows up — if the drive already carries the weights, no pull is needed;
      otherwise `ollama pull qwen3:30b-a3b`.
    - **doctor.sh** warns (does not fail) when `ollama` is not on PATH, when the on-drive
      `OLLAMA_MODELS` directory is missing the `qwen3:30b-a3b` manifest, or when `/api/tags`
      does not answer with that model loaded — exercised both ways 2026-09-14.
    - **Degrades to:** the harness (`local_model_task.sh` + the three pilot tasks under
      `local-model/tasks/`) refuses with a clear exit code (2) rather than hanging; nothing else
      in the fleet depends on the local model, so its absence is silent everywhere else.
15. **Ornith night job — `local-model/night/` (Kam, panel 2026-09-14 18:15:36: "lets use Ornith at night in
    the downtime (when no other agents run). clear system memory before it runs … Set this up as a rule and
    get it working on the backlog."). Rule file:
    `0_Brain/learnings/2026-09-14_ornith-runs-at-night-in-the-downtime-a-standing-rule.md`.** Supersedes
    item 14's PARKED header in one respect: the local runtime is live again, **drive-local this time** —
    binary `2_Project_Files/tools/ollama/ollama` (v0.34.0, not Homebrew), weights under
    `2_Project_Files/local-model/models/` (gitignored; `ornith:35b` ~20 GB, plus `gpt-oss:120b` / `gpt-oss:20b`
    from the 09-14 head-to-head), server `http://127.0.0.1:11434` started by hand (log
    `local-model/logs/ollama_serve_v0.34.log`).
    - **On the drive, portable:** `night/night_run.sh` (the runner: gates → memory clear → queue → harness
      → checker in a `--shared` scratch clone), `night/build_input.sh` (ticket → contract input.json,
      read-only Linear + `git show` at the `ls-remote` develop tip), `night/queue.md` (the curated list,
      pins per line) + `night/done.md` (lines move here with the verdict), `night/log/` (one line per
      decision + `last_run.json`), the plist TEMPLATE `night/com.wednesday.ornith-night.plist`, and
      `night/install_night.command`. Runs land in `local-model/runs/<date>_<ticket>-ornith35b-night/`.
    - **Machine-local (per Mac, ~/Library/LaunchAgents):** the armed job `com.wednesday.ornith-night`
      (23:30 daily) — arm with `bash 2_Project_Files/local-model/night/install_night.command`
      (`--render-only <path>` lint-checks without arming; refuses under `WED_AGENT=tuesday` — Wednesday's
      seat only, like the daily sweep). The Ollama server itself is also a per-boot process (item 14's
      start line, with the drive-local binary).
    - **Machine-local, added 2026-09-15 23:1x:** the armed job `com.wednesday.ornith-receipt` (06:45 daily →
      `night/daily_receipt.sh --post`, ONE counted panel line for Kam — his 18:19 "know progress continues") — arm with
      `bash 2_Project_Files/local-model/night/install_receipt.command` (`--render-only <path>` lints without arming;
      `RECEIPT_DRY=1` on the script prints the line without posting). doctor.sh warns when it is not loaded.
    - **Needs on the Mac:** `tmux` (the pane-census gate reads the `fleet` session), `node`/`npx` (the
      checker's vitest + tsc, from the Secuura source's installed `node_modules` — symlink-farmed, never
      installed), `python3`, `curl`, and the Secuura project mounted read-only at
      `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/` (its `4_Credentials/.env` for the Linear key —
      read, never printed; its `2_Project_Files` as the `--shared` clone source — git READ verbs only there).
      Scratch clones live under `/private/tmp/claude-501/night/` (a stale clone is quarantined by `mv`,
      never deleted).
    - **15b (2026-09-15) — the 24/7 loop, machine-local:** Kam ruled (panel 2026-09-14 21:57) that Ornith
      is not gated to the night — "if you're not pulling up any agents, then you can do the work 24/7". So a
      second job `com.wednesday.ornith-loop` fires `night_run.sh` every 900 s; G1 (the clock) is now
      informational (`NIGHT_CLOCK_GATE=1` restores it) and G2 (the pane census) is the gate; a `mkdir`
      run lock in `night/log/.night_run.lock` stops the two jobs overlapping. Template
      `night/com.wednesday.ornith-loop.plist`; arm on a new Mac by rendering it with the same four
      substitutions `install_night.command` uses (label `com.wednesday.ornith-loop`, stdio
      `~/Library/Logs/wednesday_ornith-loop.{out,err}`) and `launchctl bootstrap gui/$(id -u) <plist>`.
      `doctor.sh` warns when it is not armed. Also new: `night/tip_override.txt` (G6 — a verified tip
      override for a stale object store; expires by itself when origin moves) and the sampler settings in
      `lib/lm_call.py` (repeat penalty + output cap, recorded in every run's meta.json).
    - **Honest limit:** a page-cache purge (`sudo purge`) needs an admin password the seat does not hold;
      the runner measures `memory_pressure` + `vm_stat` after unloading the other models (`keep_alive:0`)
      and skips a ticket under 30 GB available. If Kam wants the purge, the sudoers line is
      `kam_code ALL=(root) NOPASSWD: /usr/sbin/purge` — stated, not done.
    - **doctor.sh** warns when the job is not armed, when `ornith:35b` is not on the drive / not served,
      when the queue is empty, and when the last run exited with anything but 0/3/4; it prints the last
      run's exit + age. Exercised 2026-09-14 (job unarmed → warn; queue 3 → ok; last run rc 3 → ok).
    - **Degrades to:** nothing — the runner refuses with a named gate (rc 3) or an empty queue (rc 4) and
      writes one log line; no seat, brief, or gate depends on it. A PASS is evidence for a Secuura seat's
      morning sweep, never a push.

## 21. The fleet's model weights live OUTSIDE this folder (2026-09-16)

Kam moved his personal 141 GB ollama store onto DevMASTER (`/Volumes/DevMASTER/SYSTEM/ollama`,
his instruction 13:40 + 13:46) and asked for one server, run programmatically (14:11). A server
serves exactly ONE models dir, so the fleet's `ornith` + `gpt-oss` were copied INTO that store and
everything is served from there.

**What this costs:** `2_Project_Files/local-model/models` is no longer the store in use, so this
folder is not self-contained on another machine. On a machine without `/Volumes/DevMASTER/SYSTEM`,
`start_ollama.sh` falls back to the in-tree copy automatically — the fallback is in the script and
is exercised by the `[ -d ... ]` test, not by hope. `OLLAMA_STORE_OVERRIDE` forces either one.

**On a new machine:** bring DevMASTER, or accept the in-tree fallback (which still holds ornith and
gpt-oss — that copy was NOT removed). Kam's own nine models exist only in the SYSTEM store.

**Kam's personal pointers**, set by `local-model/set_ollama_pointers.sh` and machine-local: a line
in `~/.zshrc`, a `launchctl setenv`, and `~/Library/LaunchAgents/com.kam.ollama-models.plist`.
Re-run that script on a new machine. `night_run.sh` deliberately does NOT follow that global — it
pins its own path via `NIGHT_OLLAMA_MODELS`, so a re-pointed global cannot redirect the fleet.

## 22. The Spark (ZGX) DeepSeek endpoint — FRIDAY seat, machine-local (2026-09-23)

Friday reaches the local DeepSeek V4 Flash model on the ZGX Spark through two things that live on the
laptop, not in this repo: the ssh alias `ZGX-Nano-G1n` (written by **NVIDIA Sync** as an `Include` in
`~/.ssh/config`, key-based, user `datasec-rd`, host `zgx-15d5.local`) and a loopback tunnel on
`127.0.0.1:8888` (keepalive form in `0_Brain/reference/2026-09-22_spark-deepseek-v4-flash/HANDOFF.md` §1).
On a new Mac: install NVIDIA Sync and sign in, then open the tunnel. The container on the Spark is stopped
when its RAM is needed elsewhere; reload with `~/DeepSeek-v4-Flash-One-DGX-Spark/run-a2.sh` (~4-5 min).
`doctor.sh` checks both for the friday seat only (warn, never fail).

- **(2026-10-04) Homebrew rsync 3.4+ at /opt/homebrew/bin/rsync** — `2_Project_Files/scheduler/nas_push.sh` (the one-way NAS leg, `com.wednesday.naspush`, 03:30) refuses without it (rc 2). New machine: `brew install rsync`. macOS openrsync lacks `--backup-dir`/`--itemize-changes` parity.

## 23. Ornith 1.5 on oMLX — the night runner's DEFAULT backend (2026-10-08)

Kam, 2026-10-08 18:12 (verbatim): "go with Ornith 1.5 and deploy it. use this instead of the old model."
`night_run.sh` now defaults to `NIGHT_BACKEND=omlx` (Ornith-1.5-35B-A3B-MLX-8bit) and starts the server itself
through `2_Project_Files/local-model/omlx_serve.sh` when a ticket is pending. Ornith 1.0 (`NIGHT_BACKEND=ollama
NIGHT_MODEL=ornith:35b`, item 15) is the named fallback; the runner never switches between them by itself.

- **On the drive, NOT tracked (gitignored `2_Project_Files/tools/omlx/`):** the oMLX 0.7.0 venv
  (`tools/omlx/venv`, Python 3.12, Apple Silicon only — it holds MLX/Metal wheels) and the model folder
  `tools/omlx/models/Ornith-1.5-35B-A3B-MLX-8bit` (HF commit 02440c39bdf7, ~36 GB). Both travel with the drive.
  A different architecture or a broken venv: re-run `2_Project_Files/local-model/omlx_setup_and_download.sh`.
- **Off the drive, machine-local:** oMLX publishes `~/.omlx/bin/omlx-cluster-python` at server start — NOT a
  symlink but a 4-line `#!/bin/sh` shim that `exec`s the drive venv's python by absolute path (read 2026-10-08
  18:35; its mtime stayed 17:37 through four starts, so oMLX leaves an identical shim alone). It is recreated
  automatically on a new Mac; where the drive mounts elsewhere it points at a dead path until the next
  `omlx_serve.sh start` rewrites it. Only used for oMLX's multi-Mac cluster mode, which this setup does not enable. Nothing else is written outside
  the drive (no launchd job, no sysctl, no /Applications install).
- **Runtime state (gitignored `2_Project_Files/local-model/omlx/state/`):** the rendered base path (settings with
  absolute paths, server logs, usage db), the one-entry model_dir symlink, the 10 GB SSD KV cache, pids, the guard
  log and GUARD_TRIPPED marker. Safe to quarantine; rebuilt at the next start.
- **Memory:** ~35 GB resident when loaded (wired 40.6 GiB measured with it loaded, 2026-10-08 18:34). `start`
  refuses below 40 GB available; the guard kills the server on swap growth > 256 MB or memory_pressure free < 10 %,
  and a recorded trip blocks auto-start until a human runs `omlx_serve.sh clear-trip`.
- **Port:** 47780 only (PORTS.md); the script refuses any other.
- **Verify:** `bash 2_Project_Files/local-model/omlx_serve.sh status`; `doctor.sh` checks model folder + script +
  backend default and WARNS when the server is down (normal while idle; night_run starts it on demand).
- **Degrades to:** the runner refuses at G5 with the reason (rc 3) — run Ornith 1.0 deliberately with
  `NIGHT_BACKEND=ollama NIGHT_MODEL=ornith:35b`.

## 24. TRMNL "Kam view" push — Wednesday seat only, machine-local (2026-10-09)
Kam's e-ink view (design `1_Project_Definition/Architecture/2026-10-09_trmnl-view-design.md`, code `2_Project_Files/trmnl/`).
- **Machine-local:** the launchd job `com.wednesday.trmnlpush` (every 900 s, RunAtLoad), rendered from `scheduler/jobs/trmnlpush.plist.template` by `install_all_jobs.sh`, which installs it for the **wednesday** seat only (one pusher per webhook; TRMNL allows 12 posts/hour). Logs: `~/Library/Logs/wednesday_trmnlpush.{out,err}` plus `2_Project_Files/trmnl/logs/push.log`.
- **On-drive:** `TRMNL_WEBHOOK_URL` in `4_Credentials/.env` (0600, gitignored; Kam accepted the URL's exposure on the panel 14:32:47). `push.sh` never prints it and posts at most every 300 s.
- **New Mac:** run `install_all_jobs.sh` from the WEDNESDAY tree with `WED_AGENT` unset; `doctor.sh` warns on the job if it is missing (via `install_all_jobs.sh --check`). Verify one push lands: `push.log` shows `OK: HTTP 200`, then GET the plugin's `merge_variables` (URL via `curl -K -` from stdin) and check `updated`.
- **Not needed:** the `_preview/` render tooling (liquidjs under `_preview/node_modules`, gitignored) is design-time only.

## 25. PostgreSQL 15 keg (Homebrew, keg-only) — Secuura pre-push leg 14 (2026-11-04)
Installed 2026-11-04 ~20:0x AEDT by Secuura Seat R 85th on Wednesday's ruling (`brew install postgresql@15`, keg-only, HOMEBREW_NO_* set), so the keg-gated shell suites in the Secuura pre-push hook's leg 14 (ks949, the KS-1401 058 suite) run for real instead of skipping. Gates 189/190 also use it with their own throwaway data dirs.
- **Machine-local:** `/opt/homebrew/opt/postgresql@15` (15.19_1). It pulled `icu4c@79` and `krb5`, and UPGRADED `libunistring` 1.4.2 -> 1.5 (old keg kept). Brew also created a non-started default cluster dir `/opt/homebrew/var/postgresql@15` (~38 MB): nothing uses it; never start a service on it.
- **No service:** no `brew services` job, no launchd plist; every suite/gate starts its own cluster on a private data dir + 127.0.0.1 port and stops it by pid.
- **New Mac:** `brew install postgresql@15`. `doctor.sh` warns if the keg is missing; absence degrades those suites to SKIP, not FAIL.

## 26. Node 24 for Datasec builders — DRIVE-LOCAL, Tuesday seat (2026-11-10)
- **What:** `2_Project_Files/tools/node-v24.22.2-darwin-arm64/` (official nodejs.org tarball, sha256 `aa9549349e47dffaa42dcf95d6e06ade8c4bdafc980979883b88767670df385a`, checked against SHASUMS256.txt). Gitignored (`2_Project_Files/tools/node-v24*/`), so a fresh clone does NOT have it.
- **Why:** MPS CI pins Node 24 (`ci.yml:58`); the M5 Studio has only Homebrew Node 26. Three MPS builders correctly refused v26 and sat STOPPED ~3 h on 2026-11-10 before anyone noticed (ledger row 11-10 s262).
- **Bring-up on a new machine:** `curl -fsS https://nodejs.org/dist/latest-v24.x/SHASUMS256.txt`, download the darwin-arm64 tarball, compare sha256, `tar -xzf` into `2_Project_Files/tools/`. Seats use it by prefixing `PATH=<that dir>/bin:$PATH` per command (addendum `tuesday/briefs/2026-11-10_MPS-NODE24_ADDENDUM_B1400-B1401-B1409.md`).
- **Broader rule:** after any machine move, check every toolchain the Datasec CI files pin (node, dotnet) against the machine before launching builders.

## 27. DEV-Working NAS share — NETWORK, Tuesday seat (2026-11-11)
- **What:** SMB share `//DotORG@192.168.20.154/DEV-Working` mounted at `/Volumes/DEV-Working` by Kam's macOS login (Finder > Go > Connect to Server). Not on any drive; it lives on the home network.
- **Why:** Kam, 2026-11-11: backups and offloads go there, in a logical, dated folder, so they can be cleaned up periodically. This seat writes only under `DEV-Working/Datasec/Tuesday/<YYYY-MM-DD>_<topic>/`, through `2_Project_Files/tuesday/tools/nas_offload.sh` (copy + sha256 verify + MANIFEST with a REVIEW-AFTER date). `Secuura/` on the same share is the Wednesday seat's: never touched from here.
- **Bring-up on a new machine:** connect to the share as Kam's user; `doctor.sh` warns "DEV-Working NAS not mounted" until it is. Optional: nothing at boot depends on it.
- **Lesson:** `0_Brain/learnings/2026-11-11_nas-dev-working-dated-offload.md`.

## 28. Nightly stale-ticket screen - launchd job + Spark tunnel, Wednesday seat only, machine-local (2026-11-12)
Kam 2026-11-12 11:36: the Spark screens open Secuura tickets nightly (proposals only; a Claude seat confirms before any board change). Code `2_Project_Files/local-model/stale_screen/` (tracked; `runs/`, `scratch/`, `state/` gitignored), commission + report `0_Brain/reference/2026-11-12_spark-stale-ticket-screen/`.
- **Machine-local:** the launchd job `com.wednesday.stalescreen` (01:15; rendered from `scheduler/jobs/stalescreen.plist.template` by `install_all_jobs.sh`, Wednesday seat only; logs in `~/Library/Logs/wednesday_stalescreen.{out,err}`). It needs, on that machine: the Spark tunnel (`local-model/spark/tunnel.sh`, PORTABILITY 22), the Secuura Blockchain checkout and its `4_Credentials/.env` (`LINEAR_API_KEY`, read in-process, never printed) and its deploy-key `core.sshCommand` (for `ls-remote`/fetch of develop INTO the job's own scratch clone), and `python3`. The job's scratch clone (`stale_screen/scratch/clone`, `--shared`, borrows the checkout's objects) is on-drive and regenerable.
- **New Mac:** run `install_all_jobs.sh` from the WEDNESDAY tree with `WED_AGENT` unset. `doctor.sh` warns if the job is not loaded, its last run failed, or it has not run for 3 days. Verify: `bash 2_Project_Files/local-model/stale_screen/tests/arms.sh` (all PASS) then `STALE_FORCE=1 STALE_N=3 bash 2_Project_Files/local-model/stale_screen/nightly.sh`.
- **Degrades to:** the job logs `REFUSED (down|busy)` and exits 0; no screen that night, nothing written anywhere.

## 29. CodeQL CLI bundle — DRIVE-LOCAL, Tuesday seat (2026-11-15)
- **What:** CodeQL bundle v2.27.4 (CLI + standard query packs) unpacked at `2_Project_Files/tools/codeql/codeql/` (gitignored, ~1.2 GB download, kept beside it in `tools/codeql/_dl/`).
- **Why:** ledger 2026-11-15 (w=2 of the 11-11 MPS #181 row): the gate standard's CodeQL pre-scan rows are a list of past misses, so MPS #192 passed two gates and then failed hosted CodeQL on a new query. Gates now run CodeQL's own pack locally when the CLI is present (`tuesday/briefs/2026-11-10_GATE-VERIFIER-STANDARD.md` step 7).
- **Bring-up on a new machine:** it travels with the drive. If missing: `curl -sSL` `codeql-bundle-osx64.tar.gz` and its `.checksum.txt` from `https://github.com/github/codeql-action/releases/download/codeql-bundle-v<ver>/`, compare `shasum -a 256` to the checksum, `tar -xzf` into `2_Project_Files/tools/codeql/`. `doctor.sh` runs `codeql resolve languages` and warns unless javascript, csharp and python are present (both paths tested 2026-11-15: OK, and WARN with the exec bit removed).
- **Degrades to:** gates fall back to the pre-scan rows only.

## 30. CoAgent Windows build cache — MACHINE-LOCAL, outside the project (Friday seat, 2026-11-21)
- **What:** `/Volumes/Laptop-DEV/coagent-xwin-cache` (about 1.1 GB): cargo-xwin's Microsoft CRT/SDK cache for the CoAgent Windows build kit (`scripts/windows/build.sh`, merged to CoAgent main at `a034263`). Cache files only.
- **Why outside the project:** cargo-xwin 0.23.1 refuses a cache path with a space, and every project path has spaces. Kam granted exactly this one folder (card `general-c2c-win-kit-cache-outside-project-1120` = a, 2026-11-21 08:09: "Yes: one cache folder at the top of the drive").
- **Bring-up on a new machine:** it is on the Laptop-DEV drive, so it travels with the drive. If missing, `build.sh --fill-cache` re-downloads it (network, about 1 GB); `--offline` refuses without its `xwin/DONE` marker.
- **Removal:** quarantine the folder (it is only a cache), never delete.
- **Degrades to:** no Windows `.exe` builds on the Mac until refilled. `doctor.sh` warns if the folder or its marker is missing.

## 31. Monday Stuart-meeting list - launchd job + headless claude + Chrome, Wednesday seat only, machine-local (2026-11-23)
Kam 2026-11-23 10:22: the list for the Stuart meeting is built every Monday by 10am and a fleet-activity card carries the download link. Code `2_Project_Files/tools/stuart_weekly/` (tracked; `state/`, `work/` gitignored), commission `0_Brain/reference/2026-11-23_stuart-weekly-job/commission.md`, output in `0_Brain/reference/<date>_stuart-meeting-items/`.
- **Machine-local:** the launchd job `com.wednesday.stuartweekly` (Mon 08:00 Sydney; rendered from `scheduler/jobs/stuartweekly.plist.template` by `install_all_jobs.sh`, Wednesday seat only; plist logs `~/Library/Logs/wednesday_stuartweekly.{out,err}`, the script's own log is `<dated folder>/run.log`). It needs on that machine: the `claude` binary at `~/.local/bin/claude` with Kam's Max login (an auth failure is a loud step failure), Google Chrome and `pandoc` (md2pdf), `python3`, the Secuura Blockchain checkout's `4_Credentials/.env` (`LINEAR_API_KEY`, read in-process, never printed, never given to the model), and the drawer seat key under `4_Credentials/dashboard-cloud/`.
- **Measured trap:** under launchd `claude -p` hangs if its cwd or an `--add-dir` is on the DRIVE (45 s and 60 s watchdog kills, 2026-11-23); from an internal-disk cwd it runs in about 3 s. So the job stages every input into a `$TMPDIR` dir and runs claude there with Read/Grep/Glob only. Do not "simplify" this back to running claude in the project.
- **New Mac:** run `install_all_jobs.sh` from the WEDNESDAY tree with `WED_AGENT` unset. `doctor.sh` warns if the job is not loaded, the last run failed, or none for 9 days. Verify: `bash 2_Project_Files/tools/stuart_weekly/stuart_weekly.sh --dry --no-post --date <a Monday> --out-base <scratch dir>` (does research, layout and render; shares and posts nothing).
- **Degrades to:** a step failure posts one panel line to Kam naming the step and the log; no list that Monday until `stuart_weekly.sh` is re-run by hand (it re-uses a finished research and posts once).

## 32. Local speech-to-text (mlx-whisper) - MACHINE-LOCAL downloads, Apple silicon only, Tuesday seat (2026-12-02)
- **What:** `2_Project_Files/tools/transcribe/transcribe.sh <audio-or-video> <out-dir>` (tracked). The venv `tools/transcribe/.venv/` (about 1.3 GB, mlx-whisper 0.4.3 with mlx 0.32.5, torch, numpy) and the model cache `tools/transcribe/models/` (about 1.5 GB: `mlx-community/whisper-large-v3-turbo`, fetched on first run) are gitignored machine-local downloads. Apple silicon only (mlx); Intel Macs cannot run it.
- **Why:** Kam 2026-12-02 card `datasec-oxpd-steve-part2-local-transcribe-1202` = a: recordings are transcribed on this Mac; transcripts are client material and stay in the out-dir given, never in a repo. Needs `/opt/homebrew/bin/ffmpeg`.
- **Rebuild on a new machine:** `/opt/homebrew/bin/python3 -m venv 2_Project_Files/tools/transcribe/.venv && 2_Project_Files/tools/transcribe/.venv/bin/pip install mlx-whisper`; the model downloads itself on the first `transcribe.sh` run (needs network, about 1.5 GB).
- **Degrades to:** no local transcripts (Teams transcripts still work). `doctor.sh` warns if `import mlx_whisper` fails in the venv.

## 33. NAS share Backup: NETWORK, Friday seat (2026-12-07)
- **What:** the SMB share `Backup` on the home NAS, mounted at `/Volumes/Backup` (by `mount` on 2026-12-08: `//…@192.168.20.154/Backup`, smbfs, mounted by Kam's user; the same NAS as item 27's DEV-Working). Folder `/Volumes/Backup/FRIDAY_coagent_tmp-build_2026-12-07/` holds finished CoAgent check and build folders moved off the Mac's `/private/tmp`, one tar file per folder.
- **Why:** Kam's card `general-c2c-mac-disk-old-build-folders-1207` = a, with his note "Backup / move things to NAS as you need to" (the Mac's internal disk was near its floor).
- **Bring-up on a new machine:** Kam mounts the share in Finder with his NAS sign-in. The archive program is the one tool of this seat known to use it (no search of the tree was made for others).
- **The program that made the archives:** `/private/tmp/arch_nas.run.sh`, MACHINE-LOCAL and gone after a restart (not in this tree). Its rule: a local folder leaves only after its tar exits 0, lists as many entries as the folder holds and is at least as large as the folder's regular files.
- **Degrades to:** with the share absent, the archived build folders cannot be read (they are regenerable build output and check evidence copies); no seat is blocked.

## 34. Android build tools (JDK 17 + Android SDK) - MACHINE-LOCAL Homebrew installs, Tuesday seat (2026-12-11)
- **What:** `brew install openjdk@17` (`/opt/homebrew/opt/openjdk@17`) and `brew install --cask android-commandlinetools` (SDK root `/opt/homebrew/share/android-commandlinetools`), plus SDK packages `platform-tools` (adb), `platforms;android-36`, `build-tools;37.0.0` installed with `sdkmanager` after `sdkmanager --licenses` (Google's free SDK licence, accepted by Tuesday s561). Use with `JAVA_HOME=/opt/homebrew/opt/openjdk@17 ANDROID_HOME=/opt/homebrew/share/android-commandlinetools`. Gradle is NOT installed here (B3080 T4: pinned outside the repo, a kit's call).
- **Why:** OXPd's Android phone app (flow 2, BLE/NFC proximity; kits B3080B/B3088B). Kam 2026-12-11 20:45:05 verbatim: "dont hold back. if we dont have somethign, we can always work around it, create it or find a way through." The machine had no Java runtime and no Android SDK (B3080 drafter, measured 19:56).
- **Rebuild on a new machine:** the two brew lines above, then `yes | sdkmanager --licenses` and `sdkmanager "platform-tools" "platforms;android-36" "build-tools;37.0.0"` with the two env vars set (about 1 GB, network).
- **Degrades to:** no Android build or test on this Mac (the iOS Swift package is unaffected). `doctor.sh` warns if sdkmanager will not run under the JDK, or adb or platform 36 is absent. Not covered: an emulator image or a signed build (Kam's Google sign-in, Sunday).

## 35. Pinned Gradle 9.9.4 + warmed Gradle home - DRIVE-LOCAL, machine-local cache, Tuesday seat (2026-12-11)
- **What:** Gradle 9.9.4 (`-bin.zip`, sha256 `b2e9488498a2495d12f499d55c9a16fc48b1961ef051d384e13276e333de9f9b` as gradle.org/release-checksums publishes it, measured equal) unzipped at `2_Project_Files/tools/gradle/gradle-9.9.4/`, and its Gradle user home `2_Project_Files/tools/gradle-home-x483/`, warmed with Kotlin Gradle plugin 2.5.0, the Kotlin stdlib, `kotlin-test` and JUnit 5, plus `init.d/repositories.gradle.kts` (adds Maven Central to every build run with that home). Both folders are gitignored and never committed. Use with `JAVA_HOME=/opt/homebrew/opt/openjdk@17` (item 34) and `--gradle-user-home <that home> --offline`.
- **Why:** OXPd's Android badge-core module (kit B3088B, seat X483) builds `--offline`; the repository refuses a wrapper `.jar`, so Gradle is pinned outside it.
- **Rebuild on a new machine:** re-run commission B3095 (`2_Project_Files/tuesday/briefs/2026-12-11_B3095_X483-GRADLE-STAGING_COMMISSION.md`): download and verify the zip, unzip, write the init script, ONE online warm-up of the kit's SPEC 1 build files, then the offline proof (about 370 MB, network).
- **Degrades to:** no Kotlin build or test for the Android module on this Mac. `doctor.sh` warns if `gradle --version` under the JDK 17 does not name 9.9.4, or the home's init script or caches are absent.
