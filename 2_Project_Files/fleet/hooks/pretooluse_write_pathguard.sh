#!/bin/bash
# pretooluse_write_pathguard.sh — PreToolUse hook (matcher: Edit|Write|MultiEdit|NotebookEdit).
# REFUSES (exit 2) a file-tool write whose target path is another client's project, the sister
# seat's tree or the shared vault — the SAME rule pathguard.py applies to Bash commands, imported
# from it (forbidden()), so there is one definition of the boundary, not two.
#
# WHY (ledger _ledger_laptop_datasec.md 2026-12-10, s529): pathguard.py was wired only on the Bash
# matcher. s529 wrote an ANSWER file into !CODING/Datasec/OXPd_2/1_Project_Definition/Briefs/ with
# the Write tool; the guard then refused the Bash mv/cp that tried to undo it, which is how the gap
# showed. A boundary that covers one write path of three is a rule, not an enforcement
# (learnings/2026-08-09_an-enforcement-you-must-arm-is-not-one.md).
#
# OVERRIDE: WED_ALLOW_CROSS_TREE=1, exactly as pathguard.py; every use belongs in the session note.
# FAIL-OPEN on a guard error (unparseable input, missing pathguard.py), like the Bash half: a hook
# bug must not brick every file write in the session. Own root = this file's ../../.. (as no_cd.sh).
HOOK_OWN_ROOT="$(cd -P "$(dirname "${BASH_SOURCE[0]}")/../../.." 2>/dev/null && pwd)"
export HOOK_OWN_ROOT
PG_DIR="$(dirname "${BASH_SOURCE[0]}")"
[ "${WED_ALLOW_CROSS_TREE:-}" = "1" ] && exit 0
[ -f "$PG_DIR/pathguard.py" ] || exit 0
HIT=$(PG_DIR="$PG_DIR" python3 -c '
import json, os, sys
sys.path.insert(0, os.environ["PG_DIR"])
try:
    import pathguard
    d = json.load(sys.stdin)
    ti = d.get("tool_input") or {}
    p = ti.get("file_path") or ti.get("notebook_path") or ""
    if p:
        p = os.path.normpath(p)
        if pathguard.forbidden(p, os.environ.get("HOOK_OWN_ROOT", "")):
            print(p)
except Exception:
    pass
' 2>/dev/null)
if [ -n "$HIT" ]; then
  cat >&2 <<MSG
REFUSED by pretooluse_write_pathguard.sh: this file tool WRITES to
  $HIT
which belongs to another client, the sister seat's tree or the shared vault. This seat's root is
$HOOK_OWN_ROOT (read-only everywhere else; hard rules 1 and 2).
An ANSWER or brief for a seat goes in this seat's own tuesday/briefs/; the seat copies it across.
To change another project: brief its agent. Deliberate provisioning Kam asked for:
WED_ALLOW_CROSS_TREE=1, named in the session note.
MSG
  exit 2
fi
exit 0
