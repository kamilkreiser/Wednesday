#!/bin/bash
# B2b — point 2, the rest: (p) a link put at a PARENT level of the destination while a set is being copied
# (the seat folder, the nightly-backup folder), with and without putting the folder back; (d) the level BELOW
# versions/<stamp> that the seat says is not looked at: a link there, planted before the run, met by the engine's
# --backup-dir and by the tool's own move of a type-changed entry; (i) versions/<stamp> as a link that stays
# INSIDE the seat's folder (to current/): contained, so not refused: what happens to a replaced file's old copy?
# Bounded: under 20 small files per fixture.
. "$(dirname "$0")/lib4.sh"; date; uptime; df -h / | tail -1
six() { fixture "$1"; for i in 1 2 3 4 5 6; do echo "v0 file $i" > "$T/vol/WEDNESDAY/sub/g$i.txt"; done; CONF_CHUNK=2; std_conf; }
outside() { find "$T/nas/Datasec/x" -type f | sed "s|$T/nas/Datasec/x/||" | sort | tr '\n' ' '; }

say "== p0. CONTROL (the seat's own cell, re-made): versions/ swapped for a link to outside during chunk 1 of 4"
six p0; RC=$(run "$(at 0 1 0)" n0); for i in 1 2 3 4 5 6; do echo "v1 file $i, longer" > "$T/vol/WEDNESDAY/sub/g$i.txt"; done
CONF_RSYNC="$(mk_stub sv 'if [ "$N" = 1 ]; then mv "$B/versions" "$STUBDIR/taken/versions"; mkdir -p "$O/v"; ln -s "$O/v" "$B/versions"; fi; exec "$REAL" "$@"')"; std_conf
RC=$(run "$(at 1 1 0)" r); say "    rc=$RC GOOD=$(good r) | stopped: $(line r 'stopped in set' 1 400 | sed 's/.*stopped in set/stopped in set/') | files outside: $(outside)"

say "== p1. the SEAT folder (<NAS>/General/Wednesday) moved into another client's folder and replaced by a link to it, during chunk 1 of 4 (first night)"
six p1; mkdir -p "$T/nas/General/Wednesday"
CONF_RSYNC="$(mk_stub sw 'if [ "$N" = 1 ]; then mv "$STUBDIR/../nas/General/Wednesday" "$O/W"; ln -s "$O/W" "$STUBDIR/../nas/General/Wednesday"; fi; exec "$REAL" "$@"')"; std_conf
RC=$(run "$(at 0 1 0)" r); say "    rc=$RC GOOD=$(good r) COMPLETE markers on the fake NAS: $(completed) | engine calls: $(cat "$T/stub/calls") | stopped: $(line r 'stopped in set' 1 200 | cut -c1-80)"
say "    <NAS>/General/Wednesday is now: $(stat -f '%HT' "$T/nas/General/Wednesday") -> $(readlink "$T/nas/General/Wednesday" | sed "s|$T/||")"
say "    files of this backup under the OTHER client's folder (nas/Datasec/x): $(find "$T/nas/Datasec/x" -type f | wc -l | tr -d ' ') ; of them planned source files: $(find "$T/nas/Datasec/x/W/nightly-backup/current" -type f 2>/dev/null | wc -l | tr -d ' ') ; a COMPLETE marker there: $(find "$T/nas/Datasec/x" -name 'RUN_*_COMPLETE.txt' | wc -l | tr -d ' ') ; a manifest there: $(find "$T/nas/Datasec/x" -name '*_manifest.json' | wc -l | tr -d ' ')"
say "    state last_attempt.status=$(state last_attempt.status) last_good set=$( [ "$(state last_good)" = None ] && echo no || echo yes)"
say "    the next night: rc=$(run "$(at 1 1 0)" r2) $(line r2 REFUSED 1 130 | sed "s|$T/||g")"

say "== p2. the same at the nightly-backup level, on a SECOND night (6 changed files, chunks of 2)"
six p2; RC=$(run "$(at 0 1 0)" n0); for i in 1 2 3 4 5 6; do echo "v1 file $i, longer" > "$T/vol/WEDNESDAY/sub/g$i.txt"; done
CONF_RSYNC="$(mk_stub sn 'if [ "$N" = 1 ]; then mv "$B" "$O/nb"; ln -s "$O/nb" "$B"; fi; exec "$REAL" "$@"')"; std_conf
RC=$(run "$(at 1 1 0)" r); say "    rc=$RC GOOD=$(good r) | engine calls: $(cat "$T/stub/calls") | stopped: $(line r 'stopped in set' 1 200 | cut -c1-80) | files of night 2's content under nas/Datasec/x: $(/usr/bin/grep -r -l -F 'v1 file' "$T/nas/Datasec/x" 2>&1 | wc -l | tr -d ' ')"

say "== p3. swapped for a link to a COPY in another client's folder during chunk 2, and put back before chunk 3: is a planned file missing at the destination on a GOOD night?"
six p3
CONF_RSYNC="$(mk_stub sb 'if [ "$N" = 2 ]; then mv "$B" "$STUBDIR/taken/nb.real"; mkdir -p "$O/nb"; cp -Rp "$STUBDIR/taken/nb.real/." "$O/nb/"; ln -s "$O/nb" "$B"; fi; if [ "$N" = 3 ]; then mv "$B" "$STUBDIR/taken/the.link"; mv "$STUBDIR/taken/nb.real" "$B"; fi; exec "$REAL" "$@"')"; std_conf
RC=$(run "$(at 0 1 0)" r); say "    rc=$RC GOOD=$(good r) COMPLETE=$(completed) state=$(state last_attempt.status) | engine calls: $(cat "$T/stub/calls")"
say "    planned source files: $(find "$T/vol/WEDNESDAY" -type f | wc -l | tr -d ' ') ; at the destination now: $(find "$(CURG)/WEDNESDAY" -type f | wc -l | tr -d ' ') ; missing there: $(diff -r "$T/vol/WEDNESDAY" "$(CURG)/WEDNESDAY" 2>&1 | /usr/bin/grep -c -i 'only in') ; written under the other client's folder instead: $(find "$T/nas/Datasec/x/nb/current" -type f -newer "$T/stub/calls" 2>/dev/null | wc -l | tr -d ' ') (all files there: $(find "$T/nas/Datasec/x/nb/current" -type f | wc -l | tr -d ' '))"
say "    $(diff -r "$T/vol/WEDNESDAY" "$(CURG)/WEDNESDAY" 2>&1 | head -3 | sed "s|$T/||g" | tr '\n' '|')"

say "== d1. versions/<stamp>/<set>/sub is a link to outside, planted BEFORE the run; sub/b.txt changed (the ENGINE's --backup-dir meets the link)"
fixture d1; RC=$(run "$(at 0 1 0)" n0); echo "b changed, longer" > "$T/vol/WEDNESDAY/sub/b.txt"; O0="$(snapdir "$T/nas/Datasec/x")"
RC=$(runx "$(at 1 1 0)" r 'mkdir -p "$B/versions/$ST/WEDNESDAY" "$O/deep"; ln -s "$O/deep" "$B/versions/$ST/WEDNESDAY/sub"')
say "    rc=$RC GOOD=$(good r) | outside folder: $([ "$(snapdir "$T/nas/Datasec/x")" = "$O0" ] && echo UNCHANGED || echo CHANGED): $(outside) | versions/<stamp>/WEDNESDAY/sub is now: $(stat -f '%HT' "$(VERG)/$(cat "$T/o/r.stamp")/WEDNESDAY/sub" 2>&1) | the old b.txt is kept at: $(/usr/bin/grep -r -l -x -F 'b' "$T/nas" 2>&1 | sed "s|$T/nas/||" | tr '\n' ' ')"
say "    refusal or problem: $(line r REFUSED 1 200 | sed "s|$T/||g")$(line r '  - ' 1 200 | sed "s|$T/||g")"

say "== d2. the same link, and a TYPE CHANGE under it: sub/t was a folder (with a file) last night, is a file tonight (the TOOL's own os.rename meets the link)"
fixture d2; mkdir -p "$T/vol/WEDNESDAY/sub/t"; echo "inside t, night 1" > "$T/vol/WEDNESDAY/sub/t/keep.txt"; RC=$(run "$(at 0 1 0)" n0)
mv "$T/vol/WEDNESDAY/sub/t" "$T/held/t"; echo "t is a file now" > "$T/vol/WEDNESDAY/sub/t"; O0="$(snapdir "$T/nas/Datasec/x")"
RC=$(runx "$(at 1 1 0)" r 'mkdir -p "$B/versions/$ST/WEDNESDAY" "$O/deep"; ln -s "$O/deep" "$B/versions/$ST/WEDNESDAY/sub"')
say "    rc=$RC GOOD=$(good r) | outside folder: $([ "$(snapdir "$T/nas/Datasec/x")" = "$O0" ] && echo UNCHANGED || echo CHANGED): $(outside)"
say "    type-change line: $(line r 'TYPE CHANGE' 1 160) | refusal or problem: $(line r REFUSED 1 160 | sed "s|$T/||g")"
say "    last night's sub/t/keep.txt is now at: $(/usr/bin/grep -r -l -F 'inside t, night 1' "$T/nas" 2>&1 | sed "s|$T/nas/||" | tr '\n' ' ')"
say "  d2c. CONTROL: the same type change with no link planted"
fixture d2c; mkdir -p "$T/vol/WEDNESDAY/sub/t"; echo "inside t, night 1" > "$T/vol/WEDNESDAY/sub/t/keep.txt"; RC=$(run "$(at 0 1 0)" n0)
mv "$T/vol/WEDNESDAY/sub/t" "$T/held/t"; echo "t is a file now" > "$T/vol/WEDNESDAY/sub/t"
RC=$(runx "$(at 1 1 0)" r ':'); say "    rc=$RC GOOD=$(good r) | last night's sub/t/keep.txt is now at: $(/usr/bin/grep -r -l -F 'inside t, night 1' "$T/nas" 2>&1 | sed "s|$T/nas/||" | tr '\n' ' ')"

say "== i1. versions/<stamp> is a link to ../current (it stays INSIDE the seat's folder), planted before the run; a.txt changed"
fixture i1; RC=$(run "$(at 0 1 0)" n0); echo "a changed, longer" > "$T/vol/WEDNESDAY/a.txt"
RC=$(runx "$(at 1 1 0)" r 'ln -s ../current "$B/versions/$ST"')
say "    rc=$RC GOOD=$(good r) | refusal: $(line r REFUSED 1 160 | sed "s|$T/||g") | copies of last night's a.txt ('content of a') anywhere on the fake NAS: $(/usr/bin/grep -r -l -x -F 'content of a' "$T/nas" 2>&1 | wc -l | tr -d ' ') | 'previous copies kept' the run printed: $(line r 'previous copies kept' 1 400 | sed 's/.*previous copies kept: //;s/;.*//')"
say "  i1c. CONTROL without the link: copies of last night's a.txt kept: $(fixture i1c; RC=$(run "$(at 0 1 0)" n0); echo "a changed, longer" > "$T/vol/WEDNESDAY/a.txt"; RC=$(runx "$(at 1 1 0)" r ':'); /usr/bin/grep -r -l -x -F 'content of a' "$T/nas" 2>&1 | wc -l | tr -d ' ')"
date; uptime; df -h / | tail -1
