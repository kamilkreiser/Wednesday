#!/bin/bash
# B2c — the hard link at a stamped name, WITHOUT knowing the tool's pid: before the run, one hard link to the outside
# file is planted for EVERY pid from 1 to 99,999 for the one second the run starts in (test mode fixes that second
# with --now; a real nightly run starts within a few seconds of its fire time). Then the tool is started in the
# ordinary way (no exec trick, nothing acts during the run). Bounded: 99,999 directory entries, 0 data bytes.
# Then the same single plant (runx) on round 4's and round 3's engines: was this there before this round?
. "$(dirname "$0")/lib4.sh"; date; uptime; df -h / | tail -1
say "== w1. 99,999 hard links runs/RUN_<second>_<pid>_STARTED.txt -> the outside file, planted before an ordinary first run"
fixture wide; mkdir -p "$(NBG)/runs"; NOW="$(at 0 1 0)"; SEC="$(date -r "$NOW" +%Y-%m-%d_%H%M%S)"
"$PY" -c 'import os,sys
v, d, sec = sys.argv[1], sys.argv[2], sys.argv[3]
for pid in range(1, 100000): os.link(v, "%s/RUN_%s_%d_STARTED.txt" % (d, sec, pid))
print("    planted: %d names ; link count of the outside file now: %d" % (len(os.listdir(d)), os.stat(v).st_nlink))' "$T/nas/Datasec/x/victim.txt" "$(NBG)/runs" "$SEC"
RC=$(run "$NOW" r); say "    rc=$RC GOOD=$(good r) | the outside file victim.txt now holds: '$(head -c 70 "$T/nas/Datasec/x/victim.txt" | tr '\n' ' ')'"
say "    the tool's pid was $(sed -n 's/.*(pid \([0-9]*\)).*/\1/p' "$T/nas/Datasec/x/victim.txt" | head -1) (never given to the planter)"
say "== w2. the single plant at the manifest's name (as B2 section 2), per engine"
for eng in run r4 r3; do
  LANE="$S/$eng/WEDNESDAY/2_Project_Files/nas-backup"; fixture "eng_$eng"; RC=$(run "$(at 0 1 0)" n0); echo "a changed, longer" > "$T/vol/WEDNESDAY/a.txt"
  RC=$(runx "$(at 1 1 0)" r 'ln "$O/victim.txt" "$B/manifests/${ST}_manifest.json"')
  say "    engine $eng ($(shasum -a 256 < "$LANE/nb_core.py" | cut -c1-8)): rc=$RC GOOD=$(good r) | victim.txt now starts: '$(head -c 30 "$T/nas/Datasec/x/victim.txt" | tr '\n' ' ')'"
done
date; uptime; df -h / | tail -1
