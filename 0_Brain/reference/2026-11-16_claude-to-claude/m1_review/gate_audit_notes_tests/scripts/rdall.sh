#!/bin/bash
Q=/private/tmp/qan-190b740
echo "START $(date '+%T')"
$Q/bin/rd.sh rdb b $Q/rd/in_101.hex $Q/rd/probes.hex $Q/rd/chars.hex
$Q/bin/rd.sh rdh h $Q/rd/in_101.hex $Q/rd/probes.hex $Q/rd/chars.hex
for p in pl1 pl2 pl3 pl4 x1 x2 x3 x4 x5; do
  $Q/bin/rd.sh $p $p $Q/rd/in_101.hex
  $Q/bin/lanet.sh $p aun_redact_table aun_flag_wrappers
done
echo "END $(date '+%T')"
