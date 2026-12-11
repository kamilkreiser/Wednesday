#!/bin/bash
Q=/private/tmp/qan-190b740
echo "START $(date '+%T')"
$Q/bin/sdbuild.sh sdb sdh pls1 x6 x7 x8 x9 x10
for x in x6 x7 x8 x9 x10 pls1; do
  $Q/bin/lanet.sh $x aun_chain aun_fork gate_r5 fix_notes_pinned a5_all_or_nothing receive fix_r5m2_roster_check_first
done
echo "END $(date '+%T')"
