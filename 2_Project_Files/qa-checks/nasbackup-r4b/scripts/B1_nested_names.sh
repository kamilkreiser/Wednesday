#!/bin/bash
# B1 — point 1 (finding 1, and finding 5's smallest form): my own shapes of nested destination names. Two extra
# sets of client General with sources P1 and P2 (each holds readme.txt with its own content), named by the case.
# For each: exit code, GOOD lines, the refusal, and when the run was accepted whether each set's file holds its
# OWN content at the destination. Then the REAL conf, loaded read-only by the 4b engine's own load_conf.
. "$(dirname "$0")/lib4.sh"; date; uptime; df -h / | tail -1
N=0
try() { # label, dest1, dest2, [client2]
  N=$((N+1)); fixture "n$N"; mkdir -p "$T/vol/P1" "$T/vol/P2"; echo "P1-CONTENT" > "$T/vol/P1/readme.txt"; echo "P2-CONTENT-longer" > "$T/vol/P2/readme.txt"
  std_conf "set=General|$2|$T/vol/P1" "set=${4:-General}|$3|$T/vol/P2"
  RC=$(run "$(at 0 1 0)" r); local own="-"
  if [ "$RC" = 0 ]; then own="P1 holds $(/usr/bin/grep -r -l -x -F P1-CONTENT "$T/nas" 2>&1 | /usr/bin/grep -c -F '/current/') P2 holds $(/usr/bin/grep -r -l -x -F P2-CONTENT-longer "$T/nas" 2>&1 | /usr/bin/grep -c -F '/current/')"; fi
  say "  $1: rc=$RC GOOD=$(good r) own-content copies: $own | $(line r 'REFUSED' 1 400 | sed -e 's/.*REFUSED — //' | cut -c1-105)"; }
PYU() { "$PY" -c 'import sys,unicodedata; print(unicodedata.normalize(sys.argv[1], sys.argv[2]))' "$1" "$2"; }
say "== nested, must be refused (rc 2, GOOD 0)"
try "X and X/sub"                         "Proj" "Proj/sub"
try "inner first"                         "Proj/sub" "Proj"
try "another case"                        "Proj" "PROJ/Sub"
try "three levels, top and bottom"        "A/B/C" "A"
try "three levels, middle and bottom"     "A/B/C" "A/B"
try "NFC outer, NFD inner"                "$(PYU NFC 'Café')" "$(PYU NFD 'Café')/x"
try "NFD outer, NFC inner, other case"    "$(PYU NFD 'café')" "$(PYU NFC 'CAFÉ')/x"
try "the same name twice"                 "Proj" "Proj"
try "the same name, NFC and NFD"          "$(PYU NFC 'Café')" "$(PYU NFD 'Café')"
try "one name under two clients"          "Proj" "Proj" Secuura
try "one name under two clients, case"    "Proj" "proj" Secuura
say "== malformed names, must be refused"
try "trailing separator"                  "Proj" "Proj/"
try "doubled separator"                   "Proj" "Proj//sub"
try "a dot part"                          "Proj" "Proj/./sub"
try "a dot-dot part"                      "Proj" "Proj/../Proj/sub"
try "absolute"                            "Proj" "/Proj/sub"
say "== NOT nested, must be accepted (rc 0, GOOD 1) with each set's file holding its own content (1 and 1)"
try "a prefix of a NAME, not a path part" "Proj" "Proj2"
try "... with a dash"                     "Proj" "Proj-sub"
try "... shorter"                         "Proj" "Pro"
try "siblings three levels down"          "A/B/C" "A/B/D"
try "siblings, one deeper"                "A/B/C" "A/X"
try "nested under ANOTHER client"         "Proj" "Proj/sub" Secuura
say "== edges: what the rule says, and what the fake NAS (case-folding APFS) then holds"
try "sharp s against SS (casefold makes them equal)"      "Straße" "STRASSE/x"
try "fullwidth letter (a different name everywhere)"      "Proj" "Ｐroj/sub"
try "trailing dot on the outer name"                      "Proj." "Proj/sub"
try "trailing space on the outer name"                    "Proj " "Proj/sub"
try "a backslash in place of the separator"               "Proj" 'Proj\sub'
say "== the REAL conf, read-only, through the 4b engine's own load_conf (no NAS path is touched: nas_root is only a string here)"
"$PY" - "$LANE" "$S/snap/nas-backup/seats/wednesday.conf" <<'PYEOF'
import os, sys, hashlib
sys.path.insert(0, sys.argv[1]); import nb_core
C = nb_core.Ctx.__new__(nb_core.Ctx)
C.seat, C.info, C.troot, C.tree, C.conf_file = "wednesday", nb_core.SEATS["wednesday"], None, "/Volumes/DevMASTER/WEDNESDAY", sys.argv[2]
print("  conf sha256 %s" % hashlib.sha256(open(sys.argv[2], "rb").read()).hexdigest()[:16])
try:
    c = C.load_conf()
except nb_core.Refused as e:
    print("  REFUSED: %s" % e); sys.exit(0)
sets = c["sets"]
def parts(s): return tuple(p.casefold() for p in s["dest"].split("/"))
same = cross = names2 = 0
for i, a in enumerate(sets):
    for b in sets[i + 1:]:
        n = min(len(parts(a)), len(parts(b)))
        if parts(a)[:n] == parts(b)[:n]:
            if a["client"] == b["client"]: same += 1
            else: cross += 1
        if parts(a) == parts(b): names2 += 1
print("  LOADED: %d sets (%s); nested pairs in one client: %d; nested pairs across two clients: %d; names used twice: %d; allow_empty: %d; exclude_path: %d"
      % (len(sets), ", ".join("%s=%d" % (k, sum(1 for s in sets if s["client"] == k)) for k in sorted(set(s["client"] for s in sets))), same, cross, names2, len(c["allow_empty"]), len(c["exclude_path"])))
PYEOF
date; uptime; df -h / | tail -1
