#!/bin/bash
# B5 — point 5. Finding 6: my own shapes of "a file that still exists is counted deleted" (the third checker's a
# and c are in R1). Finding 10: the HOLD is tested before the conf is read; a held --run refused for ANY reason
# never starts the three-day clock.
. "$(dirname "$0")/lib4.sh"; date; uptime; df -h / | tail -1
t() { CONF_RSYNC="$(mk_stub "$1" "$2")"; std_conf; RC=$(run "$(at 0 1 0)" r)
  say "  $1: rc=$RC GOOD=$(good r) | counted deleted: $(line r 'DELETED at the source during' 1 60 | sed 's/.*during the run: //') | first NOT DELIVERED: $(line r '  NOT DELIVERED:' 1 130)"; }
deep() { fixture "$1"; mkdir -p "$T/vol/WEDNESDAY/p/q"; echo "deep" > "$T/vol/WEDNESDAY/p/q/c.txt"; }
say "== finding 6: files that still exist (each stub acts during the first engine call)"
deep g1; t grandparent_replaced 'if [ "$N" = 1 ]; then mv "$V/p" "$V/p.old"; mkdir -p "$V/p/q"; fi; "$REAL" "$@"; exit $?'
say "     still exists at: $(find "$T/vol" -name c.txt | sed "s|$T/||" | tr '\n' ' ')"
deep g2; t parent_moved_and_linked_back 'if [ "$N" = 1 ]; then mv "$V/p/q" "$V/p/q.real"; ln -s q.real "$V/p/q"; fi; "$REAL" "$@"; exit $?'
deep g3; t parent_replaced_file_recreated 'if [ "$N" = 1 ]; then mv "$V/p/q" "$V/p/q.old"; mkdir "$V/p/q"; echo "another file, same name" > "$V/p/q/c.txt"; fi; "$REAL" "$@"; exit $?'
deep g4; t parent_replaced_by_a_file 'if [ "$N" = 1 ]; then mv "$V/p/q" "$V/p/q.old"; echo "now a file" > "$V/p/q"; fi; "$REAL" "$@"; exit $?'
deep g5; t root_replaced 'if [ "$N" = 1 ]; then mv "$V" "$V.old"; mkdir -p "$V"; fi; "$REAL" "$@"; exit $?'
deep g6; t file_moved_to_a_sibling_folder 'if [ "$N" = 1 ]; then mkdir -p "$V/p/r"; mv "$V/p/q/c.txt" "$V/p/r/c.txt"; fi; "$REAL" "$@"; exit $?'
say "     (g6 is a move inside the set: the planned path is gone and its folder is the same folder: a deletion by the rule, named; the file's new place is not in tonight's plan)"
deep g7; t renamed_NFD 'if [ "$N" = 1 ]; then mv "$V/p/q/c.txt" "$V/p/q/tmp"; '"$PY"' -c "import os,sys,unicodedata; os.rename(sys.argv[1]+\"/p/q/tmp\", sys.argv[1]+\"/p/q/\"+unicodedata.normalize(\"NFD\",\"\\u00e7.txt\"))" "$V"; fi; "$REAL" "$@"; exit $?'
say "== CONTROLS: a real deletion is let go and named; six real deletions fail the night (limit 5)"
deep c1; t really_deleted 'if [ "$N" = 1 ]; then mv "$V/p/q/c.txt" "$STUBDIR/taken/"; fi; "$REAL" "$@"; exit $?'
say "     named: $(line r '  DELETED AT SOURCE:' 1 80)"
deep c2; for i in 1 2 3 4 5 6; do echo "d$i" > "$T/vol/WEDNESDAY/p/q/d$i.txt"; done; t six_deleted 'if [ "$N" = 1 ]; then for i in 1 2 3 4 5 6; do mv "$V/p/q/d$i.txt" "$STUBDIR/taken/"; done; fi; "$REAL" "$@"; exit $?'

say "== finding 10: under the HOLD every --run is 'held' (exit 3), whatever else is wrong, and the clock does not start"
h() { # label, then the breakage is already in place
  nb --run --now "$(at 0 2 0)" > "$T/o/h.txt" 2>&1; RC=$?
  say "  $1: rc=$RC recorded=$(state last_attempt.status) first_attempt_at=$(state first_attempt_at) held_seen=$(state held_seen) | fake NAS files: $(find "$T/nas" -type f | wc -l | tr -d ' ') (1 = the fixture's outside file) | traceback lines: $(/usr/bin/grep -c -F Traceback "$T/o/h.txt")"; }
lift() { CONF_STATUS=""; std_conf; mv -n "$T/lane/HOLD_wednesday" "$T/lane/HOLD_wednesday.lifted"; watch --check --now "$(at 4 9 0)" > "$T/o/w.txt" 2>&1; say "      hold lifted four days later, first check: rc=$? $(head -1 "$T/o/w.txt" | cut -c1-140)"; }
fixture h1; echo held > "$T/lane/HOLD_wednesday"; CONF_STATUS=unconfirmed; std_conf; h "unconfirmed conf"; lift
fixture h2; echo held > "$T/lane/HOLD_wednesday"; mv "$T/lane/seats/wednesday.conf" "$T/held/"; h "no conf file at all"; lift
fixture h3; echo held > "$T/lane/HOLD_wednesday"; printf 'garbage\n' > "$T/lane/seats/wednesday.conf"; h "a conf that is not a conf"; lift
fixture h4; echo held > "$T/lane/HOLD_wednesday"; std_conf "set=General|WEDNESDAY/docs|$T/vol/WEDNESDAY/sub"; h "a conf with nested destinations"; lift
fixture h5; echo held > "$T/lane/HOLD_wednesday"; : > "$T/mount.txt"; h "the NAS not mounted"; write_mounts; lift
fixture h6; echo held > "$T/lane/HOLD_wednesday"; mkdir -p "$T/lane/state/wednesday.lock.d"; h "a stale lock in place"; mv "$T/lane/state/wednesday.lock.d" "$T/held/"; lift
fixture h7; echo held > "$T/lane/HOLD_wednesday"; nb --run --out-of-sequence x --now "$(at 0 2 0)" > "$T/o/h.txt" 2>&1; say "  a too-short --out-of-sequence id: rc=$? recorded=$(state last_attempt.status) first_attempt_at=$(state first_attempt_at)"; lift
fixture h8; echo held > "$T/lane/HOLD_wednesday"; mkdir -p "$T/lane/state"; echo '{"seat": "wednesday", "last_good": 7}' > "$T/lane/state/wednesday.json"; h "a DAMAGED state file"; say "      damage notice lines: $(wc -l < "$T/lane/state/DAMAGE_NOTICE_wednesday.jsonl" | tr -d ' ')"; lift
fixture h9; echo held > "$T/lane/HOLD_wednesday"; h "ten held runs in a row (this is the first)"; for i in 1 2 3 4 5 6 7 8 9; do nb --run --now "$(at 0 2 $i)" > "$T/o/h.txt" 2>&1; done; say "      after ten: recorded=$(state last_attempt.status) first_attempt_at=$(state first_attempt_at)"; lift
say "  NEIGHBOUR, no hold, unconfirmed conf (must be exit 2, recorded refused, clock started):"
fixture h0; CONF_STATUS=unconfirmed; std_conf; h "no hold"
say "== finding 10, edges outside its letter (not a --run): the WATCH meets a damaged state file under the hold"
fixture h10; echo held > "$T/lane/HOLD_wednesday"; mkdir -p "$T/lane/state"; echo '{"seat": "wednesday", "last_good": 7}' > "$T/lane/state/wednesday.json"
watch --check --now "$(at 0 2 0)" > "$T/o/w0.txt" 2>&1; say "  watch under the hold: rc=$? first_attempt_at=$(state first_attempt_at) held_seen=$(state held_seen)"; lift
say "  a HOLD file that is a dangling symlink (os.path.exists follows links):"
fixture h11; ln -s "$T/nowhere" "$T/lane/HOLD_wednesday"; say "    rc=$(run "$(at 0 1 0)" r) GOOD=$(good r) (3 would be held)"
date; uptime; df -h / | tail -1
