#!/bin/bash
# Wednesday's voice — speak a short message aloud to Kam.
#
# Usage: speak.sh "message"            (1-3 sentences, written for the ear)
#        WEDNESDAY_VOICE=Daniel speak.sh "message"   (voice override)
#        WEDNESDAY_MUTE=1 speak.sh "..."             (print instead of speak)
#
# Protocol: 0_Brain/identity/voice-protocol.md. This script is the single seam
# for the TTS backend — upgrade to neural TTS here without changing callers.

set -u

# Voice preference (Kam, 2026-07-31: auditioned and chose Matilda Premium —
# neural en_AU). Fallback chain covers machines without the download
# (PORTABILITY.md item 2). WEDNESDAY_VOICE overrides everything.
if [ -z "${WEDNESDAY_VOICE:-}" ]; then
  INSTALLED="$(say -v '?' 2>/dev/null)"
  if echo "$INSTALLED" | grep -q '^Matilda (Premium)'; then
    VOICE="Matilda (Premium)"
  elif echo "$INSTALLED" | grep -q '^Matilda (Enhanced)'; then
    VOICE="Matilda (Enhanced)"
  elif echo "$INSTALLED" | grep -q '^Moira (Enhanced)'; then
    VOICE="Moira (Enhanced)"
  else
    VOICE="Moira"
  fi
else
  VOICE="$WEDNESDAY_VOICE"
fi
RATE="${WEDNESDAY_RATE:-175}"
MSG="${1:-}"

if [ -z "$MSG" ]; then
  echo "usage: speak.sh \"message\"" >&2
  exit 1
fi

# Log everything spoken (ear-channel audit trail, useful for tuning).
LOG_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)/0_Brain/daily"
# SEAT NOTES (2026-09-16): log beside the SEAT's own note — the same directory note_entry.sh
# resolves, via tools/seat_note.sh (TUESDAY tree -> 0_Brain/daily_tuesday). This script is the
# ALERTING channel, so seat resolution may never fail it: the resolver runs in a SUBSHELL (an
# unbound variable or a bad source there cannot exit this script), and if it is missing,
# unreadable or refuses, the log stays in the SHARED 0_Brain/daily/ with one stderr line.
SEAT_LOG_DIR="$( SN="${LOG_DIR%/0_Brain/daily}/2_Project_Files/tools/seat_note.sh"
  [ -r "$SN" ] && . "$SN" && seat_note_dir "${LOG_DIR%/0_Brain/daily}" speak && mkdir -p "$SEAT_NOTE_DIR" && printf '%s' "$SEAT_NOTE_DIR" )"
if [ -n "$SEAT_LOG_DIR" ]; then
  LOG_DIR="$SEAT_LOG_DIR"
else
  echo "speak: seat note directory not resolved — fell back to logging in the shared $LOG_DIR" >&2
fi

# ── A COUNT NAMES ITS LISTING (B2530, Tuesday s368 2026-12-03; ledger w=3 REGRESSION: boot-greeting
# counts to Kam s346 11-30, s365 12-02, s368 12-03; lesson 2026-08-15_a-cap-is-never-neutral.md) ──
# A message holding a NUMBER within three words before agent(s)/seat(s)/card(s)/PR(s)/pull request(s)/
# ticket(s)/item(s) wait/page(s) is REFUSED (rc 6, nothing logged as spoken, nothing spoken) unless
# COUNT_SOURCE='<the listing the number came from>' is set; then the message is unchanged and a
# "COUNT_SOURCE: <value>" line goes to .spoken.log. Runs BEFORE the [spoken] log line and the mute /
# browser-speaks / quiet-hours branches, so every path is covered. This is the ALERTING channel, so a
# checker that itself errors (rc not 0/10) WARNS loudly and lets the message through — it never mutes Wednesday.
CS_CHECK="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)/tools/count_source_check.py"
_cs_hits="$(printf '%s' "$MSG" | python3 "$CS_CHECK")"; _cs_rc=$?
_cs_src="$(printf '%s' "${COUNT_SOURCE:-}" | tr -d '[:space:]')"
if [ "$_cs_rc" -eq 10 ]; then
  if [ -n "$_cs_src" ]; then
    printf '%s COUNT_SOURCE: %s\n' "$(date '+%Y-%m-%d %H:%M:%S')" "$COUNT_SOURCE" >> "$LOG_DIR/.spoken.log" || echo "speak: could not write the COUNT_SOURCE line to $LOG_DIR/.spoken.log" >&2
    echo "speak: count [$(printf '%s' "$_cs_hits" | paste -sd ';' -)] passed on COUNT_SOURCE: $COUNT_SOURCE" >&2
  else
    echo "speak: REFUSED (rc 6) — a count without its source: [$(printf '%s' "$_cs_hits" | paste -sd ';' -)]" >&2
    echo "  Nothing was spoken or logged. A count to Kam must name the listing it came from (ledger w=3, B2530)." >&2
    echo "  Fix: run the listing now and re-send with COUNT_SOURCE='<command + time: result>'," >&2
    echo "  e.g. COUNT_SOURCE='tmux list-panes 10:17: 2 Datasec panes' — or say it without the number." >&2
    exit 6
  fi
elif [ "$_cs_rc" -ne 0 ]; then
  echo "speak: ⚠ count_source_check.py FAILED (rc=$_cs_rc, $CS_CHECK) — count guard NOT applied to this message" >&2
fi
printf '%s [spoken] %s\n' "$(date '+%Y-%m-%d %H:%M:%S')" "$MSG" >> "$LOG_DIR/.spoken.log" 2>/dev/null || true

if [ "${WEDNESDAY_MUTE:-0}" = "1" ]; then
  echo "[muted] $MSG"
  exit 0
fi

# ── BROWSER IS THE ONLY VOICE (Kam, 2026-09-08 14:24, verbatim: "Can you change it
# so that only the browser speaks?") ─────────────────────────────────────────────
# Two speech paths existed and he heard both at once: this script through the Mac's
# own `say`, and the panel autoplaying each new reply through /api/speak. He chose
# the browser. So the machine-side path is SILENT by default — the line is still
# written to .spoken.log above, so the record of what Wednesday would have said
# survives and nothing that reads that log breaks.
#
# WHAT STILL SPEAKS: the panel, reading the FIRST PARAGRAPH of each mirrored reply
# (server.py ear_text) — which is the BLUF, i.e. the 1-3 sentences the voice
# protocol always asked for. So the protocol is unchanged; only the speaker moved.
#
# HONEST CONSEQUENCE, stated rather than discovered: with the browser closed, or on
# a headless machine, THERE IS NO VOICE AT ALL. Anything that must reach Kam when he
# is not looking at the page has to be a notification, not speech. Overrides, for a
# machine with no panel or a genuine emergency:
#   WEDNESDAY_SPEAK_LOCAL=1  — speak from this machine anyway
#   /api/speak is unaffected; the panel calls it directly and never comes through here.
if [ "${WEDNESDAY_SPEAK_LOCAL:-0}" != "1" ] && [ "${SPEAK_FROM_SERVER:-0}" != "1" ]; then
  echo "[browser speaks, not this machine — Kam 2026-09-08 14:24; logged, not spoken] $MSG"
  exit 0
fi

# Quiet hours (voice-protocol.md + daily-rhythm-6-to-23): NO speech 23:00–06:00
# unless something is genuinely on fire. This was rule-only until 2026-09-07,
# when a fresh 00:16 seat misread the clock as morning and spoke — the rule
# lived nowhere in the path (an-enforcement-you-must-arm; a-promise-is-not-a-
# mechanism). Now it is a guard. Override for a real emergency:
# WEDNESDAY_SPEAK_URGENT=1. WEDNESDAY_TEST_HOUR forces the hour for exercising
# both branches (close-ritual pattern, valid-is-not-delivered).
HOUR="${WEDNESDAY_TEST_HOUR:-$(date +%H)}"
HOUR=$((10#$HOUR))
if [ "${WEDNESDAY_SPEAK_URGENT:-0}" != "1" ] && { [ "$HOUR" -ge 23 ] || [ "$HOUR" -lt 6 ]; }; then
  echo "[quiet hours ${HOUR}:00 — NOT spoken; text stands. Set WEDNESDAY_SPEAK_URGENT=1 only if genuinely on fire] $MSG"
  exit 0
fi

# Background so the calling session never blocks on audio.
say -v "$VOICE" -r "$RATE" "$MSG" >/dev/null 2>&1 &
echo "[spoken:$VOICE] $MSG"
