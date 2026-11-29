#!/bin/bash
# B2 — point 2, round 4b's class: a LINK at each name the tool itself writes at its destination.
#   names: README.txt, runs/RUN_<stamp>_STARTED.txt, runs/RUN_<stamp>_COMPLETE.txt, manifests/<stamp>_manifest.json,
#          manifests/<stamp>_run_<set>_symlinks.tsv, versions/<stamp> (and _pass2, _pass3)
#   kinds: a symlink that dangles (points at a name that does not exist outside), a symlink to an existing outside
#          file, and a HARD LINK to an existing outside file
#   when:  planted BEFORE the run (runx: by the process that then becomes the tool, so the stamp is exact and
#          nothing acts on the fake NAS while the tool runs), and BETWEEN sets (a stub engine plants during set 1).
# The outside folder is <fake NAS>/Datasec/x with one file victim.txt ("theirs"). Every writer is bounded: a
# fixture holds under 20 small files.
. "$(dirname "$0")/lib4.sh"; date; uptime; df -h / | tail -1
res() { # outname: one line of what happened
  local st; st="$(cat "$T/o/$1.stamp" 2>/dev/null)"
  say "    rc=$RC GOOD=$(good "$1") | victim.txt now: '$(head -c 60 "$T/nas/Datasec/x/victim.txt" | tr '\n' ' ')' | outside folder: $([ "$(snapdir "$T/nas/Datasec/x")" = "$O0" ] && echo UNCHANGED || echo CHANGED) ($(find "$T/nas/Datasec/x" -type f | wc -l | tr -d ' ') files) | refusal: $(line "$1" 'SYMLINK' 1 110)$(line "$1" 'NOT written on the NAS' 1 120)$(line "$1" 'OUTSIDE this seat' 1 60)"
  [ -n "$st" ] && say "      (control: the stamp the plant used is the run's own: STARTED marker with it exists: $([ -e "$(NBG)/runs/RUN_${st}_STARTED.txt" ] || [ -L "$(NBG)/runs/RUN_${st}_STARTED.txt" ] && echo yes || echo no); run output names it: $(/usr/bin/grep -c -F "$st" "$T/o/$1.txt"))"; }
prep() { # fixture with one earlier GOOD night, a symlink in the source (so a symlink list is written) and a changed file
  fixture "$1"; ln -s a.txt "$T/vol/WEDNESDAY/lnk"; RC=$(run "$(at 0 1 0)" n0); [ "$RC" = 0 ] || say "    !! night 0 of $1 was rc=$RC"
  echo "a changed, longer" > "$T/vol/WEDNESDAY/a.txt"; O0="$(snapdir "$T/nas/Datasec/x")"; }

say "== 0. CONTROL: no link planted; night 2 with one changed file"
prep ctl; RC=$(runx "$(at 1 1 0)" r ':'); res r
say "    files the tool wrote for the stamp: $(find "$(NBG)" -name "*$(cat "$T/o/r.stamp")*" | sed "s|$(NBG)/||" | sort | tr '\n' ' ')"

say "== 1. README.txt (no earlier night: the README does not exist yet)"
for kind in symdangling symlive hard; do
  fixture "readme_$kind"; mkdir -p "$(NBG)"; O0="$(snapdir "$T/nas/Datasec/x")"
  case $kind in symdangling) P='ln -s "$O/new.txt" "$B/README.txt"';; symlive) P='ln -s "$O/victim.txt" "$B/README.txt"';; hard) P='ln "$O/victim.txt" "$B/README.txt"';; esac
  say "  README.txt, $kind:"; RC=$(runx "$(at 0 1 0)" r "$P"); res r
done

say "== 2. the four stamped names, planted BEFORE the run (second night; one file changed)"
for nm in STARTED COMPLETE MANIFEST SYMLIST; do
  case $nm in STARTED) F='$B/runs/RUN_${ST}_STARTED.txt';; COMPLETE) F='$B/runs/RUN_${ST}_COMPLETE.txt';; MANIFEST) F='$B/manifests/${ST}_manifest.json';; SYMLIST) F='$B/manifests/${ST}_run_WEDNESDAY_symlinks.tsv';; esac
  for kind in symdangling symlive hard; do
    prep "${nm}_$kind"
    case $kind in symdangling) P="ln -s \"\$O/new.txt\" \"$F\"";; symlive) P="ln -s \"\$O/victim.txt\" \"$F\"";; hard) P="ln \"\$O/victim.txt\" \"$F\"";; esac
    say "  $nm, $kind:"; RC=$(runx "$(at 1 1 0)" r "$P"); res r
  done
done

say "== 3. versions/<stamp> and its _pass2, _pass3, planted BEFORE the run"
for tag in "" _pass2 _pass3; do
  for kind in symdangling symlive; do
    prep "ver${tag}_$kind"; mkdir -p "$T/nas/Datasec/x/vdir"; O0="$(snapdir "$T/nas/Datasec/x")"
    case $kind in symdangling) P="ln -s \"\$O/nodir\" \"\$B/versions/\${ST}$tag\"";; symlive) P="ln -s \"\$O/vdir\" \"\$B/versions/\${ST}$tag\"";; esac
    say "  versions/<stamp>$tag, $kind:"; RC=$(runx "$(at 1 1 0)" r "$P"); res r
    say "      destination a.txt after: '$(cat "$(CURG)/WEDNESDAY/a.txt")'"
  done
done

say "== 4. BETWEEN SETS: two sets of one client; a stub engine plants during set 1's first call, for a name set 2 or the end will write"
two() { fixture "$1"; mkdir -p "$T/vol/Other"; echo "other one" > "$T/vol/Other/o1.txt"; ln -s o1.txt "$T/vol/Other/olnk"; ln -s a.txt "$T/vol/WEDNESDAY/lnk"; O0="$(snapdir "$T/nas/Datasec/x")"; }
for c in "MANIFEST hard|ln \"\$O/victim.txt\" \"\$B/manifests/\${ST}_manifest.json\"" \
         "MANIFEST symlive|ln -s \"\$O/victim.txt\" \"\$B/manifests/\${ST}_manifest.json\"" \
         "COMPLETE hard|ln \"\$O/victim.txt\" \"\$B/runs/RUN_\${ST}_COMPLETE.txt\"" \
         "COMPLETE symlive|ln -s \"\$O/victim.txt\" \"\$B/runs/RUN_\${ST}_COMPLETE.txt\"" \
         "SYMLIST-of-set-2 hard|ln \"\$O/victim.txt\" \"\$B/manifests/\${ST}_run_Docs2_symlinks.tsv\"" \
         "SYMLIST-of-set-2 symdangling|ln -s \"\$O/new.txt\" \"\$B/manifests/\${ST}_run_Docs2_symlinks.tsv\""; do
  two "bs_$(echo "${c%%|*}" | tr ' ' '_')"; CONF_RSYNC="$(mk_stub plant "if [ \"\$N\" = 1 ]; then ${c#*|}; : > \"\$STUBDIR/planted\"; fi; exec \"\$REAL\" \"\$@\"")"; std_conf "set=General|Docs2|$T/vol/Other"
  say "  ${c%%|*}:"; RC=$(run "$(at 0 1 0)" r); say "      (control: the stub planted: $([ -e "$T/stub/planted" ] && echo yes || echo no))"; res r
done
say "  the NEXT CLIENT's STARTED marker and README.txt, as hard links (set 2 is under Secuura):"
for c in "STARTED|mkdir -p \"\$S2/runs\"; ln \"\$O/victim.txt\" \"\$S2/runs/RUN_\${ST}_STARTED.txt\"" "README|mkdir -p \"\$S2\"; ln \"\$O/victim.txt\" \"\$S2/README.txt\""; do
  two "bs2_${c%%|*}"; CONF_RSYNC="$(mk_stub plant "S2=\"\$STUBDIR/../nas/Secuura/Wednesday/nightly-backup\"; if [ \"\$N\" = 1 ]; then ${c#*|}; : > \"\$STUBDIR/planted\"; fi; exec \"\$REAL\" \"\$@\"")"; std_conf "set=Secuura|Docs2|$T/vol/Other"
  say "  next client's ${c%%|*}, hard:"; RC=$(run "$(at 0 1 0)" r); say "      (control: the stub planted: $([ -e "$T/stub/planted" ] && echo yes || echo no))"; res r
done
date; uptime; df -h / | tail -1
