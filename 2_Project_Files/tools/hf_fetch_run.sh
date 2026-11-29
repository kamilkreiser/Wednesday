#!/bin/bash
# hf_fetch_run.sh - run hf_fetch.py on a plan, detached, and post its last line to Kam's WED panel when it ends.
# Built 2026-11-30 (card general-256-mac-models-download-set-to-nas-1130 = a). A multi-hour run must not end
# silently: the end (DONE ok/skip/fail, or a crash rc) lands on the panel, not only in a log.
# Usage: nohup bash hf_fetch_run.sh <plan.json> <log file> >/dev/null 2>&1 &
DIR="$(cd "$(dirname "$0")" && pwd)"
PLAN="$1"; LOG="$2"
[ -r "$PLAN" ] && [ -n "$LOG" ] || { echo "usage: hf_fetch_run.sh <plan.json> <log file>" >&2; exit 2; }
echo "$(date '+%Y-%m-%d %H:%M:%S') START pid $$ plan $PLAN" >> "$LOG"
python3 -I "$DIR/hf_fetch.py" "$PLAN" >> "$LOG" 2>&1
RC=$?
LAST="$(tail -1 "$LOG")"
echo "$(date '+%Y-%m-%d %H:%M:%S') END rc $RC" >> "$LOG"
bash "$DIR/chat_reply.sh" --project WED "The model download to the NAS has finished, exit code $RC. Its last line reads: ${LAST#* * }. The log is beside the models in the AI-Models folder." >> "$LOG" 2>&1
