#!/bin/bash
# cell (M) named files, then probes of the copies that carry the harness and (RD)
P=/private/tmp/qn2/prog
for m in x1 x2p x4 x5 x8 yc ya ys y1 y3; do bash $P/run1.sh "(M) $m" /private/tmp/qn2/mut_$m.log bash $P/mut.sh $m; done
echo done
