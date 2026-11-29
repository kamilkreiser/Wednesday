#!/bin/bash
# B4 — point 4 (finding 4): the names of what the secret-shape rule leaves out. Two sets (the seat tree and a
# project), 14 left-out entries of every kind I could name (a file, a folder with files under it, names holding a
# newline, a tab, a backslash, a carriage return, a leading dash, non-ASCII), a real run and a dry run.
#   a. each name is in the drive list with its shape; the line count equals the run's per-set count and the manifest's;
#   b. EVERY file on the fake NAS is searched for each name, by content and by file name (with controls);
#   c. the list's own file, lying in the source in three spellings, does not travel; a neighbour does;
#   d. a dry run writes the same list and nothing on the fake NAS;
#   e. where ELSE a left-out name can reach the share: a symlink whose TARGET is a left-out file (the symlink list
#      IS copied to the share).
# Then, on the lane's saved REAL lists (counts only, no name printed): how many recorded symlinks point at a
# secret-shaped name, and the line counts of the 15 real left-out lists against the real dry run's manifest.
. "$(dirname "$0")/lib4.sh"; date; uptime; df -h / | tail -1
mkfx() { fixture "$1"; W="$T/vol/WEDNESDAY"; P="$T/vol/Proj"; mkdir -p "$W/src" "$W/certs" "$W/ev" "$W/4_Credentials/deep" "$P/conf" "$W/2_Project_Files"
  echo "export const x=1" > "$W/src/secrets.ts"; echo "PUBLIC CERT" > "$W/certs/root-ca.crt"; echo "{}" > "$W/ev/post_api_credentials_ok.json"; echo "A=1" > "$W/.env.example"; echo ok > "$W/src/main.ts"
  echo "SECRETBODY" > "$W/4_Credentials/token.txt"; echo "SECRETBODY2" > "$W/4_Credentials/deep/inner-name-QA4INNER.txt"
  "$PY" - "$W" "$P" <<'PYEOF'
import os, sys
W, P = sys.argv[1], sys.argv[2]
for n in ["certs/new\nline.pem", "certs/a\ttab.key", "certs/back\\slash.pem", "certs/cr\rname.p12", "certs/-dash.pem", "certs/zażółć-ünï.pem", "certs/ trailing space .env"]:
    open(os.path.join(W, n), "w").write("x")
for n in ["conf/.env", "conf/id_rsa", "conf/service-account-prod.json"]:
    open(os.path.join(P, n), "w").write("x")
open(os.path.join(P, "ordinary.txt"), "w").write("ordinary")
PYEOF
  # the list's own file, lying inside the source in three spellings, and a neighbour that must travel
  for n in "2026-01-01_000000_1_run_WEDNESDAY_left_out_by_secret_shape.tsv" "X_LEFT_OUT_BY_SECRET_SHAPE.TSV" "copy_left_out_by_secret_shape.tsv"; do printf 'OWNLISTMARK %s\n' "$n" > "$W/2_Project_Files/$n"; done
  echo "NEIGHBOURMARK" > "$W/2_Project_Files/left_out_by_secret_shape.tsv.txt"
  # e. symlinks with ordinary names whose targets are left-out files
  ln -s ../4_Credentials/token.txt "$W/src/current-token"; ln -s ../.env.example "$W/src/env-sample"; ln -s main.ts "$W/src/plain-link"
  std_conf "set=General|Proj|$P"; }
NAMES="secrets.ts root-ca.crt post_api_credentials_ok.json .env.example 4_Credentials line.pem tab.key slash.pem name.p12 -dash.pem ünï.pem id_rsa service-account-prod.json QA4INNER"
onnas_c() { /usr/bin/grep -r -l -F -- "$1" "$T/nas" 2>&1 | wc -l | tr -d ' '; }
onnas_n() { find "$T/nas" -name "*$1*" 2>&1 | wc -l | tr -d ' '; }

say "== a. a real run"
mkfx names; RC=$(run "$(at 0 1 0)" r); say "  rc=$RC GOOD=$(good r)"
for st in WEDNESDAY Proj; do
  LF="$(ls "$T"/lane/manifests/wednesday/*_run_${st}_left_out_by_secret_shape.tsv)"
  printed="$(/usr/bin/grep -F -A6 -- "--- set General/$st " "$T/o/r.txt" | /usr/bin/grep -F 'left out by secret shape:' | head -1 | sed -e 's/.*shape: //' -e 's/ entries.*//')"
  inman="$("$PY" -c 'import json,glob,sys
m=json.load(open(glob.glob(sys.argv[1]+"/lane/manifests/wednesday/*_run_manifest.json")[0]))
s=[x for x in m["sets"] if x["dest"]==sys.argv[2]][0]; print("%d/%d" % (s["left_out_by_secret_shape_entries"], sum(e["entries"] for e in s["excluded"] if e["category"]=="secret")))' "$T" "$st")"
  say "  set $st: lines in the drive list $(wc -l < "$LF" | tr -d ' ') | the run printed $printed | the manifest says (entries/sum of secret counts) $inman | bytes with a raw TAB beyond the one separator per line: $("$PY" -c 'import sys; print(sum(l.count("\t") - 1 for l in open(sys.argv[1], encoding="utf-8", errors="surrogateescape").read().split("\n") if l))' "$LF") | raw CR bytes: $(tr -cd '\r' < "$LF" | wc -c | tr -d ' ')"
done
LF="$(ls "$T"/lane/manifests/wednesday/*_run_WEDNESDAY_left_out_by_secret_shape.tsv)"
say "  the WEDNESDAY list as written (od -c would be longer; cat -v):"; cat -v "$LF" | sed 's/^/      /'
say "  a folder is ONE line and nothing under it is named: lines naming 4_Credentials: $(/usr/bin/grep -c -F '4_Credentials' "$LF") ; lines naming the file inside it: $(/usr/bin/grep -c -F 'QA4INNER' "$LF")"
say "== b. every file on the fake NAS searched for each name: by content / by file name (0/0 wanted)"
for n in $NAMES; do printf '    %-32s %s/%s\n' "$n" "$(onnas_c "$n")" "$(onnas_n "$n")"; done
say "    CONTROLS (must be above 0): 'main.ts' by content $(onnas_c main.ts) by name $(onnas_n main.ts) ; 'ordinary' $(onnas_c ordinary) ; the manifest's count key 'left_out_by_secret_shape_entries' by content $(onnas_c left_out_by_secret_shape_entries) ; files on the fake NAS in all: $(find "$T/nas" -type f | wc -l | tr -d ' ')"
say "    the secret bodies on the fake NAS: $(onnas_c SECRETBODY)"
say "== c. the list's own file inside the source: copies of its marker on the fake NAS (0 wanted): $(onnas_c OWNLISTMARK) ; files named *left_out_by_secret_shape.tsv there (any case): $(find "$T/nas" -iname '*left_out_by_secret_shape.tsv' | wc -l | tr -d ' ') ; the neighbour (…tsv.txt) arrived: $(onnas_c NEIGHBOURMARK)"
say "    this run's own lists lie in the seat tree's lane? (the fixture's lane is outside the tree, so the next lines use the planted ones only)"
say "== e. a symlink with an ordinary name whose TARGET is a left-out file: what the symlink list ON THE SHARE holds"
SL="$(ls "$(NBG)"/manifests/*_run_WEDNESDAY_symlinks.tsv 2>&1)"; say "    $SL" | sed "s|$T/||"; cat -v "$SL" 2>&1 | sed 's/^/      /'
say "    so on the fake NAS, by content: 'token.txt' $(onnas_c token.txt) ; '4_Credentials' $(onnas_c 4_Credentials) ; '.env.example' $(onnas_c .env.example)   <- the 0/0 rows of section b for these two names are NOT 0 by content: see the rows above"
say "== d. a dry run on a fresh copy of the same fixture"
mkfx names_dry; nb --dry > "$T/o/d.txt" 2>&1; RC=$?
LD="$(ls "$T"/lane/manifests/wednesday/*_dry_WEDNESDAY_left_out_by_secret_shape.tsv)"; LP="$(ls "$T"/lane/manifests/wednesday/*_dry_Proj_left_out_by_secret_shape.tsv)"
say "  rc=$RC ; dry lists: WEDNESDAY $(wc -l < "$LD" | tr -d ' ') lines, Proj $(wc -l < "$LP" | tr -d ' ') lines ; identical to the real run's lists: $(cmp -s "$LD" "$LF" && echo yes || echo NO) ; files on the fake NAS after the dry run: $(find "$T/nas" -type f | wc -l | tr -d ' ') (the fixture's own outside file is 1)"

say "== f. the lane's saved REAL dry run (stamp 2026-11-27_221134_46090), from the checker's snapshot: COUNTS ONLY"
"$PY" - "$LANE" "$S/snap/nas-backup/manifests/wednesday" 2026-11-27_221134_46090 <<'PYEOF'
import glob, json, os, sys
sys.path.insert(0, sys.argv[1]); import nb_core
d, stamp = sys.argv[2], sys.argv[3]
man = json.load(open(os.path.join(d, stamp + "_dry_manifest.json")))
lists = sorted(glob.glob(os.path.join(d, stamp + "_dry_*_left_out_by_secret_shape.tsv")))
tot = bad = 0
for s in man["sets"]:
    lp = os.path.join(d, "%s_dry_%s_left_out_by_secret_shape.tsv" % (stamp, s["dest"].replace("/", "__")))
    n = sum(1 for _ in open(lp, encoding="utf-8", errors="surrogateescape")) if os.path.exists(lp) else -1
    tot += max(n, 0); bad += (n != s["left_out_by_secret_shape_entries"])
print("  left-out lists on the drive: %d files for %d sets; %d lines in all; sets whose list length differs from the manifest's count: %d" % (len(lists), len(man["sets"]), tot, bad))
links = hit = 0; shapes = {}
for lp in sorted(glob.glob(os.path.join(d, stamp + "_dry_*_symlinks.tsv"))):
    for ln in open(lp, encoding="utf-8", errors="surrogateescape"):
        if "\t" not in ln: continue
        links += 1
        tgt = ln.rstrip("\n").split("\t", 1)[1]
        sh = [nb_core.secret_shape(p) for p in tgt.split("/") if p]
        sh = [x for x in sh if x]
        if sh: hit += 1; shapes[sh[0]] = shapes.get(sh[0], 0) + 1
print("  recorded symlinks in the real lists: %d ; of them with a TARGET path that holds a secret-shaped name: %d %s" % (links, hit, dict(sorted(shapes.items()))))
print("  (a real run copies the symlink lists to the share's manifests folder; the dry run wrote them on the drive only)")
PYEOF
date; uptime; df -h / | tail -1
