#!/bin/bash
# probe each head mutant tree on cg, cw, cq (its own target dir, warm from B)
Q=/private/tmp/claude-501/qae4r2
for d in $Q/plh/*; do n=$(basename $d)
  for c in cg cw cq; do bash $Q/hx/probe.sh plh/$n tm_plh_$n $c h_$n > $Q/logs/plprobe_${n}_$c.log 2>&1; done
done
echo DONE $(date +%T)
