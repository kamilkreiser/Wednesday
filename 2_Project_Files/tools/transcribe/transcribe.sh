#!/bin/bash
# transcribe.sh <audio-or-video> <out-dir>
# WHY: Kam, live board 2026-12-02 18:08:41, card datasec-oxpd-steve-part2-local-transcribe-1202 = "a - Transcribe it
# on this Mac" (drive-local install; transcript stays internal in the project's folders). Commission B2485.
# Local speech-to-text with mlx-whisper (Apple silicon) and mlx-community/whisper-large-v3-turbo.
# CLIENT MATERIAL: transcripts stay in the out-dir given, internal, and are NEVER committed to this repo.
# Refuses (rc 2) if the input is missing or the out-dir is inside a git repository and not git-ignored there
# (a gitignored scratch such as fleet/state/ is allowed: nothing there can be committed).
# Writes <out-dir>/<name>.wav (16 kHz mono), <name>.txt and <name>.srt; prints their paths and elapsed seconds.
set -uo pipefail
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
IN="${1:-}"; OUT="${2:-}"
FFMPEG=/opt/homebrew/bin/ffmpeg
if [ -z "$IN" ] || [ -z "$OUT" ]; then echo "usage: transcribe.sh <audio-or-video> <out-dir>" >&2; exit 2; fi
if [ ! -f "$IN" ]; then echo "transcribe.sh: input not found: $IN" >&2; exit 2; fi
mkdir -p "$OUT" || { echo "transcribe.sh: cannot create out-dir: $OUT" >&2; exit 2; }
OUT="$(cd "$OUT" && pwd)"
if git -C "$OUT" rev-parse --is-inside-work-tree >/dev/null 2>&1 && ! { git -C "$OUT" check-ignore -q "$OUT/probe.txt" && git -C "$OUT" check-ignore -q "$OUT/probe.srt" && git -C "$OUT" check-ignore -q "$OUT/probe.wav"; }; then
  echo "transcribe.sh: out-dir is inside a git repository and not git-ignored ($(git -C "$OUT" rev-parse --show-toplevel)); transcripts are client material and must not land in a repo: $OUT" >&2; exit 2
fi
[ -x "$FFMPEG" ] || { echo "transcribe.sh: $FFMPEG missing (brew install ffmpeg)" >&2; exit 3; }
[ -x "$HERE/.venv/bin/python" ] || { echo "transcribe.sh: venv missing; rebuild per PORTABILITY.md 32" >&2; exit 3; }
NAME="$(basename "$IN")"; NAME="${NAME%.*}"
WAV="$OUT/$NAME.wav"
START=$(date +%s)
"$FFMPEG" -nostdin -y -loglevel error -i "$IN" -vn -ac 1 -ar 16000 "$WAV" || { echo "transcribe.sh: ffmpeg failed" >&2; exit 4; }
export HF_HOME="$HERE/models"
"$HERE/.venv/bin/python" -I "$HERE/_run.py" "$WAV" "$OUT/$NAME" || { echo "transcribe.sh: whisper failed" >&2; exit 5; }
END=$(date +%s)
echo "wav: $WAV"; echo "txt: $OUT/$NAME.txt"; echo "srt: $OUT/$NAME.srt"; echo "elapsed: $((END-START)) s"
