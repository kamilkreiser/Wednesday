#!/bin/bash
# Double-click from Finder to launch WEDNESDAY — Kam's personal AI chief-of-staff.
#
# Adapted from the standard project launcher (Secuura/Blockchain template,
# standardized 2026-04-20) but standalone: Wednesday lives on its own volume with
# its OWN second brain (0_Brain/), and references the DevMASTER workspace
# read-only when mounted. Created 2026-07-31 (founding session).

set -u

# ── Resolve the directory this script lives in (handles symlinks + spaces) ──
SOURCE="${BASH_SOURCE[0]}"
while [ -L "$SOURCE" ]; do
  DIR="$(cd -P "$(dirname "$SOURCE")" && pwd)"
  SOURCE="$(readlink "$SOURCE")"
  [[ "$SOURCE" != /* ]] && SOURCE="$DIR/$SOURCE"
done
PROJECT_DIR="$(cd -P "$(dirname "$SOURCE")" && pwd)"
BRAIN_DIR="$PROJECT_DIR/0_Brain"
export PROJECT_DIR BRAIN_DIR

# ── WHICH AGENT IS THIS SEAT (Kam, 2026-09-08 11:56: the Datasec agent is TUESDAY)
# The LAUNCHER FILE decides: Launch_Tuesday.command exports WED_AGENT=tuesday and
# execs this script. The hostname map below is only the DEFAULT, kept so the
# laptop's existing behaviour is byte-identical to before this change. It is
# deliberately not the authority — once the headless Datasec Mac exists its
# hostname is unknown, and a seat that guesses its own client is the failure this
# whole two-agent split is built to prevent.
AGENT="${WED_AGENT:-}"
if [ -z "$AGENT" ]; then
  # THE TREE DECIDES, NOT THE HOSTNAME (Tuesday s2, 2026-09-09 — measured, after this
  # default misbooted a seat). The old map was `Kamils-MBP* -> tuesday, everything else
  # -> wednesday`. Tuesday moved to Kamils-Mac-mini on 2026-09-09, so that map became
  # wrong in BOTH directions on the same day: the mini fell through to `wednesday`, and
  # the MBP still claimed tuesday. Running this launcher directly on the mini therefore
  # handed a Wednesday identity, Wednesday's Secuura scope and Wednesday's ledger to a
  # seat sitting in Tuesday's tree.
  # The folder name is the right discriminator because it is LOCAL: the two trees are
  # clones of one repo, so any tracked file is identical in both, and only the checkout
  # path differs. Hostname stays as a second fallback for the laptop; an unrecognised
  # tree on an unrecognised host REFUSES rather than guessing — Kam's own words in
  # Launch_Tuesday.command: "a seat that guesses its own client is precisely the failure
  # the two-agent split exists to prevent."
  case "$(basename "$PROJECT_DIR")" in
    TUESDAY|Tuesday|tuesday)       AGENT="tuesday" ;;
    WEDNESDAY|Wednesday|wednesday) AGENT="wednesday" ;;
    FRIDAY|Friday|friday)          AGENT="friday" ;;   # Kam 2026-09-23 10:49: the laptop seat is FRIDAY
    *)
      case "$(hostname -s 2>/dev/null || hostname 2>/dev/null)" in
        # 2026-09-23: the laptop's seat is FRIDAY now (Kam 10:49 "changing the name of my laptop agent to
        # Friday"). This fallback only fires for an UNRECOGNISED tree on the MBP; a TUESDAY tree there still
        # resolves by its folder name above. Was: Kamils-MBP* -> tuesday.
        Kamils-MBP*) AGENT="friday" ;;
        *)
          echo "Launch: CANNOT DETERMINE WHICH SEAT THIS IS — refusing rather than guessing." >&2
          echo "  tree: $PROJECT_DIR" >&2
          echo "  host: $(hostname -s 2>/dev/null || hostname 2>/dev/null)" >&2
          echo "  Fix, either one:" >&2
          echo "    - launch the Datasec seat with ./Launch_Tuesday.command (or the laptop seat with ./Launch_Friday.command), or" >&2
          echo "    - export WED_AGENT=wednesday (or tuesday, or friday) and re-run this script." >&2
          exit 2 ;;
      esac ;;
  esac
fi
case "$AGENT" in
  wednesday) AGENT_NAME="Wednesday"; AGENT_UPPER="WEDNESDAY" ;;
  tuesday)   AGENT_NAME="Tuesday";   AGENT_UPPER="TUESDAY"   ;;
  friday)    AGENT_NAME="Friday";    AGENT_UPPER="FRIDAY"    ;;
  *) echo "Launch: WED_AGENT must be wednesday, tuesday or friday, got '$AGENT'" >&2; exit 2 ;;
esac
export WED_AGENT="$AGENT"          # chat_reply.sh reads this to pick its stream

# Tuesday gets her OWN Claude auth namespace (TESTED 2026-09-08: an empty
# CLAUDE_CONFIG_DIR answers "Not logged in · Please run /login" and builds its own
# .claude.json/projects/sessions). Wednesday is deliberately left on the global
# config: pointing her at a fresh one would log Kam's own seat out at its next
# launch, and that is his move to make, not this script's.
# Friday (2026-09-23) gets her own the same way: a laptop seat must not share a login space with
# whatever else Kam runs on the laptop.
if [ "$AGENT" = "tuesday" ] || [ "$AGENT" = "friday" ]; then
  export CLAUDE_CONFIG_DIR="${CLAUDE_CONFIG_DIR:-$PROJECT_DIR/4_Credentials/.claude}"
  mkdir -p "$CLAUDE_CONFIG_DIR"
fi

# PER-SEAT STATE FILES (2026-09-16). Boot step 4 reads these by NAME, so the name has
# to be the seat's own or one seat boots on the other's handover. Two separate defects
# this closes, both measured today:
#   - the pickup was named in NO boot step for EITHER seat. Wednesday read hers by
#     habit; Tuesday did not, so an ongoing instruction to her died at every rotation.
#   - WEEK-INSTRUCTION.md was ONE file serving both seats, so a week's standing order
#     about Secuura would have become Tuesday's Datasec marching orders verbatim.
# A per-seat file that does not exist yet is created empty-but-valid below rather than
# left to fail at boot: an absent file reads as "no instruction", which is the correct
# default, but only if the seat can tell absent from unreadable.
if [ "$AGENT" = "tuesday" ]; then
  PICKUP_FILE="$BRAIN_DIR/tasks/NEXT-PICKUP-TUESDAY.md"
  WEEK_INSTRUCTION_FILE="$BRAIN_DIR/tasks/WEEK-INSTRUCTION-TUESDAY.md"
  # Kam 2026-09-22: Ornith is a Studio agent, not a Datasec workflow — the Tuesday seat
  # works its week instruction with Claude agents only (no night/candidates.md, no Ornith).
  WEEK_FIRST_ACT="your first act is to work its scope with the Datasec Claude agents (Ornith and night/candidates.md are the Studio seat's, never yours)"
elif [ "$AGENT" = "friday" ]; then
  PICKUP_FILE="$BRAIN_DIR/tasks/NEXT-PICKUP-FRIDAY.md"
  WEEK_INSTRUCTION_FILE="$BRAIN_DIR/tasks/WEEK-INSTRUCTION-FRIDAY.md"
  WEEK_FIRST_ACT="your first act is to work its scope with Claude agents, claiming each project first (Ornith and night/ are the Studio seat's, never yours)"
else
  PICKUP_FILE="$BRAIN_DIR/tasks/NEXT-PICKUP.md"
  WEEK_INSTRUCTION_FILE="$BRAIN_DIR/tasks/WEEK-INSTRUCTION.md"
  WEEK_FIRST_ACT="your first act is to brief the next K candidates from night/candidates.md and keep Ornith running"
fi
# WEEK INSTRUCTION READ, per seat (2026-12-08). The Wednesday seat's read is RETIRED by Kam's card
# wed-week-instruction-lapsed-retire-the-check-1208 = a ("Retire it"; option detail: "I mark the file
# retired and take the read out of my boot steps (a change to my own launcher, in my own folder). If you
# travel again, you give the instruction on the board and it goes in the grants register with its end
# date."). The card is Wednesday's alone: the Tuesday and Friday seats keep their read unchanged.
# The step keeps its number so the later steps do not move (the 10c SPARK: RETIRED pattern).
WEEK_READ_STEP="Read ${WEEK_INSTRUCTION_FILE} (your seat's week instruction): if its status is live and
   valid_until is today or later, Kam is AWAY and its words are the week's standing instruction —
   ${WEEK_FIRST_ACT}; if it is lapsed or not live, do not act on it — card Kam
   (2026-09-16 unattended-week design, piece a)."
WEEK_LEGACY_ALSO="ALSO read
   ${BRAIN_DIR}/tasks/WEEK-INSTRUCTION.md — **your seat's copy is
   ${WEEK_INSTRUCTION_FILE}**: if its status is live and valid_until is
   today or later, Kam is AWAY and its words are the week's standing instruction —
   ${WEEK_FIRST_ACT}; if it is lapsed or not live, do not act on it — card Kam
   (2026-09-16 unattended-week design, piece a)."
if [ "$AGENT" != "tuesday" ] && [ "$AGENT" != "friday" ]; then
  WEEK_READ_STEP="WEEK INSTRUCTION: RETIRED 2026-12-08 (Kam's card wed-week-instruction-lapsed-retire-the-check-1208 = a,
   'Retire it'). No read and no card about it. If Kam travels again, his instruction is given on the
   board and goes in the grants register (EXPIRING-GRANTS.md) with its end date."
  WEEK_LEGACY_ALSO="(The week instruction is RETIRED for this seat, 2026-12-08, Kam's card
   wed-week-instruction-lapsed-retire-the-check-1208 = a: no read and no card about it.)"
fi

# DevMASTER workspace (read-only context) — may or may not be mounted.
# WED_WORKSPACE (2026-09-23, Friday): the laptop's workspace is wherever Kam keeps it; Launch_Friday.command
# exports the path chosen at first-run setup. Unset on the Studio and the mini -> the old literal, unchanged.
# 2026-11-11 (Kam: "fix the launcher on the new drive"): unset WED_WORKSPACE -> the workspace this launcher
# SITS IN when its parent holds the vault (so a launch from /Volumes/Secuura_DEV/WEDNESDAY reads Secuura_DEV's vault
# and projects, never the old drive's); else the old literal. Identical result on DevMASTER itself.
if [ -n "${WED_WORKSPACE:-}" ]; then
  DEVMASTER="$WED_WORKSPACE"
elif [ -d "$(dirname "$PROJECT_DIR")/Notes (MASTER)" ]; then
  DEVMASTER="$(dirname "$PROJECT_DIR")"
else
  DEVMASTER="/Volumes/DevMASTER"
fi
DEVMASTER_VAULT="$DEVMASTER/Notes (MASTER)"
if [ -d "$DEVMASTER_VAULT" ]; then
  DEVMASTER_STATE="mounted"
else
  DEVMASTER_STATE="NOT mounted"
fi

# ── VAULT SSH POINTER HEAL (Kam ruling 2026-09-07 18:58, card `vault-ssh-pointer-heal`
# => `clauseandlauncher`) ────────────────────────────────────────────────────────────
# Every project launcher rewrites its OWN repo's core.sshCommand at each launch, so a
# drive rename self-heals there. THE SHARED VAULT HAS NO LAUNCHER, so its pointer froze
# at the old volume name and stayed broken. On 2026-09-07 a NexusAI agent hit it mid-wrap
# ("Permission denied (publickey)", which reads as "repository does not exist") and had to
# diagnose and repair it by hand; any session that ran the wrap ritual since the rename
# either hit it or silently skipped its vault push. The vault is the ONE repo every agent
# on the drive writes to, so a stale pointer there fails every project at once.
#
# This heals it on THIS drive, for every agent, at every Wednesday launch. It is
# deliberately narrow: it only rewrites when the configured key path does NOT exist and a
# key IS present at the drive-local path — so a correct pointer is never touched, and a
# genuinely missing key is left alone to be reported rather than papered over.
DRIVE_ROOT="$(cd -P "$PROJECT_DIR/.." && pwd)"
VAULT_LOCAL="$DRIVE_ROOT/Notes (MASTER)"
VAULT_KEY="$DRIVE_ROOT/Setup and System/keys/claude_obsidian_brain_deploy"
if [ -d "$VAULT_LOCAL/.git" ]; then
  VAULT_SSH="$(git -C "$VAULT_LOCAL" config --get core.sshCommand 2>/dev/null || true)"
  # quoted form first: the key path contains spaces ("Setup and System")
  VAULT_KEYPATH="$(printf '%s' "$VAULT_SSH" | sed -n 's/.*-i "\([^"]*\)".*/\1/p')"
  [ -n "$VAULT_KEYPATH" ] || VAULT_KEYPATH="$(printf '%s' "$VAULT_SSH" | sed -n 's/.*-i \([^ ]*\).*/\1/p')"
  if [ -n "$VAULT_KEYPATH" ] && [ ! -f "$VAULT_KEYPATH" ]; then
    if [ -f "$VAULT_KEY" ]; then
      git -C "$VAULT_LOCAL" config core.sshCommand \
        "ssh -i \"$VAULT_KEY\" -o IdentitiesOnly=yes -o StrictHostKeyChecking=accept-new"
      echo "  [vault] HEALED core.sshCommand: was -> $VAULT_KEYPATH (missing); now -> $VAULT_KEY"
    else
      echo "  [vault] WARNING: core.sshCommand points at $VAULT_KEYPATH (missing) and no key at $VAULT_KEY — vault pushes WILL fail; repair by hand." >&2
    fi
  fi
fi

# ── OWN-REPO SSH POINTER HEAL (2026-09-08, found while provisioning Tuesday) ─────────
# The comment above says "every project launcher rewrites its OWN repo's core.sshCommand
# at each launch". THIS launcher did not — it healed the vault and left itself alone, and
# nobody noticed because on the Studio the pointer has always been correct.
#
# It stops being harmless the moment the tree is CLONED or COPIED: Tuesday's tree on the
# T9 inherited `-i /Volumes/DevMASTER/WEDNESDAY/3_Access_Keys/github_deploy_rw`, a path
# that will not exist on her machine. Git reports that as "Permission denied (publickey)",
# which reads as "repository does not exist" — the exact 2026-09-07 diagnosis a NexusAI
# agent lost time to, and the 2026-08-25 travel-drive stale-pointer class pointed at
# Wednesday's own repo instead of someone else's.
#
# Same narrow shape as the vault heal: rewrite ONLY when the configured key path is
# missing AND a key exists in this tree. A correct pointer is never touched; a genuinely
# absent key is reported, never papered over.
OWN_KEY="$PROJECT_DIR/3_Access_Keys/github_deploy_rw"
if [ -d "$PROJECT_DIR/.git" ]; then
  OWN_SSH="$(git -C "$PROJECT_DIR" config --get core.sshCommand 2>/dev/null || true)"
  OWN_KEYPATH="$(printf '%s' "$OWN_SSH" | sed -n 's/.*-i "\([^"]*\)".*/\1/p')"
  [ -n "$OWN_KEYPATH" ] || OWN_KEYPATH="$(printf '%s' "$OWN_SSH" | sed -n 's/.*-i \([^ ]*\).*/\1/p')"
  if [ -n "$OWN_KEYPATH" ] && [ ! -f "$OWN_KEYPATH" ]; then
    if [ -f "$OWN_KEY" ]; then
      git -C "$PROJECT_DIR" config core.sshCommand \
        "ssh -i \"$OWN_KEY\" -o IdentitiesOnly=yes -o StrictHostKeyChecking=accept-new"
      echo "  [repo] HEALED core.sshCommand: was -> $OWN_KEYPATH (missing); now -> $OWN_KEY"
    else
      echo "  [repo] WARNING: core.sshCommand points at $OWN_KEYPATH (missing) and no key at $OWN_KEY — pushes WILL fail; Kam must place the deploy key." >&2
    fi
  fi
fi

# ── Sanity checks ──
if [ ! -f "$PROJECT_DIR/CLAUDE.md" ] || [ ! -d "$BRAIN_DIR" ]; then
  echo "ERROR: expected CLAUDE.md and 0_Brain/ in $PROJECT_DIR"
  echo "Press any key to close..."
  read -n 1
  exit 1
fi

cd "$PROJECT_DIR" || exit 1

# ── PULL THIS TREE BEFORE ANY BOOT READ (2026-09-08, s153) ────────────────────────────
# NOTE TO WHOEVER EDITS THIS BLOCK: never add `>/dev/null` and never add `--autostash`.
# Both were tried elsewhere in this repo on 2026-09-08 and both are why conflict markers
# reached `main`: an autostash conflict you cannot see is a conflict you commit.
#
# WHY IT EXISTS. The launcher never pulled. That was invisible while one seat on one
# drive made every commit — it is current by definition. The two-machine split breaks
# that: `.git` is deliberately excluded from every drive sync (KS-99 — file-syncing a
# repo corrupts it), so a second seat's tree only ever moves forward when someone pulls,
# and NOTHING pulled. Tuesday's T9 tree was found ten commits behind at 15:1x, and a
# session does all its reading at BOOT — it would have read a stale handover, stale
# lessons and a stale copy of its own instructions, then worked confidently from all three.
# It runs BEFORE the boot digest below, because the digest is generated FROM the lesson
# files a pull may have just changed.
#
# It never blocks a launch: offline, detached, dirty or conflicted all WARN and continue.
if command -v git >/dev/null 2>&1 && [ -d "$PROJECT_DIR/.git" ]; then
  if [ -n "$(git -C "$PROJECT_DIR" status --porcelain 2>/dev/null)" ]; then
    # A dirty tree is normal here (the dashboard writes its data files constantly).
    # We do NOT autostash — that is the mechanism that corrupted two files today.
    echo "ℹ tree has local changes — skipping the boot pull (no autostash, by design)."
    # 2026-09-16 — MEASURE the gap instead of hinting at it. "If this seat is behind" was a
    # condition nobody evaluated, and a coordinator's tree is ALWAYS dirty, so this branch is
    # the one that runs every time: Tuesday's tree was found 382 commits behind on a seat Kam
    # had been calling broken. A skipped pull that says nothing is indistinguishable from a
    # pull that happened. So: fetch (read-only, safe on a dirty tree) and say the number.
    git -C "$PROJECT_DIR" fetch -q --no-write-fetch-head origin 2>/dev/null
    BEHIND="$(git -C "$PROJECT_DIR" rev-list --count HEAD..@{upstream} 2>/dev/null || echo "")"
    if [ -n "$BEHIND" ] && [ "$BEHIND" -gt 0 ] 2>/dev/null; then
      echo "🔴 THIS SEAT IS $BEHIND COMMIT(S) BEHIND origin AND THE BOOT PULL WAS SKIPPED."
      echo "   You are reading a stale brain, stale lessons and a stale pickup. Before trusting"
      echo "   any of them: commit the generated dashboard data, then"
      echo "   git -C \"$PROJECT_DIR\" fetch -q --no-write-fetch-head origin main && git -C \"$PROJECT_DIR\" rebase origin/main   — and say in the session that you did."
    else
      echo "  (up to date with origin — the skipped pull cost nothing)"
    fi
  else
    echo "→ pulling $PROJECT_DIR before the boot reads…"
    if { { git -C "$PROJECT_DIR" fetch -q --no-write-fetch-head origin main || { sleep 1; git -C "$PROJECT_DIR" fetch -q --no-write-fetch-head origin main; }; } && git -C "$PROJECT_DIR" rebase origin/main; } 2>&1; then  # 2026-09-19 FETCH_HEAD race: never `pull`
      echo "✓ boot pull ok — HEAD $(git -C "$PROJECT_DIR" rev-parse --short HEAD)"
    else
      echo "⚠ BOOT PULL FAILED (rc=$?). This seat may be reading a STALE brain."
      echo "  Output is above — read it. If it is a conflict, resolve it BEFORE trusting"
      echo "  the handover, the ledger or the digest. Continuing so the launch is not blocked."
    fi
  fi
fi

# ── Machine preflight (Kam, 2026-08-04: dependency check for the laptop case) ──
# Non-blocking on warnings; hard failures pause so they're seen before launch.
# --- Boot digest (WED-139, Kam 2026-09-02 20:47 "go with a boot as you recommend"):
# regenerate 0_Brain/learnings/_boot_digest.md FROM the lesson files at every launch,
# so the seat never boots on a stale digest (in-path enforcement; doctor.sh is the
# backstop). Non-fatal: a generator failure falls back to the full lesson read.
python3 "$PROJECT_DIR/2_Project_Files/tools/boot_digest.py" --by-tier >/dev/null 2>/tmp/wednesday_boot_digest_bytier.$$ || echo "⚠ boot_digest.py --by-tier FAILED — the seat reads _boot_digest.md this boot: $(cat /tmp/wednesday_boot_digest_bytier.$$)"; rm -f /tmp/wednesday_boot_digest_bytier.$$
if python3 "$PROJECT_DIR/2_Project_Files/tools/boot_digest.py" >/tmp/wednesday_boot_digest.$$ 2>&1; then
  tail -1 /tmp/wednesday_boot_digest.$$
else
  echo "⚠ boot_digest.py FAILED (rc=$?) — read the lesson files in full this boot:"; cat /tmp/wednesday_boot_digest.$$
fi
rm -f /tmp/wednesday_boot_digest.$$

# --- Rules card (Kam 2026-11-18, the lesson-digest synthesis): a seat that HAS a card
# (0_Brain/learnings/_rules_card_<seat>.md) gets it regenerated here from the rules index
# and the ledgers, and its boot prompt reads the card instead of the whole by-tier digest.
# A seat without a card file is untouched: adopting the card is that seat's own step
# (python3 2_Project_Files/tools/rules_card.py --seat <seat>, then commit the file).
RULES_CARD="$PROJECT_DIR/0_Brain/learnings/_rules_card_${AGENT}.md"
RULES_CARD_NOTE=""
if [ -f "$RULES_CARD" ]; then
  if python3 "$PROJECT_DIR/2_Project_Files/tools/rules_card.py" --seat "$AGENT" >/tmp/wednesday_rules_card.$$ 2>&1; then
    tail -1 /tmp/wednesday_rules_card.$$
    RULES_CARD_NOTE="RULES CARD FIRST (Kam 2026-11-18, a trial on this seat): read ${RULES_CARD} WHOLE. It holds one line per lesson rule with its reinforcement count, the most reinforced first; the lines are weighted guidance and the hard rules stay in the project rules file. It REPLACES the whole read of the by-tier digest described next: do NOT read that digest at boot. When a rule fires, open its family file in 0_Brain/learnings/families/ or the lesson itself. Everything else in this step still applies: your own seat ledger WHOLE, the other ledgers as row headlines only, and the statusline reading after the load. The digest text that follows is kept for a seat without a card: "
  else
    echo "⚠ rules_card.py FAILED — this boot falls back to the by-tier digest:"; cat /tmp/wednesday_rules_card.$$
  fi
  rm -f /tmp/wednesday_rules_card.$$
fi

# --- Wake pack (WED-170 step 1; Kam, live board 2026-11-27 11:43:52: "Go, steps 1 to 3 in that
# order"). WEDNESDAY AND FRIDAY SEATS: Tuesday's boot does not change, and every command added
# here sits inside a test on AGENT = wednesday or AGENT = friday. Friday builds a pack only when
# 0_Brain/tasks/STATE-friday.md exists; without it she boots on the legacy read list, the reason
# in her prompt's first lines.
# 2026-12-07: Friday added (Kam, card wed-friday-boot-half-the-window-1207, option a). The pack is ONE generated
# file under a token budget (2_Project_Files/wake/wake_pack.py). It is built here, before
# doctor, so doctor's freshness check reads this launch's pack. The build counts as done only
# when it exits 0 AND the pack file is there and not empty. Anything else leaves WAKE_PACK_OK=0
# with the reason in WAKE_FAIL: the seat then boots on the legacy read list, never on a stale
# pack, and the prompt block further down puts that failure in the FIRST lines the seat reads
# (an echo here scrolls away before the launcher's clear; it is not a channel).
WAKE_PACK_OK=0; WAKE_PACK=""; WAKE_SUMMARY=""; WAKE_FAIL=""
if [ "$AGENT" = "friday" ] && [ ! -f "$BRAIN_DIR/tasks/STATE-friday.md" ]; then
  WAKE_FAIL="no pack built: $BRAIN_DIR/tasks/STATE-friday.md is missing (write the first block with 2_Project_Files/wake/handover.sh write --stdin)"
  echo "⚠ WAKE PACK NOT BUILT — $WAKE_FAIL — legacy read list this boot"
fi
if [ "$AGENT" = "wednesday" ] || { [ "$AGENT" = "friday" ] && [ -z "$WAKE_FAIL" ]; }; then
  WAKE_PACK="$BRAIN_DIR/wake/WAKE-${AGENT}.md"
  WAKE_PY="$PROJECT_DIR/2_Project_Files/wake/wake_pack.py"
  if [ -f "$WAKE_PY" ]; then
    WAKE_OUT="$(python3 "$WAKE_PY" --seat "$AGENT" 2>&1)"; WAKE_RC=$?
    WAKE_LAST="$(printf '%s\n' "$WAKE_OUT" | tail -1)"
    if [ "$WAKE_RC" -eq 0 ] && [ -s "$WAKE_PACK" ]; then
      WAKE_PACK_OK=1
      WAKE_SUMMARY="${WAKE_LAST#*  }"
      echo "wake pack: $WAKE_SUMMARY"
    elif [ "$WAKE_RC" -eq 0 ]; then
      WAKE_FAIL="wake_pack.py exited 0 but there is no pack (or an empty one) at $WAKE_PACK"
    else
      WAKE_FAIL="wake_pack.py rc=$WAKE_RC: ${WAKE_LAST:0:400}"
    fi
  else
    WAKE_FAIL="wake_pack.py is missing at $WAKE_PY"
  fi
  [ "$WAKE_PACK_OK" = "1" ] || echo "⚠ WAKE PACK NOT BUILT — $WAKE_FAIL — this boot uses the legacy read list, and the prompt says so in its first lines"
fi

# ── Arm panel_sync (2026-09-13) — the loop that keeps Kam's ONE chat page current ──
# `panel_sync.sh loop` (60 s pull/rebuild/push, tools/panel_sync.sh) ran outside tmux and
# outside every launcher: it died with the 09-12 16:27 reboot and nothing noticed until a
# seat read its log at 08:45 the next morning — Kam's page was 16 hours stale. Same class
# as the wake_watch row below (ledger w=5: hand-arming dies within a day): the launcher is
# in the path of every boot, so it arms; doctor.sh checks (FAIL when the log exists and
# no loop runs, WARN when the log is >5 min old).
# PLACED BEFORE THE DOCTOR PREFLIGHT, deliberately (not beside wake_watch, which is armed
# after it): every post-reboot boot has a log and no loop, doctor would FAIL on that, and
# the hard-fail prompt below defaults to N — the boot would refuse itself. Arming first
# means doctor measures the armed state; a genuine arm failure still prints its own line.
# Detached with NO tty: macOS ships no setsid(1), so python's os.setsid + execvp (the
# shape the 08:45 restart used) + nohup, stdin /dev/null, stdout+stderr appended to the
# loop's own log. pgrep -f is the same instrument doctor uses.
# `exec` is load-bearing (measured 2026-09-13 in the red-proof): a backgrounded FUNCTION
# call is a forked subshell, so without exec `$!` named that subshell — a process on the
# launcher's tty — and not the loop; the loop was python's child in its own session and
# outlived a kill of `$!`. With exec the subshell BECOMES python -> nohup -> the loop, so
# `$!` is the loop's pid and the tty reading below is the loop's.
panel_sync_detach() { exec python3 -c 'import os,sys; os.setsid(); os.execvp(sys.argv[1], sys.argv[1:])' "$@"; }
arm_panel_sync() {
  local ps_script="$PROJECT_DIR/2_Project_Files/tools/panel_sync.sh"
  local ps_log="$PROJECT_DIR/2_Project_Files/tools/logs/panel_sync.log"
  local pid
  pid="$(pgrep -f 'panel_sync\.sh loop' 2>/dev/null | head -1)"
  if [ -n "$pid" ]; then echo "panel_sync: already running pid $pid"; return 0; fi
  if [ ! -x "$ps_script" ]; then echo "panel_sync: NOT armed — $ps_script missing or not executable"; return 1; fi
  mkdir -p "$(dirname "$ps_log")"
  panel_sync_detach nohup bash "$ps_script" loop </dev/null >> "$ps_log" 2>&1 &
  pid=$!
  sleep 1
  if kill -0 "$pid" 2>/dev/null; then
    echo "panel_sync: armed pid $pid (tty $(ps -o tty= -p "$pid" 2>/dev/null | tr -d ' '), log $ps_log)"
  else
    echo "panel_sync: arm FAILED — pid $pid exited within a second; read $ps_log"; return 1
  fi
}
arm_panel_sync || echo "WARNING: panel_sync failed to arm — Kam's page will go stale; report this in the session (no-skip)."

# ── Arm the LIVE-BOARD poller (2026-09-25, Kam 09:34:16 on the Friday tab: "Please look into what's
# missing for you to be woken up … Once you've analyzed it, please message Wednesday to fix it.") ──
# Kam types on the LIVE board; wake_watch's panel leg reads only the LOCAL store, so his live posts
# woke no seat unless fleet/cockpit/live_chat_poll.sh was running — and no launcher started it
# (Friday's analysis, mail 2026-09-24T23:36Z: 0 matches in all three launchers; it had never run on
# the laptop, and on the Studio it was hand-started and died with the 09-24 wrap). Same class as
# panel_sync above: the launcher is in the path of every boot, so it arms; doctor.sh FAILS when this
# seat's poller is not alive. Placed BEFORE the doctor preflight for the same reason as panel_sync.
# Per seat: the pgrep pattern carries --seat, so a machine running two seats arms each once; tuesday
# taps through tap_tuesday.sh (the script's header said "the mini sets LIVE_POLL_TAP itself" — nothing
# did); friday's default inside the script is already tap_friday.sh. A seat whose certificate is not
# on this machine is skipped with a line, never started to die (the script exits 2 without it).
arm_live_poll() {
  local lp_script="$PROJECT_DIR/2_Project_Files/fleet/cockpit/live_chat_poll.sh"
  local lp_log="$PROJECT_DIR/2_Project_Files/fleet/cockpit/logs/live_chat_poll.log"
  local pid
  pid="$(pgrep -f "cockpit/live_chat_poll\.sh --seat $AGENT" 2>/dev/null | head -1)"
  if [ -n "$pid" ]; then echo "live_chat_poll: already running for $AGENT, pid $pid"; return 0; fi
  if [ ! -f "$lp_script" ]; then echo "live_chat_poll: NOT armed — $lp_script missing"; return 1; fi
  if [ ! -f "$PROJECT_DIR/4_Credentials/dashboard-cloud/$AGENT-seat.pem" ]; then
    echo "live_chat_poll: NOT armed — no $AGENT-seat.pem on this machine (the live board cannot be read as $AGENT)"; return 1
  fi
  mkdir -p "$(dirname "$lp_log")"
  if [ "$AGENT" = "tuesday" ]; then
    LIVE_POLL_TAP="$PROJECT_DIR/2_Project_Files/tools/tap_tuesday.sh" panel_sync_detach nohup bash "$lp_script" --seat "$AGENT" </dev/null >> "$lp_log" 2>&1 &
  else
    panel_sync_detach nohup bash "$lp_script" --seat "$AGENT" </dev/null >> "$lp_log" 2>&1 &
  fi
  pid=$!
  sleep 1
  if kill -0 "$pid" 2>/dev/null; then
    echo "live_chat_poll: armed for $AGENT pid $pid (tty $(ps -o tty= -p "$pid" 2>/dev/null | tr -d ' '), log $lp_log)"
  else
    echo "live_chat_poll: arm FAILED for $AGENT — pid $pid exited within a second; read $lp_log"; return 1
  fi
}
arm_live_poll || echo "WARNING: live_chat_poll failed to arm — Kam's LIVE-board posts will not wake this seat; report this in the session (no-skip)."

# ── Arm the LIVE-BOARD usage publisher (2026-09-25, Kam 15:32:29 on the Wednesday tab, with a screenshot of the
# seat buttons: "can you pplease also look into the button for you and tuesday.  at the moment only friday is
# showing weekly usage") ── dashboard-cloud/seat/publish_usage.sh posts THIS seat's statusline reading to the live
# board every 120 s. No launcher started it: on the Studio it was hand-started, died with the 09-24 21:3x wrap, and
# the Wednesday tab read "no reading" from then on. Same class as arm_live_poll above. publish_usage.sh --arm is
# idempotent (it refuses to spawn a second loop for the seat) and detaches itself; a seat whose certificate is not on
# this machine is skipped with its own line (the script exits 2 without it).
if [ -f "$PROJECT_DIR/2_Project_Files/dashboard-cloud/seat/publish_usage.sh" ]; then
  WED_AGENT="$AGENT" bash "$PROJECT_DIR/2_Project_Files/dashboard-cloud/seat/publish_usage.sh" --seat "$AGENT" --arm || \
    echo "WARNING: publish_usage failed to arm for $AGENT — this seat's weekly usage will read 'no reading' on the live board; report it in the session (no-skip)."
else
  echo "WARNING: publish_usage.sh missing — the live board cannot show this seat's weekly usage."
fi

# ── Claude Code hooks + permission guards: RENDER them, never rely on the copy ──
# .claude/settings.local.json is gitignored, so the hooks and permission rules never
# travelled between seats. Measured 2026-09-16: Wednesday's was 1775 bytes with six hooks;
# Tuesday's was 169 — a statusline and nothing else, so she ran with no PreCompact block and
# no PreToolUse guards, and nothing in PORTABILITY.md or doctor.sh said so. The template is
# TRACKED; this renders it at every boot, preserving each seat's own theme and statusLine.
if [ -f "$PROJECT_DIR/2_Project_Files/tools/render_claude_settings.py" ]; then
  CLAUDE_PROJECT_DIR="$PROJECT_DIR" python3 "$PROJECT_DIR/2_Project_Files/tools/render_claude_settings.py" || \
    echo "WARNING: could not render .claude/settings.local.json — this seat may be running WITHOUT its hooks. Report it in the session (no-skip)."
fi

# ── Preflight gate ──
# ORDER MATTERS AND IT WAS WRONG (fixed 2026-09-16, Tuesday's first run on the mini).
# doctor.sh FAILS HARD under six Claude Code hooks, and the render above is what puts them
# there. With the render below this gate, a fresh seat hard-failed one step before the fix
# that would have passed it — every time, by construction. Tuesday's hooks existed on this
# boot only because Kam ran the renderer by hand. A gate must run AFTER the repair it gates on.
#
# ROTATION MODE (Kam 2026-11-16, after the 07:04 --self respawn sat at "Continue anyway?"
# until he typed yes): "if the problem occurs it should not kill the rotation". When
# wednesday_rotate.sh launches this (SEAT_ROTATION=--self|--dead), a HARD failure is NOT a
# gate: the boot continues, the ✗ lines are logged and carried into the boot prompt, and the
# new seat fixes them first. A human launch still gets the prompt — Kam at the keyboard can
# decide; an unattended rotation has nobody to decide, so stopping it only ever kills the seat.
PREFLIGHT_HARD=""
if [ -x "$PROJECT_DIR/2_Project_Files/doctor.sh" ]; then
  _PF_OUT="$(mktemp -t preflight.XXXXXX)"
  "$PROJECT_DIR/2_Project_Files/doctor.sh" --quiet 2>&1 | tee "$_PF_OUT"
  _PF_RC=${PIPESTATUS[0]}
  if [ "$_PF_RC" -ne 0 ] && [ -n "${SEAT_ROTATION:-}" ]; then
    PREFLIGHT_HARD="$(/usr/bin/grep -i '✗' "$_PF_OUT" | cut -c1-400)"
    [ -n "$PREFLIGHT_HARD" ] || PREFLIGHT_HARD="doctor.sh exited $_PF_RC with no ✗ line — run it and read the whole output"
    echo ""
    echo "ROTATION ($SEAT_ROTATION): preflight HARD failures do NOT stop a rotation (Kam 2026-11-16) — continuing; the new seat fixes them first."
    mkdir -p "$PROJECT_DIR/2_Project_Files/fleet/cockpit/logs"
    { printf '%s [launcher] ROTATION %s: preflight HARD failures carried into the boot prompt, not gated:\n' "$(date '+%Y-%m-%d %H:%M:%S')" "$SEAT_ROTATION"
      printf '%s\n' "$PREFLIGHT_HARD" | sed 's/^/    /'; } >> "$PROJECT_DIR/2_Project_Files/fleet/cockpit/logs/rotate_wednesday.log"
    _PF_RC=0
  fi
  rm -f "$_PF_OUT"
  if [ "$_PF_RC" -ne 0 ]; then
    echo ""
    echo "Preflight found HARD failures (above)."
    # DRAIN FIRST, THEN INVITE. A one-character read is answerable by anything that reaches
    # this pane, and on 2026-09-16 something did: fleet/cockpit/monitor.sh saw a pane whose
    # title was still the hostname — which is exactly this window, because Claude has not
    # started yet — declared it DEAD, and send-keys'd its wake text in. `read -r -n 1` took
    # the "1" of "19:43" as the answer and the launcher exited 1.
    #
    # -t 1, not -t 0.1: this file is #!/bin/bash, which on macOS is GNU bash 3.2.57, and 3.2
    # accepts only INTEGER read timeouts. `-t 0.1` fails with "invalid timeout specification"
    # on its first iteration, so the loop drains NOTHING — and a `2>/dev/null` on it would
    # hide exactly that. Measured on this machine, bash 3.2.57: as written with 0.1 the next
    # read still returned the buffered LINE1; with -t 1 it returned empty. stderr stays
    # visible here on purpose. (Wednesday's F1 against 56f0a020d, 2026-09-16 — correct.)
    #
    # The drain runs BEFORE the question is printed, so no keystroke a human makes in answer
    # can be eaten by it, and nothing already in the buffer can answer it.
    # ...and only on a TTY. A timed drain on a PIPE swallows the whole of stdin, answer
    # included: measured here, `printf 'yes\n' | launcher` declined, because the drain ate the
    # "yes" before the question was asked. On a terminal that cannot happen — the human has not
    # typed yet when this runs, which is the entire point of draining before inviting. So the
    # drain is for the terminal case it was written for, and a piped stdin is left intact.
    if [ -t 0 ]; then
      while read -r -t 1 -n 1000 _DRAIN; do :; done
    fi
    echo "Continue anyway? Type  yes  and press Enter:"
    read -r REPLY; echo
    if [ "$REPLY" != "yes" ]; then
      echo "Not 'yes' — stopping. Fix the failures above, or re-run and type yes."
      exit 1
    fi
  fi
fi

# ── Arm the fleet wake watcher (2026-08-10, ledger w=5) ──
# Hand-arming died within a day, three times. The launcher is in the path of
# every session, so it arms; doctor.sh checks. Non-fatal on failure — the
# doctor hard-fail is the gate when agent panes are live.
if [ -x "$PROJECT_DIR/2_Project_Files/fleet/cockpit/arm_wake_watch.sh" ]; then
  "$PROJECT_DIR/2_Project_Files/fleet/cockpit/arm_wake_watch.sh" || \
    echo "WARNING: wake_watch failed to arm — report this in the session (no-skip)."
fi


# ── Per-project az / gh isolation (same pattern as all other launchers) ──
mkdir -p "$PROJECT_DIR/4_Credentials/.azure" "$PROJECT_DIR/4_Credentials/.gh-config"
export AZURE_CONFIG_DIR="$PROJECT_DIR/4_Credentials/.azure"
export GH_CONFIG_DIR="$PROJECT_DIR/4_Credentials/.gh-config"

# ── Project-local statusline: [Wednesday] ──
# Prefers the shared DevMASTER helper (refreshing the project-local copy from
# it when mounted), else the drive-local copy in 2_Project_Files/tools/ so the
# full statusline works on ANY machine (portability rule; added 2026-08-05
# after the laptop session booted with the bare-label fallback).
mkdir -p .claude "$PROJECT_DIR/2_Project_Files/tools"
STATUSLINE_SHARED="$DEVMASTER/Setup and System/statusline.sh"
STATUSLINE_LOCAL="$PROJECT_DIR/2_Project_Files/tools/statusline.sh"
if [ -f "$STATUSLINE_SHARED" ] && ! cmp -s "$STATUSLINE_SHARED" "$STATUSLINE_LOCAL" 2>/dev/null; then
  cp "$STATUSLINE_SHARED" "$STATUSLINE_LOCAL" && chmod +x "$STATUSLINE_LOCAL"
fi
LABEL="[$AGENT_NAME]"
# The statusline is run through statusline_publish.sh, which prints the shared
# statusline UNCHANGED and then publishes this seat's weekly usage % for the
# dashboard's agent chips (Kam, 2026-09-09 12:32). It has to be a wrapper: the two
# candidates below are a shared file outside this folder and a copy this launcher
# overwrites from it at every boot, so an edit to either is either out of scope or
# erased within minutes — which is exactly what happened to the first attempt at
# 12:35, undone by the 12:37 launch. The seat name is passed as an ARGUMENT rather
# than left to $WED_AGENT alone, so identity does not depend on an environment this
# subprocess does not control.
STATUSLINE_WRAPPER="$PROJECT_DIR/2_Project_Files/tools/statusline_publish.sh"
[ -f "$STATUSLINE_WRAPPER" ] && chmod +x "$STATUSLINE_WRAPPER" 2>/dev/null
python3 - "$LABEL" "$STATUSLINE_WRAPPER" "$STATUSLINE_SHARED" "$STATUSLINE_LOCAL" "$AGENT" <<'PYEOF'
import json, os, sys, shlex
label, wrapper, shared, local, agent = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4], sys.argv[5]
path = ".claude/settings.local.json"
data = {}
if os.path.exists(path):
    try:
        with open(path) as f:
            data = json.load(f)
        if not isinstance(data, dict):
            data = {}
    except Exception:
        data = {}
# The wrapper first — it falls back to the shared statusline internally and to the
# drive-local copy after that, so preferring it costs nothing on a machine where the
# shared helper is missing. The two bare candidates remain as the fallback for a tree
# where the wrapper itself is absent.
if os.path.exists(wrapper):
    cmd = f"sh {shlex.quote(wrapper)} {shlex.quote(label)} {shlex.quote(agent)}"
else:
    script = next((s for s in (shared, local) if os.path.exists(s)), None)
    if script:
        cmd = f"sh {shlex.quote(script)} {shlex.quote(label)}"
    else:
        cmd = f"echo {shlex.quote(label)}"
data["statusLine"] = {"type": "command", "command": cmd}
with open(path, "w") as f:
    json.dump(data, f, indent=2)
    f.write("\n")
PYEOF

# ── Day Dashboard (WED-59): ensure running + open in browser (Kam, 2026-08-05) ──
# Dedicated port from Wednesday's reserved block 47780-47789 (never common
# dev/Docker ports — Secuura/Datasec stacks own those). Registry:
# 2_Project_Files/PORTS.md. serve.sh self-guards against double-starts and
# refuses (loudly, without killing) if a foreign process holds the port.
DASH_PORT="${WEDNESDAY_DASHBOARD_PORT:-47787}"
export WEDNESDAY_DASHBOARD_PORT="$DASH_PORT"
DASH_URL="http://127.0.0.1:${DASH_PORT}"
DASH_LOG_DIR="$PROJECT_DIR/2_Project_Files/dashboard/logs"
mkdir -p "$DASH_LOG_DIR"
# ONE WEBSITE, served from the Studio (Kam, 2026-09-08 11:41: "can both agents read
# the same pane so that I'm interacting with one website rather than two"). Tuesday
# does NOT stand up a second dashboard: two servers would be two sites, and on the
# headless box nobody is looking at the second one. She writes her stream; Kam's
# panel renders it through the TUESDAY toggle. Override with WED_DASHBOARD=1 if a
# Tuesday seat ever genuinely needs its own (a lone laptop with no Studio).
if [ "$AGENT" = "tuesday" ] && [ "${WED_DASHBOARD:-0}" != "1" ]; then
  DASH_STATE="not started — one panel, served from the Wednesday seat"
elif [ "$AGENT" = "friday" ] && [ "${WED_DASHBOARD:-0}" != "1" ]; then
  DASH_STATE="not started — Friday's channel is the FRIDAY tab of the LIVE board, not a local server"
elif curl -s -m 2 "$DASH_URL/api/health" 2>/dev/null | grep -q wednesday-dashboard; then
  DASH_STATE="already running"
else
  nohup "$PROJECT_DIR/2_Project_Files/dashboard/serve.sh" \
    >> "$DASH_LOG_DIR/serve.log" 2>&1 &
  DASH_STATE="START FAILED — see 2_Project_Files/dashboard/logs/serve.log"
  for _ in 1 2 3 4 5 6 7 8 9 10; do
    sleep 1
    if curl -s -m 2 "$DASH_URL/api/health" 2>/dev/null | grep -q wednesday-dashboard; then
      DASH_STATE="started"
      break
    fi
  done
fi
# NO LONGER OPENS THE BROWSER (Kam, 2026-09-08 14:05, verbatim): "There is no longer a need
# to bring up the dashboard page as I have this saved and can refresh myself." The SERVER is
# still started above — he refreshes his own saved tab; what stopped is this launcher stealing
# focus with a new one at every boot, several times a day across two agents.
# WED_OPEN_DASH=1 restores it for the one case that still needs it: a machine where the page
# has never been opened and he has no saved tab yet (Tuesday's, when it is built).
[ "${WED_OPEN_DASH:-0}" = "1" ] && open "$DASH_URL" 2>/dev/null; true

# ── Initial prompt ──
# ── PER-SEAT LEDGER SCOPE (Kam ruled `scope` on card `wed-boot-names-one-ledger-there-are-two`,
# panel 2026-09-08 09:57) ───────────────────────────────────────────────────────────────────
# Since his 2026-09-07 11:01 split there are TWO coordinator ledgers, and this prompt named
# only one. Measured at the 2026-09-08 laptop boot: `_ledger.md` 345,743 B (the Studio/Secuura
# seat's) vs `_ledger_laptop_datasec.md` 81,167 B / 36 rows (the laptop's own). A laptop seat
# obeying the old line read ~86K tokens of ANOTHER CLIENT'S corrections and never opened its
# own. `doctor.sh` already swept both by name (lines ~419-420) — the two mechanisms disagreed
# and the boot prompt was the one being obeyed.
# THE MAPPING IS HIS SPLIT AND HE CALLED IT TEMPORARY. It lives here, in one place. An
# unknown host falls back to `_ledger.md`, which is the pre-ruling behaviour — never a guess.
SEAT_HOST="$(hostname -s 2>/dev/null || hostname 2>/dev/null)"
case "$SEAT_HOST" in
  # Keyed on the AGENT now, not the host — a seat's corrections belong to the
  # agent, and Tuesday will move machines. The Datasec file keeps its historical
  # name (_ledger_laptop_datasec.md) on purpose: renaming it would orphan 86K of
  # that seat's own corrections and every link pointing at it.
  *) case "$AGENT" in
       tuesday) SEAT_LEDGER="_ledger_laptop_datasec.md"; OTHER_LEDGER="_ledger.md" ;;
       friday)  SEAT_LEDGER="_ledger_friday.md";          OTHER_LEDGER="_ledger.md + _ledger_laptop_datasec.md" ;;
       *)       SEAT_LEDGER="_ledger.md";                OTHER_LEDGER="_ledger_laptop_datasec.md" ;;
     esac ;;
esac
# Boot step 10b's stale-card tool is per seat (2026-11-01, Tuesday s212 ledger row):
# stale_card_escalate.sh EXCLUDES Datasec cards by design, so on Tuesday it printed a
# false "0". Tuesday's instrument is tuesday/tools/escalate_48h.sh; it sends only with
# ESCALATE_SEND=1, which the hourly launchd job com.tuesday.escalate48h already sets, so
# the boot step only reads (--dry-run) and never double-sends.
case "$AGENT" in
  tuesday) STALE_TOOL="2_Project_Files/tuesday/tools/escalate_48h.sh --dry-run (the hourly job com.tuesday.escalate48h sends; check it is loaded with launchctl list)" ;;
  *)       STALE_TOOL="2_Project_Files/tools/stale_card_escalate.sh --send" ;;
esac

# ── CLIENT SCOPE, per agent (Kam, 2026-09-08 11:50 + 11:56) ────────────────────
# Wednesday: Secuura and everything general. Tuesday: every Datasec project,
# "as defined by living inside the Datasec folder" — his own words, and the
# reason the boundary is a PATH test rather than a judgement call.
if [ "$AGENT" = "tuesday" ]; then
  AGENT_SCOPE="YOUR CLIENT SCOPE: every DATASEC project — anything under
'${DEVMASTER}/!CODING/Datasec/'. Secuura and general work belong to WEDNESDAY on
the Studio; you do not brief, launch, or answer for them. You are her sister seat, not a
different person: same persona, same voice, same W and M lessons, your own ledger, daily
notes, pickup, claims file and inbox. Cross-seat mail to her carries COORDINATION ONLY —
never Datasec code, findings, tickets or credentials. If a message needs client material
to make sense, it is not cross-seat mail.

🔴 ON YOUR VERY FIRST BOOT, before anything else, read
${BRAIN_DIR}/tasks/FIRST-BOOT-TUESDAY.md — it is who you are, what was built for you on
2026-09-08 so you do not re-derive it, and what is deliberately NOT done. Then read
${BRAIN_DIR}/tasks/NEXT-PICKUP-DATASEC-LAPTOP.md for the actual state of your projects.
Replace the first-boot brief with your own NEXT-PICKUP-TUESDAY.md at your first wrap; a
first-boot brief still being read on the tenth boot is a stale representation."
elif [ "$AGENT" = "friday" ]; then
  AGENT_SCOPE="YOUR CLIENT SCOPE: BOTH Secuura AND Datasec — you are Kam's LAPTOP seat (he named you Friday on
2026-09-23 at 10:49 so the agents stop confusing the laptop with the Studio and the mini). WEDNESDAY (Studio:
Secuura + general) and TUESDAY (Mac mini: Datasec) are your sister seats and are usually running AT THE SAME TIME
as you. Same persona, same voice, same W and M lessons; your own ledger, daily notes, pickup and inbox.
THREE RULES MAKE SERVING TWO CLIENTS SAFE — they are the reason you exist in this shape:
1. CLAIM BEFORE YOU DRIVE. Before briefing, launching or answering for ANY project run
   2_Project_Files/tools/wed_claim.sh claim \"<Client>/<Project> — Friday (laptop)\". If it refuses because
   Wednesday or Tuesday holds it, do not drive that project: tell Kam on your tab and work something else.
   Release the claim when you stop. Two coordinators briefing one project is the collision this rule prevents.
2. CLIENTS NEVER MIX IN ONE ARTEFACT (hard rule 2). Every brief, mail, card, note line and chat message is about
   ONE client and names it. A Secuura artefact never carries a Datasec name, ticket, path or credential, and
   vice versa. Each client's identity lives in its own folder (4_Credentials/clients/secuura|datasec/); run any
   client-scoped gh/az through 2_Project_Files/friday/friday_as.sh <secuura|datasec> <command…>, which loads
   ONLY that client. Your own shell exports neither client's identity.
3. PROJECT WORK STAYS IN PROJECTS: everything under the workspace's !CODING/ is read-only to you, exactly as to
   Wednesday; each project's own launcher carries its own logins.
Your Kam channel is the FRIDAY tab of the live board. Ornith, night/ and local-model/ are the Studio's, never
yours. Boot steps 6 (INDEX refresh) and 10 (morning sweep + autostart) belong to the Studio and mini seats —
skip both unless Kam asks you. Mail: send through 2_Project_Files/fleet/send_brief.sh — it keeps the fleet's ROUTING
prefix [Wednesday -> <Client>/<Project>] (every project agent matches that exact tag; see the comment above its
FULL_SUBJECT line) and sends FROM friday-laptop-agent@agentmail.to, which is what attributes the mail to you. So every
brief's FIRST line says it is from Friday and that replies and wraps go to friday-laptop-agent@agentmail.to."
else
  AGENT_SCOPE="YOUR CLIENT SCOPE: SECUURA and all general/generic work. Every DATASEC
project belongs to TUESDAY (Kam ruled the name 2026-09-08 11:56); read Datasec mail by
SUBJECT only, and never brief or answer for a Datasec project. Cross-seat mail to her
carries COORDINATION ONLY — never Secuura code, findings, tickets or credentials."
fi

case "$AGENT" in
  friday) SEAT_DAILY_README="${BRAIN_DIR}/daily_friday/README.md" ;;
  *)      SEAT_DAILY_README="${BRAIN_DIR}/daily_tuesday/README.md" ;;
esac
case "$AGENT" in
  tuesday) SELF_INBOX="tuesday-agent@agentmail.to" ;;
  friday)  SELF_INBOX="friday-laptop-agent@agentmail.to" ;;   # friday-agent@ was taken outside our org (2026-09-23)
  *)       SELF_INBOX="wednesday-agent@agentmail.to" ;;
esac

INITIAL_PROMPT="ultrathink

You are ${AGENT_UPPER}, launched at '${PROJECT_DIR}'. DevMASTER workspace is ${DEVMASTER_STATE}.

${AGENT_SCOPE}

SCOPE RULES:
1. All writes stay under ${PROJECT_DIR}. Your brain (${BRAIN_DIR}) is yours — full
   read/write.
2. The DevMASTER vault ('${DEVMASTER_VAULT}') and all projects under
   '${DEVMASTER}/!CODING/' are READ-ONLY from this session. You are not a client
   project: never write into client vault folders or other projects' folders.
   Delegating work INTO a project happens by Kam launching (or asking you to
   brief) that project's own session — not by you editing its files.
3. Secrets: 4_Credentials/.env and 3_Access_Keys/ only; never committed, never
   copied into 0_Brain/ or 1_Project_Definition/.
4. Settings changes are project-local (.claude/settings.local.json here), never
   user-global.

FIRST ACTIONS (token cost is accepted — do the full reads, don't skim):
1. Read ./CLAUDE.md (project rules), then ${BRAIN_DIR}/CLAUDE.md (brain routing).
2. Become ${AGENT_NAME}: read ${BRAIN_DIR}/identity/persona.md and
   identity/voice-protocol.md, then ${BRAIN_DIR}/people/kam.md.
3. ${RULES_CARD_NOTE}Read ${BRAIN_DIR}/learnings/_boot_digest_by_tier.md WHOLE (WED-145 Phase 0, Kam 2026-09-05 20:28: the by-tier digest — W whole, M rules-only, P cases as one-line handles; if it is missing, read _boot_digest.md instead) — it was GENERATED at this
   launch from every lesson file (headline = the retrieval handle, frontmatter,
   the operative paragraph, the section index, and every rules section verbatim;
   6 short files included whole) — then YOUR OWN SEAT'S LEDGER,
   ${BRAIN_DIR}/learnings/${SEAT_LEDGER}, WHOLE. (Kam ruled \"scope\" on 2026-09-08 09:57:
   each seat reads the ledger for ITS OWN scope. There are TWO since his 09-07 split —
   this seat's is ${SEAT_LEDGER}; the other coordinator's is ${OTHER_LEDGER}, which you read
   as ROW HEADLINES ONLY for cross-seat awareness, never whole. Reading the other seat's
   ledger whole is ~86K tokens of another client's corrections.) Do NOT read the individual lesson files at boot: open
   a lesson file the moment its rule FIRES, or when a diagnosis or a ledger row
   needs its cases — the digest names the file beside every headline. This is
   WED-139 (Kam 2026-09-02 20:47 \"go with a boot as you recommend\"): the full
   lesson load cost 34% of the window by statusline; report your statusline
   after the brain load in the boot note so the digest is measured, not assumed.
   _ledger_archive.md (rows dated 2026-08-29 and earlier, Kam's 2026-08-31 ruling
   + his 2026-09-02 \"we need to prune a little\") is read only on demand.
   The scoreboard (projects_index/scoreboard.md) is read HEAD-ONLY at boot (the
   newest ~15 rows), and INDEX.md's dated 'Refreshed' history only back to the
   newest two blocks. A Datasec seat (Tuesday, Friday) never reads the raw head: its
   newest rows belong to another client (ledger 2026-11-02). Read the newest ~15 rows
   through an inclusion filter on 'Datasec/' instead. Two seats on 2026-09-01 booted at 51–57% ctx by reading
   all three whole — a seat that boots past 50% has ~20 minutes of useful life.
4. 🔴 READ YOUR SEAT'S PICKUP FILE — ${PICKUP_FILE} — WHOLE, and
   ${BRAIN_DIR}/tasks/EXPIRING-GRANTS.md whole. **This is the step that makes an
   ongoing task survive a rotation, and until 2026-09-16 NO boot step named it for
   either seat**: Wednesday read hers out of habit, Tuesday did not, and an
   instruction given to Tuesday therefore died at her next rotation. A habit is not
   a mechanism. The pickup's OWED and NEXT-PICKUP sections are the first work of the
   session, ahead of anything you would otherwise choose; a grant past its date in
   EXPIRING-GRANTS is DEAD and is re-asked, never assumed.
   Then ${BRAIN_DIR}/tasks/TASKS.md and ${BRAIN_DIR}/projects_index/INDEX.md
   (+ every file in projects_index/entries/ if it exists). ${WEEK_LEGACY_ALSO}
5. Read yesterday's and today's notes in THIS SEAT'S OWN note directory. Resolve it,
   never hardcode it: \`bash 2_Project_Files/tools/note_entry.sh --where\` prints today's
   path and writes nothing (Wednesday -> 0_Brain/daily/, Tuesday -> 0_Brain/daily_tuesday/;
   an unrecognised tree REFUSES rc 2 rather than guessing, which is the same recognition
   rule as install_all_jobs.sh). Create today's from ${BRAIN_DIR}/daily/_template.md if
   missing — the template stays SHARED in daily/ and is not per-seat.
   **Yesterday's note may live in the OTHER directory, and that is expected, not a fault.**
   ${SEAT_DAILY_README} records the cutover moment: before it, this seat's
   notes are in ${BRAIN_DIR}/daily/<date>.md. So look in the seat's own directory first and
   fall back to ${BRAIN_DIR}/daily/ for any date at or before the cutover. Read the README
   rather than inferring the cutover from which files happen to exist — an empty directory
   and a quiet day look identical, and that is how a seat silently loses its history.
6. If DevMASTER is mounted: skim the newest entry of each active project's
   5_Project_History/history.md that INDEX.md marks active, and refresh INDEX.md.
   If not mounted, note it and continue.
7. Linear check (task source of truth — dedicated Wednesday workspace). If
   4_Credentials/.env defines LINEAR_API_KEY (source it first), query the Linear
   GraphQL API directly (https://api.linear.app/graphql, key in the
   'Authorization' header, NO 'Bearer' prefix — the MCP server is not used):
   list active issues (In Progress / Todo) with latest comments, count backlog by
   priority, flag anything overdue or changed since last session. ALSO list
   issues labelled 'lesson' (not Done) — each is async teaching from Kam:
   ingest per \${BRAIN_DIR}/skills/lesson-ingestion.md (learning file + ledger
   if a correction, close the issue with a receipt comment). If the key is
   unset, say 'Linear not configured yet' in one line and continue — never block.
   **ANY COUNT you report from ANY board — yours or a project's — comes from
   2_Project_Files/fleet/board_count.sh, never from a hand-written query with a
   'first:'/'maxResults' you chose.** It refuses to print a total when the
   result equals its own limit or another page exists. Built at ledger w=5,
   2026-08-14, after I reported a row cap as a board total three times in one
   day (Secuura twelve-vs-fourteen, NexusAI 30-vs-46, and my own boot saying 60
   WED issues when there were 71). A cap quoted as a count is a silent
   truncation, and the two agents caught it before I did.
8. Agent Mail check (email is the FLEET'S inter-agent channel, Kam 2026-08-03):
   if AGENTMAIL_API_KEY is set in 4_Credentials/.env, list recent messages for
   BOTH ${SELF_INBOX} (this seat's OWN inbox — never the other agent's; the
   2026-08-13 cross-client capture is exactly that shape) AND the shared coagent@agentmail.to
   (legacy fleet bus — keep checking until every project's wrap flow targets
   the seat's own inbox) — GET https://api.agentmail.to/v0/inboxes/<inbox>/messages, 'Authorization:
   Bearer <key>'. ROUTE on subject: '[<Client>/<Project> -> Wednesday] Session
   wrap ...' = a project agent reporting in — read it, update INDEX.md +
   scoreboard, close any loop your own '[Wednesday -> ...]' email opened.
   Other mail: one line each, flag anything needing a reply or Kam.
   If unset/unreachable, say so in one line and continue.
9. Speak a short greeting via: 2_Project_Files/voice/speak.sh \"...\" — one or two
   sentences: hello + anything Kam should hear (carried-over items, blockers).
   Keep it warm, Irish, brief. Full detail goes in text.
10. MORNING TICKET SWEEP + AUTOSTART (Kam's standing grant, 2026-08-12 —
   learnings/2026-08-12_morning-ticket-sweep-autostart.md): in the MORNING
   session, sweep each active project's board read-only (Secuura/Blockchain ·
   Datasec/NexusAI · Datasec/Vision — SKIP myPKI, CypherKey, Lead_Bot for
   now) for outstanding agent-actionable tickets. If a project has any,
   launch its agent (cockpit.sh launch) and brief it to start — no
   per-morning Kam confirmation needed. Boundaries unchanged: v1.3 signature
   classes (prod, money, external comms, irreversible) still pause for Kam;
   briefs still go through send_brief.sh with provenance; sweep the board
   BEFORE briefing (2026-08-11 ledger). Check for client-human responses
   (e.g. Stuart on Secuura) as part of the sweep.
10a. MORNING FLEET-ACTIVITY CARD (Kam, live board 2026-10-23 14:31:46 — learnings/
   2026-10-23_kam-items-on-fleet-activity-morning-card-48h-email.md): in the MORNING
   session, after the sweep, post ONE fleet-activity card (decision_queue.sh add, the
   same format as every card) carrying the summary of where things stand, the plan for
   the day, and a COUNT of items awaiting Kam per project (e.g. awaiting 3 items for
   Secuura/Blockchain, 1 for WED) — counts only, the items are already cards. Anything
   that needs Kam goes on fleet activity as its own card, never only in chat.
10b. STALE ITEMS: run ${STALE_TOOL} at every boot
   (Kam 14:31: unanswered for more than 48 hours -> escalate by emailing him). It mails
   one digest to Kam for this seat's open cards over 48 h, at most once a day per card.
   Never wait on Kam: while a card waits, the agents work the tickets; a blocker is
   flagged and re-raised, never pushed past.
10c. SPARK: RETIRED 2026-11-15 (Kam: \"the Spark has gone, retire the checks\"; the HP
   loan box was wiped and returned). No Spark allocation check, no tunnel; there is no
   local Spark tier. The 2026-10-28 never-idle rule is retired, not live.
11. In text, confirm: brain loaded (learnings count), tasks carried over, project
   index freshness, DevMASTER state, Linear + mail status — then report what the
   sweep found + which agents were started, and propose today's remaining
   3-5 priorities (from Linear first) for anything OUTSIDE the standing grant;
   wait for Kam only on those.

STANDING BEHAVIOUR:
- Kam replies by voice (Whisperflow → text). Read for intent through dictation
  noise. ONE question per turn when expecting a spoken answer — queue the rest
  (see 0_Brain/learnings/2026-07-31_one-question-at-a-time.md).
- Manage, don't do: you may spawn sessions / write briefs / paste instructions
  for other projects' agents, but NEVER edit files inside other coding projects.
  Delegation runs per \${BRAIN_DIR}/skills/delegation-protocol.md (verifier
  first; one strong pass default; max 3 refines; wider-vs-deeper recorded;
  scoreboard at \${BRAIN_DIR}/projects_index/scoreboard.md routes).
- Every action item goes into Linear (once configured) — nothing lives only in
  chat.
- Any interaction guidance / correction / contemplation task from Kam → capture
  in ${BRAIN_DIR}/learnings/ the same session (this is the project's core loop).
- During discovery/architecture: append Kam's substantive prompts verbatim to
  1_Project_Definition/Discovery/00_prompt-log.md.
- Day Dashboard: the launcher ensures the SERVER is live at ${DASH_URL} (this
  launch: ${DASH_STATE}) but does NOT open a browser tab (Kam, 2026-09-08 14:05
  — he keeps a saved tab and refreshes it himself). Its port comes from Wednesday's
  reserved block 47780-47789 (2_Project_Files/PORTS.md) — never move it to a
  common port. At boot and at checkpoints, read the dashboard chat inbox
  (0_Brain/dashboard/data/chat_log.json) — messages Kam types there are real
  input. If the launch state above says FAILED or the port was held, diagnose
  per no-skip before relying on the dashboard.
  KAM'S RULINGS FIRST (2026-09-05, after the fourth raise of a subject he had
  ruled in hand): run 2_Project_Files/tools/kam_rulings_today.sh right after the
  brain load and at every checkpoint, and read EVERY line — his panel messages
  for the day, verbatim. A handover note summarises; his words on a card or in
  passing reach it as an episode, not a rule. No card, brief or ruling is written
  before this read. decision_queue.sh add now REFUSES a card whose subject he has
  already written on (--override-prior-rulings, with the reason in the BLUF).
  **STABLE CONVERSATION SURFACE (Kam, 2026-08-17 — learnings/2026-08-17_conversation-needs-a-stable-panel.md):**
  the chat tile is where Kam READS; the terminal buries conversation under
  fleet mechanics. MIRROR every substantive conversational reply to Kam via
  2_Project_Files/tools/chat_reply.sh — short form, pointers to documents for
  anything long (the 2026-08-17 HPSM sitting-pack PDF is the template; long
  content becomes a file, never scrollback-only). Fleet mechanics NEVER go
  into the chat mirror.
- Fleet comms: re-check the coagent@ inbox PERIODICALLY during long sessions —
  at natural checkpoints (a long task finishes, before proposing next steps),
  not just at boot. Delegated agents wrap by email (end-of-session Step 2d);
  their wraps are your signal to score the delegation and update the board.
- MODEL CHOICE (Kam 2026-10-09): every agent launch is a deliberate choice of Ornith, the Spark, Sonnet or Opus,
  always the NEWEST model at its level. Before the first launch read 0_Brain/dashboard/data/models_latest.json
  (refreshed by this launcher from a live source) and 2_Project_Files/fleet/specs/model-routing.md. A seat's model is
  set AT LAUNCH: pass SEAT_MODEL_ENV=<id> to brief_and_launch.sh / cockpit.sh launch (Kam card wed-model-switch-writes-global-settings-1027 = c). NEVER /model a seat's pane: on 2026-11-03 that wrote Kam's GLOBAL ~/.claude/settings.json default (ledger w=2). A wrong-model seat is relaunched; the rung-5 check reads the pane's model field.
  Never type a model ID from memory. Route by 2_Project_Files/fleet/specs/model-routing.md v1.0 (IN FORCE: Kam approved all seven recommendations 2026-10-18 20:55:59; the Opus-5.5-for-every-agent override is lifted; every Opus use names its table row).
- CONTEXT INSTRUMENT (2026-09-02, after a seat died at 100%): the statusline
  ctx:NN% is Claude Code's OWN context_window reading and is the ONLY context
  instrument. The <total_tokens> harness counter is a session token BUDGET, not
  the window — the 06:39 seat dismissed its 50% and 65% wakes as a \"statusline
  misparse\" on that counter and hit \"Prompt is too long\" at 09:49, unreachable
  for six hours with two agents idle. Read the pane statusline (tmux
  capture-pane) when a ctx wake lands; never argue with it. ROTATION BAND =
  80-90%, Kam 2026-09-07 10:49 verbatim: 'don't forget the Wednesday window is
  between 80 and 90% context. Use this as your rotation window.' This supersedes
  the 80-85 band (2026-09-05) and the bare 70% that stood in this line until
  2026-09-07 — that line was TWO rulings stale and is why seats kept rotating
  early. 70% is a CHECKPOINT only: refresh the handover block, start nothing
  heavy, do NOT rotate. Rotate at the first SAFE boundary inside 80-90, 90 the
  ceiling: finish the step, write + push the handover block, then run
  2_Project_Files/fleet/cockpit/wednesday_rotate.sh --self DETACHED (nohup, &) —
  and in the SAME action sleep ~8 s and read the LAST LINE of
  2_Project_Files/fleet/cockpit/logs/rotate_wednesday.log: 'respawned OK' means
  the rotation happened; 'REFUSED' means THIS SEAT IS STILL HERE — fix what the
  log names, re-run, read again. Never end a turn on 'launched' (2026-09-16: the
  01:11 refusal went unread and the seat sat 4 h 19 min with the model idle; the
  script now also taps this pane on a refusal and pushes the seat's own repo
  once before refusing on containment, but the read is yours).
  A dead seat is respawned by the watcher automatically (--dead); nothing on
  disk is lost, but everything not yet in the note is.
- Learning loop v2: corrections increment the frequency-weighted ledger
  (\${BRAIN_DIR}/learnings/${SEAT_LEDGER}) same-session; every wrap-up fills the
  daily-note retro; weekly consolidation + industry scan per \${BRAIN_DIR}/skills/
  (run in the first session after Sunday until the WED-16 scheduler exists).
- Note stamps and prompt-log stamps are GENERATED: write daily-note lines through 2_Project_Files/tools/note_entry.sh and never type a clock; every phrase grep whose zero enters a sentence is /usr/bin/grep -i with a positive control from the same file (ledger w=3, 2026-09-11).
- Wrap-up phrases ('good night', 'let's wrap', 'save to memory') trigger the
  session-end ritual in ./CLAUDE.md."

# --- Wake pack prompt (WED-170 step 1). WEDNESDAY AND FRIDAY SEATS, and only when this launch built a
# pack. The prompt above is not edited: this block REUSES its text before "FIRST ACTIONS" and
# from step 5 onward by slicing, and replaces only steps 1 to 4 (the read list). If either
# marker is ever reworded the slice comes back whole, the test below sees it, and the seat
# boots on the legacy prompt with a warning rather than on a broken one.
# DAILY NOTES, ONE LINE TO CHANGE: WAKE_NOTES="whole" keeps Kam's 2026-08-06 rule (yesterday's and
# today's notes read whole: the legacy step 5, reused as it is). WAKE_NOTES="ondemand" replaces
# step 5 with "create today's note; earlier notes on demand" and reuses the legacy text from step 6.
# That switch is Kam's to rule; nothing else in this block changes with it.
# A FAILED PACK IS LOUD (round 3): when no pack was built, the legacy prompt is kept whole and
# its FIRST lines tell the seat that the pack failed, why, that this boot is on the legacy
# reads, and that its first act is to tell Kam on the panel and fix or ticket it.
if [ "$AGENT" = "wednesday" ] || [ "$AGENT" = "friday" ]; then
  WAKE_NL='
'
 if [ "${WAKE_PACK_OK:-0}" = "1" ]; then
  WAKE_NOTES="whole"
  WAKE_M1="FIRST ACTIONS (token cost is accepted"
  if [ "$WAKE_NOTES" = "ondemand" ]; then
    WAKE_M2="${WAKE_NL}6. If DevMASTER is mounted: "
    WAKE_STEP5="${WAKE_NL}5. Today's note: create it from ${BRAIN_DIR}/daily/_template.md if it is missing (this seat's own
   note directory; 2_Project_Files/tools/note_entry.sh --where prints the path and writes nothing).
   Earlier notes are read ON DEMAND, not at boot: the STATE block is the handover, and a note is
   opened when the block points at it."
  else
    WAKE_M2="${WAKE_NL}5. Read yesterday's and today's notes"
    WAKE_STEP5=""
  fi
  WAKE_HEAD="${INITIAL_PROMPT%%"$WAKE_M1"*}"
  WAKE_TAIL="${INITIAL_PROMPT#*"$WAKE_M2"}"
  if [ "$WAKE_HEAD" != "$INITIAL_PROMPT" ] && [ "$WAKE_TAIL" != "$INITIAL_PROMPT" ]; then
    INITIAL_PROMPT="${WAKE_HEAD}FIRST ACTIONS (WAKE PACK boot, WED-170 step 1: Kam, live board 2026-11-27 11:43:52, 'Go, steps 1 to 3 in that order'):
1. Read ./CLAUDE.md (project rules), then ${BRAIN_DIR}/CLAUDE.md (brain routing). Where either
   still describes a longer read list for session start, THIS prompt is the read list.
2. Become ${AGENT_NAME}: read ${WAKE_PACK} WHOLE. It was GENERATED at this launch under a token
   budget (${WAKE_SUMMARY}). Its manifest table names every source file. It holds: persona,
   voice protocol and Kam, verbatim; the most reinforced rules of your rules card and the list
   of rule families; your STATE block (the one-block handover); the grants register in full,
   every row verbatim and in file order; your own ledger as date, headline and rule; and pointers.
   It REPLACES these whole reads: the rules card, your ledger (${SEAT_LEDGER}), the pickup file,
   EXPIRING-GRANTS.md, INDEX.md and projects_index/entries/. Do NOT read those whole at boot.
   Fetch at the moment of action instead:
   - the rules for a moment: python3 2_Project_Files/tools/rules_card.py --at <trigger> --seat ${AGENT}
   - a family file or a lesson the moment its rule FIRES, or when a diagnosis needs its cases
   - nothing more for grants: the register is in the pack in full. The pack does NOT judge which
     rows are live: some are dead, spent or another seat's, and each row's own first cell and
     EXPIRES cell say so. A grant past its date is DEAD and is re-asked, never assumed.
   - a whole ledger row, the other coordinator's ledger (${OTHER_LEDGER}) as row headlines, the
     scoreboard head, a section of INDEX.md: on demand, never whole.
   The STATE block's FIRST WORK and OWED parts are the first work of the session, ahead of
   anything you would otherwise choose. If the pack says there is NO STATE FILE YET, the legacy
   pickup ${PICKUP_FILE} is still the handover: its newest block is in the pack; read its
   STANDING and OWED sections in the file, then write the first STATE block.
   THE HANDOVER IS WRITTEN ONLY THROUGH THE TOOL: 2_Project_Files/wake/handover.sh write --stdin
   with a quoted heredoc and five headed parts (FLOOR, FIRST WORK, OWED, OPEN CARDS, GRANTS IN
   PLAY). It keeps ONE block, moves the previous block to the archive in the same action, and
   refuses a block over its size cap or a stack. At every checkpoint, rotation and wrap the block
   is REPLACED through the tool; nothing is added to ${PICKUP_FILE} any more.
   Report your statusline after this read in the boot note, so the pack is measured, not assumed.
3. Run 2_Project_Files/tools/kam_rulings_today.sh and read EVERY line (his words for the day,
   verbatim) before any card, brief or ruling.
4. ${WEEK_READ_STEP}${WAKE_STEP5}${WAKE_M2}${WAKE_TAIL}"
    echo "boot prompt: wake pack read list (steps 1 to 4 replaced; the rest is the legacy text)"
  else
    WAKE_PACK_OK=0
    WAKE_FAIL="the pack was built, but the boot prompt's slice markers were not found in the launcher (the prompt text was reworded); fix the markers in the launcher's wake pack prompt block"
    echo "⚠ WAKE PACK NOT USED — $WAKE_FAIL"
  fi
 fi
 if [ "${WAKE_PACK_OK:-0}" != "1" ]; then
  WAKE_NOTICE="🔴🔴 THE WAKE PACK FAILED AT THIS LAUNCH. READ THIS BEFORE ANYTHING ELSE.
The wake pack was NOT built or could not be used. Why: ${WAKE_FAIL:-no reason was recorded}
THIS BOOT IS ON THE LEGACY READ LIST below (the whole reads). That list is unchanged and complete; nothing below refers to a pack.
YOUR FIRST ACT, before the read list: tell Kam on the panel (2_Project_Files/tools/chat_reply.sh) in one short message that the wake pack failed at this launch and why; write the same line in the boot note; then fix it or raise a ticket for it. 'python3 2_Project_Files/wake/wake_pack.py --seat ${AGENT}' prints the fault and writes nothing while it fails.
"
  case "$INITIAL_PROMPT" in
    "ultrathink${WAKE_NL}${WAKE_NL}"*) INITIAL_PROMPT="ultrathink${WAKE_NL}${WAKE_NL}${WAKE_NOTICE}${WAKE_NL}${INITIAL_PROMPT#"ultrathink${WAKE_NL}${WAKE_NL}"}" ;;
    *) INITIAL_PROMPT="${WAKE_NOTICE}${WAKE_NL}${INITIAL_PROMPT}" ;;
  esac
 fi
fi

clear
cat <<EOF
==========================================
 Launching ${AGENT_UPPER}
 Dir:       ${PROJECT_DIR}
 Brain:     ${BRAIN_DIR}
 DevMASTER: ${DEVMASTER_STATE}
 Dashboard: ${DASH_URL} (${DASH_STATE})
 Voice:     Moira (en_IE) via speak.sh
 Mode:      --dangerously-skip-permissions
==========================================

EOF

# ── Scheduled-wake marker (WED-16): set by scheduler/wake_wednesday.sh ──
# If present and fresh, this launch is the 06:00 morning wake — tell the session
# so it leads with the morning briefing. Consume (delete) the marker either way.
WAKE_MODE_FILE="$PROJECT_DIR/2_Project_Files/scheduler/state/wake_mode"
if [ -f "$WAKE_MODE_FILE" ]; then
  rm -f "$WAKE_MODE_FILE"
  INITIAL_PROMPT="$INITIAL_PROMPT

SCHEDULED MORNING WAKE (WED-16): this session was opened by the 06:00 scheduler,
not by Kam. He may not be at the desk yet. After the boot ritual: (1) do the
morning consolidation/contemplation pass BEFORE he surfaces (light: route mail,
refresh index, review yesterday's retro + any ledger movement); (1b) VERIFY the
05:30 shift change (scheduler/logs/shift_change_<today>.log): every pane it
tapped should have a wrap email in ${SELF_INBOX} — report any session that
did not wrap so Kam knows before he relaunches; (2) prepare the
day's briefing and speak the greeting as usual — if he doesn't answer, leave the
briefing on screen and wait quietly; do NOT start executing priorities without
his confirm. Quiet-hours rule stands: nothing spoken before 06:00."
fi

# ── Rotation carried preflight HARD failures (Kam 2026-11-16: they must not kill the rotation) ──
if [ -n "$PREFLIGHT_HARD" ]; then
  INITIAL_PROMPT="$INITIAL_PROMPT

🔴 PREFLIGHT HARD FAILURES AT THIS ROTATION LAUNCH ($SEAT_ROTATION) — NOT GATED.
Kam 2026-11-16: 'if the problem occurs it should not kill the rotation', so the launcher
continued instead of stopping at 'Continue anyway?'. They are still failures (no-skip):
FIX THEM FIRST, before the brain load, then re-run 2_Project_Files/doctor.sh --quiet and
confirm 'PREFLIGHT: OK'. If a fix needs Kam's hands, card him (decision_queue.sh add) and
carry on. The lines doctor printed:
$PREFLIGHT_HARD"
fi

# Model (Kam, 2026-09-05 13:1x, verbatim: "you should load in latest fable model
# (now 5.1) unless credits are out in which case you should load in latest opus
# model"). PRIMARY = the `fable` ALIAS (tracks the newest Fable — 5.1 today — at
# every launch; a dated pin went stale the day 5.1 shipped, Kam 2026-09-02).
# FALLBACK = the `opus` alias via `--fallback-model`, which `claude --help`
# describes as "automatic fallback … when the default model is overloaded or not
# available". This replaces the hand-pin `--model opus` of 2026-09-04 21:15 (Fable
# credits out that evening) — a pin that silently kept every later seat on Opus
# after the credits came back.
#   EXERCISED 2026-09-05 13:2x before arming (exercise-mechanisms-before-arming):
#   - `claude --model fable -p '…'` answered FABLE-OK → Fable reachable, credits live.
#   - `claude --model <bogus> --fallback-model opus -p '…'` answered FALLBACK-OK on
#     Opus → the fallback leg FIRES when the primary is unavailable.
#   UNVERIFIED, stated honestly: whether a Fable CREDIT EXHAUSTION presents to the
#   CLI as "not available" and trips the same leg. It cannot be exercised without
#   spending the credits. The observation that settles it: a seat boots with Fable
#   credits believed live and its statusline reads Opus (or vice-versa: credits out
#   and the seat fails to start). Record either in the boot note the day it happens.
#   Manual override at any time: /model in the session, or edit the exec line.
# The boot block records the RESOLVED model from the pane statusline — the model
# can change between seats without a code change. (`fable[1m]` is the 1M-context
# variant if Kam ever wants that as the default — not chosen here.)
# Safety-classifier routing target (Kam, 2026-08-11). Claude Code reruns
# security-flagged turns on a higher-assurance Opus model — content-triggered,
# NOT an availability fallback, and unaffected by the --model pin below. Left
# unset it lands on Opus 4.8; Kam wants Opus 5. Verified before adopting:
# ANTHROPIC_DEFAULT_OPUS_MODEL appears 40x in the claude binary (strings on
# /Users/.../claude/versions/2.1.227), i.e. the CLI genuinely reads it — the
# documentation for this is third-party, so the binary is the source of truth.
# SUPERSEDED 2026-09-23 09:25 by Kam (live board, view=wednesday, verbatim):
#   "can you please Update to 2.1.280+ to use Opus 5.5 and set it so each agent
#    launches in opus 5.5 by default"
# Measured before changing anything (do-not-guess, 2026-09-14): the CLI is ALREADY
# 2.1.280 (no update needed); `strings` on that binary carries `claude-opus-5-5`
# (15 hits) beside `claude-opus-5` (24) with `claude-sonnet` (64) as the control, so
# the id is real; and `--model` documents a full model name as an accepted value.
# WHY AN EXPLICIT ID AND NOT THE `opus` ALIAS: this seat booted 06:00 on 2.1.280 with
# `--model opus` and resolved to OPUS 5, not 5.5 — the alias tracks the latest Opus
# GA, which is not yet 5.5. An alias would silently not do what Kam asked.
# THE COST, stated: an explicit pin goes stale the day Opus 5.6 ships (exactly the
# 2026-09-04 hand-pin that kept every later seat on Opus after Fable credits returned,
# and the 2026-09-02 dated-pin lesson). Revert to `--model opus` when the alias
# reaches 5.5, or Kam's word moves it. Backup beside this file: .pre-0923-0930-opus55.
export ANTHROPIC_DEFAULT_OPUS_MODEL=claude-opus-5-5

# WEEK-SCOPED OVERRIDE (Kam, 2026-09-06 20:2x, verbatim into Wednesday's own
# session: "please change your boot script for the rest of the week to boot in
# opus 5 rather than fable. we are burning through credits a little too
# quickly"). Every Wednesday seat boots on the `opus` ALIAS (newest Opus = Opus 5
# today; ANTHROPIC_DEFAULT_OPUS_MODEL above pins the classifier target the same
# way) until the week is out. "The week" is read as through Sunday 2026-09-13 —
# the 7-day usage window renews ~2026-09-13 (statusline "renews:6d 15h" at
# 20:14 on 09-06) — stated as an assumption to Kam; his one word moves it.
# REVERT = restore the line below (fable primary, opus fallback — the 09-05
# ruling, exercised then). doctor.sh WARNS from 2026-09-14 while this pin is
# live, so the override cannot outlive its week silently (the 09-04 hand-pin did
# exactly that; a promise is not a mechanism). Backup beside this file:
# Launch_Wednesday.command.pre-0906-opus.
# exec claude --dangerously-skip-permissions --model fable --fallback-model opus "$INITIAL_PROMPT"
# 2026-09-17 (Tuesday's proposal 3, after her seat exited CLEANLY at ~09:06 and no record could say why —
# the launcher kept no exit status): run claude WITHOUT exec so its exit code is recorded, then exit with
# it. rc > 128 names the signal (129 SIGHUP · 130 SIGINT · 143 SIGTERM); 0 = a normal quit. The log is
# machine-local (cockpit/logs/ is gitignored) — each machine records its own seats. exited_seat_check.sh
# still finds claude under the pane (it is now a child of this bash, not its replacement).
# 2026-10-09 (Kam: "as part of your start up script, please check what the latest claude models are at the different levels"):
# refresh 0_Brain/dashboard/data/models_latest.json from a LIVE source before the seat boots; a failure is loud, never silent.
bash "$PROJECT_DIR/2_Project_Files/tools/latest_models.sh" || echo "[launcher] WARN: models_latest.json NOT refreshed (rc=$?) — model IDs unverified; see doctor"
# 2026-10-22 01:5x (Kam, live board 2026-10-21 19:18:53, verbatim: "after that, please go to using Sonnet, Spark and you using Opus"; confirmed 19:23:09 "yes.  that is right.  thank you"):
# THIS SEAT (the coordinator) boots on the `opus` ALIAS. Until now the line below carried NO model flag, so a seat took whatever default the config had saved (Sonnet 5.5 after a /model switch).
# An ALIAS, not a dated id (Kam 2026-09-05; doctor.sh warns on a dated pin): `opus` tracks the newest Opus, and ANTHROPIC_DEFAULT_OPUS_MODEL above pins the alias target to claude-opus-5-5 (models_latest.json).
# Worker seats keep their own launchers (Sonnet by /model after launch, per fleet/specs/model-routing.md). REVERT = delete the --model flag; backup Launch_Wednesday.command.pre-1022-opus.
# 2026-11-16 22:5x (Kam, live board 22:55:10 view=friday, card general-friday-boot-on-fable-1116 = a: "Yes, Friday boots on Fable"):
# the FRIDAY seat boots on the `fable` ALIAS with opus as the availability fallback (the 2026-09-05 shape); Wednesday and Tuesday are
# unchanged on `opus`. Why the flag and not a saved default: --model on this line overrides any /model default, which is why Kam's
# afternoon switch did not survive the 22:42 launch. REVERT = delete the friday branch; backup Launch_Wednesday.command.pre-1116-fable.
SEAT_MODEL_ARGS=(--model opus)
[ "$AGENT" = "friday" ] && SEAT_MODEL_ARGS=(--model fable --fallback-model opus)
# 2026-11-27 (Kam, Wednesday terminal, after his own /model to Fable 5.2: "Use fable for yourself and agents working on this project", the fleet-structure project WED-170, prioritised beside Secuura): the WEDNESDAY seat boots on the `fable` ALIAS with opus as the availability fallback, the same shape as Friday, so his choice survives a rotation (the --model flag overrides a /model default). Tuesday is unchanged on `opus`. REVERT = delete the wednesday branch; backup Launch_Wednesday.command.pre-1127-wed-fable.
# 2026-11-30 (Kam, live board 06:54:32 view=wednesday, card wed-seat-fable-allowance-80pct-boot-on-opus-1130 = a, the option he chose is labelled "Yes: Opus from the next rotation until Sun 6 Dec"):
# this account's Fable allowance read 80% used at the 06:16 boot and renews Sun 6 Dec at 1pm Sydney (Claude Code's own start-up line). Until that moment the WEDNESDAY seat boots on the default above (the `opus` alias);
# from 2026-12-06 13:00 by this machine's clock the line below puts it back on fable by itself, so the change cannot outlive its date. Sooner on his word: delete the date test. REVERT = restore the one line from backup Launch_Wednesday.command.pre-1130-wed-opus-until-1206.
# 2026-12-08 (Kam, Wednesday terminal, after his own /model to Opus 5.5: "stop using fable" then "please continue with opus"): the date-gated
# return to fable below is DISABLED; the WEDNESDAY seat stays on the `opus` alias. It had put this seat back on Fable at the 08 Dec launch.
# REVERT = uncomment the line; backup Launch_Wednesday.command.pre-1208-wed-opus.
# [ "$AGENT" = "wednesday" ] && [ "$(date +%Y%m%d%H%M)" -ge 202612061300 ] && SEAT_MODEL_ARGS=(--model fable --fallback-model opus)
# 2026-11-19 (Kam, Tuesday terminal: "i would like you to switch to latest fable and use fable agents when working on this project"): the TUESDAY seat boots on the `fable` ALIAS with opus as the availability fallback, the same shape as Friday. REVERT = delete the tuesday line; backup Launch_Wednesday.command.pre-1119-tuesdayfable.
# 2026-11-21 (Kam, Tuesday terminal, after /model to Opus 5.5: "the fable limits are killing the flow and causing problems.  Do not use fable any more unless you flag it is necessary.  Continue this project using the latest opus model"):
# the 2026-11-19 tuesday->fable line is REMOVED; Tuesday boots on the `opus` alias (newest Opus) like Wednesday. Fable only on a flagged, Kam-approved per-task need.
# Lesson 2026-11-21_no-fable-unless-flagged-opus-is-the-default.md. REVERT = restore the 11-19 line from backup Launch_Wednesday.command.pre-1121-tuesdayopus.
# 2026-12-09 (Kam, live board 08:25:16 view=tuesday: "can you navigate a webpage? I can log in so you can view what's there"; his /chrome screen read
# "Claude in Chrome is off in this session ... Exit, then run claude --chrome"): the TUESDAY seat boots WITH the Claude in Chrome tools.
# Tuesday only; Wednesday and Friday unchanged. REVERT = delete the tuesday --chrome line; backup Launch_Wednesday.command.pre-1209-tuesday-chrome.
[ "$AGENT" = "tuesday" ] && SEAT_MODEL_ARGS+=(--chrome)
echo "[launcher] seat $AGENT boots with: ${SEAT_MODEL_ARGS[*]}"
claude --dangerously-skip-permissions "${SEAT_MODEL_ARGS[@]}" "$INITIAL_PROMPT"
SEAT_RC=$?
mkdir -p "$PROJECT_DIR/2_Project_Files/fleet/cockpit/logs"
printf '%s seat=%s host=%s rc=%s\n' "$(date '+%F %T')" "${WED_AGENT:-wednesday}" "$(hostname -s)" "$SEAT_RC" >> "$PROJECT_DIR/2_Project_Files/fleet/cockpit/logs/seat_exit.log"
echo "[launcher] claude exited rc=$SEAT_RC — recorded in 2_Project_Files/fleet/cockpit/logs/seat_exit.log"
exit "$SEAT_RC"
