#!/bin/bash
Q=/private/tmp/qan-190b740
for x in x1 x2 x3 x4 x5; do
  $Q/bin/lanet.sh $x aun_redact_table aun_flag_wrappers gate gate_r2 redaction ae_email ae2_email ae3_email ae4_email ae5_email
done
echo "END $(date '+%T')"
