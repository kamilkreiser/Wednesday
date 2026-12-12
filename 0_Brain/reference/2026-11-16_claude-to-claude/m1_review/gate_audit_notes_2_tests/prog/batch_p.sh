#!/bin/bash
# probes: the survivors' copies (debug), then (RD) rh, rn, pl1 and yq (release)
P=/private/tmp/qn2/prog; L=/private/tmp/qn2
for m in ${1:-rn rh pl1}; do bash $P/run1.sh "(RD) $m" $L/rd_$m.log bash $P/probe.sh $m release; done
for m in ${2:-yc ya ys y1 y3 yq}; do bash $P/run1.sh "(M) probe $m" $L/rd_$m.log bash $P/probe.sh $m debug; done
echo done
