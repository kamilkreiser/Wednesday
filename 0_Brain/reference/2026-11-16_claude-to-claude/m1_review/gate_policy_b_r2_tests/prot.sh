#!/bin/bash
W=/private/tmp/claude-501/qpb2; R="git -C $W/repo"
grep -o '`[a-z0-9_/]*\.rs`[^|]*| `[0-9a-f]\{64\}`' $W/logs/prot_table.txt | sed 's/`//g; s/ (protected)//; s/|//' | while read f h; do
  for s in 5cab5e42df6cb3db05f3d38c7ba973beafd044b2 cd7b6fdd1a4b2de5937795b052a68d793146eb6d 8051c844fdd9c2df5838b3da83dda1e783d93410; do
    g=$($R show "$s:crates/coagent-policy/tests/$f" | shasum -a 256 | cut -c1-64); [ "$g" = "$h" ] && r=EQ || r=DIFF; printf '%s %s %s\n' "$f" "${s:0:7}" "$r"
  done
done
