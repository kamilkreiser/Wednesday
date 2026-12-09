#!/bin/bash
# brief_seat.sh (TUESDAY's) — run a Claude build seat in a Datasec project folder with a brief FILE as its commission.
# It runs INSIDE a cockpit pane:
#   cockpit.sh add <Datasec/Name> "bash '/Volumes/Laptop-DEV/TUESDAY/2_Project_Files/tuesday/brief_seat.sh' '<project dir>' '<absolute brief path>'"
#
# WHY (2026-10-16, Tuesday s108): Friday handed Tuesday HPSM-POC, the MPS Calculator and Security Composer. Their
# own Launch_Claude.command takes "the NEWEST file in 1_Project_Definition/Briefs/" as the commission and names
# Friday as coordinator, and Tuesday may not write into a project's Briefs folder (hard rule 1). Friday launched
# them with 2_Project_Files/friday/brief_seat.sh, which runs the seat under FRIDAY's own Datasec identity
# (friday_as.sh -> FRIDAY/4_Credentials/clients/datasec). Her handover says: use your own identity, never hers.
# So this copy differs from Friday's in exactly three ways:
#   1. identity = the PROJECT's own config dirs (4_Credentials/.azure, .gh-config), exactly as its launcher exports them;
#   2. the brief is an ABSOLUTE path in Tuesday's tree (read-only to the seat; the brief's step 0 copies it in);
#   3. the prompt names Tuesday, and the model is read from models_latest.json (never typed).
set -u
DIR="${1:?project dir}"; BRIEF="${2:?absolute brief path}"
SELF_DIR="$(cd "$(dirname "$0")" && pwd)"; TREE="$(cd "$SELF_DIR/../.." && pwd)"
[ -d "$DIR" ] || { echo "brief_seat: no such project dir: $DIR" >&2; exit 2; }
[ -f "$BRIEF" ] || { echo "brief_seat: no such brief: $BRIEF" >&2; exit 2; }
case "$DIR" in */!CODING/Datasec/*) ;; *) echo "brief_seat: REFUSED — $DIR is not a Datasec project (Tuesday's scope is Datasec only)" >&2; exit 2 ;; esac
# stamp_check gate (2026-11-13, ledger w=3 REGRESSION of the stamped-text-not-measured family): a kit dated
# 2026-11-13 or later must have every literal it tells a seat to match measured in its .measured sidecar.
KDATE=$(basename "$BRIEF" | /usr/bin/grep -o -E '^[0-9]{4}-[0-9]{2}-[0-9]{2}')
if [ -n "$KDATE" ] && [ ! "$KDATE" \< "2026-11-13" ]; then
  # B2946 2026-12-09: the refusal names its real cause by stamp_check's rc (it used to call every refusal a sidecar problem).
  python3 -I -B "$(dirname "$0")/tools/stamp_check.py" "$BRIEF" > /dev/null 2>&1; SC_RC=$?
  if [ "$SC_RC" -ne 0 ]; then
    case "$SC_RC" in
      1) if [ -f "$BRIEF.measured" ]; then SC_WHY="a literal the kit tells the seat to match is not measured in its .measured sidecar (rc 1); fill the sidecar"
         else SC_WHY="its .measured sidecar is missing (rc 1): $BRIEF.measured; write it (stamp_check.py <kit> --init) and measure each line"; fi ;;
      3) SC_WHY="the kit is empty (rc 3)" ;;
      4) SC_WHY="its read list is refused (rc 4: over the 153600 B cap, or a file it cannot size; STAMP_CHECK_REPO was set to '${STAMP_CHECK_REPO:-}'); range the large files or name the HANDOVER step and a resume kit in S7" ;;
      5) SC_WHY="BOTH the claims (a literal not measured in the .measured sidecar) AND the read list (rc 5); fix the sidecar and the read list" ;;
      *) SC_WHY="stamp_check.py exited rc $SC_RC (not a known refusal code)" ;;
    esac
    echo "brief_seat: REFUSED — stamp_check.py fails on $BRIEF: $SC_WHY. Run: python3 $(dirname "$0")/tools/stamp_check.py '$BRIEF' to see each line" >&2; exit 2
  fi
fi
# LEVEL (2026-10-19, s119): routing v1.0 (Kam-approved 2026-10-18) puts tier-2 gates on Sonnet, and a /model switch
# after launch leaves the seat's FIRST turn on Opus. BRIEF_SEAT_LEVEL=sonnet|opus (default opus) picks the level;
# the id is still read from models_latest.json, never typed. Any other value REFUSES.
LEVEL="${BRIEF_SEAT_LEVEL:-opus}"
# fable added 2026-11-20 (s296): the product owner's instruction of 2026-11-19 puts every Datasec/OXPd agent on the newest Fable.
case "$LEVEL" in opus|sonnet|fable) ;; *) echo "brief_seat: REFUSED — BRIEF_SEAT_LEVEL '$LEVEL' is not opus, sonnet or fable" >&2; exit 2 ;; esac
MODEL="$(python3 -c 'import json,sys; print(json.load(open(sys.argv[1]))["levels"][sys.argv[2]]["model_id"])' "$TREE/0_Brain/dashboard/data/models_latest.json" "$LEVEL")" \
  || { echo "brief_seat: could not read the $LEVEL model id from models_latest.json" >&2; exit 2; }
[ "${BRIEF_SEAT_PRINT_MODEL:-0}" = 1 ] && { echo "brief_seat: model=$MODEL (level $LEVEL; print-only, nothing launched)"; exit 0; }
cd "$DIR" || exit 2
unset GH_TOKEN GITHUB_TOKEN GH_ENTERPRISE_TOKEN AZURE_CLIENT_ID AZURE_CLIENT_SECRET AZURE_TENANT_ID
export AZURE_CONFIG_DIR="$DIR/4_Credentials/.azure"
export GH_CONFIG_DIR="$DIR/4_Credentials/.gh-config"
if [ -x "$DIR/.tools/dotnet/dotnet" ]; then
  export DOTNET_ROOT="$DIR/.tools/dotnet"; export PATH="$DOTNET_ROOT:$PATH"; export DOTNET_CLI_TELEMETRY_OPTOUT=1
fi
echo "brief_seat: dir=$DIR"; echo "brief_seat: brief=$BRIEF"; echo "brief_seat: model=$MODEL"
echo "brief_seat: gh=$(gh api user -q .login 2>&1 | head -1)"
PROMPT="ultrathink

You are a build seat launched by Tuesday (Kam's Datasec coordinator seat) in the project folder $(basename "$DIR"). Tuesday is your coordinator. Read ./CLAUDE.md and 1_Project_Definition/CLARIFICATIONS.md first, then execute the brief ${BRIEF} exactly (it lives in Tuesday's tree, read-only to you). Your wrap is the STATUS file the brief names; questions go to tuesday-agent@agentmail.to. Never delete (quarantine). Secrets stay in 4_Credentials/ and 3_Access_Keys/."
exec claude --dangerously-skip-permissions --model "$MODEL" "$PROMPT"
