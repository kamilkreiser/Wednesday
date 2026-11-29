#!/bin/bash
# R1 — the third checker's reproduction scripts, run from byte COPIES (scripts/r3_copies/; A3 from an adapted copy
# without its section h, the 70,000-file naming test, which is not in this round: raw/R3_my_adaptation_of_A3.diff),
# with the two environment variables his lib3.sh reads. First against the 4b engine, then against round 3's engine
# (the positive control: the attack must still reproduce there).
Q=/Volumes/DevMASTER/WEDNESDAY/2_Project_Files/qa-checks/nasbackup-r4b; S=/private/tmp/qa4nb
for eng in run r3; do
  for sc in r3_copies/A1_dest_overlap.sh r3_copies/A4_dest_escape_and_chunks.sh r3_copies/A7_secrets.sh r3_copies_adapted/A3_deleted_proof.sh r3_copies/A5_damage_lock_signals.sh; do
    n="$(basename "$sc" .sh)"; mkdir -p "$S/fx_r3_$eng"
    { echo "### $sc against engine '$eng' ($(shasum -a 256 < "$S/$eng/WEDNESDAY/2_Project_Files/nas-backup/nb_core.py" | cut -c1-16))"; df -h / | tail -1
      LANE_OVERRIDE="$S/$eng/WEDNESDAY/2_Project_Files/nas-backup" FXBASE="$S/fx_r3_$eng" bash "$Q/scripts/$sc"; echo "script exit: $?"; df -h / | tail -1; } > "$S/o/R1_${n}_on_${eng}.txt" 2>&1
  done
done
echo done; date
