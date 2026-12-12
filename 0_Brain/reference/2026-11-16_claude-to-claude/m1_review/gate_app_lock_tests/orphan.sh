#!/bin/bash
# The orphan-entry mutants (M3, own1): what does the extra entry change?
Q=/private/tmp/qal-c2fcc7; L=$Q/logs
R='/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/2_Project_Files'
HD=4e6673a3e92e539b97cfbb142682ef680f11bb2f
PY="/opt/homebrew/bin/python3.12 -I -B"
date '+%F %T %Z'
for p in "M3 k3p" "own1 k4p"; do
  k=${p% *}; T=$Q/${p#* }
  echo "---- $k in $T"
  mkdir $T; git -C "$R" archive $HD | tar -x -C $T
  $PY $Q/helpers/apply.py $T/apps/desktop/Cargo.lock $Q/mu/$k.old $Q/mu/$k.new
  STDOUT_TO=$L/orphan-$k-locked.json bash $Q/helpers/run.sh orphan-$k-locked $T $Q/tmd -- metadata --manifest-path $T/apps/desktop/Cargo.toml --locked --offline --format-version 1
  tail -2 $L/orphan-$k-locked.log
  echo "lock after --locked:"; shasum -a 256 $T/apps/desktop/Cargo.lock
  $PY - "$T" "$L/orphan-$k-locked.json" <<< '
import sys, json
T, j = sys.argv[1:3]
a = open("/private/tmp/qal-c2fcc7/logs/md-locked.json", "rb").read()
b = open(j, "rb").read().replace(T.encode() + b"/", b"/private/tmp/qal-c2fcc7/md/")
print("metadata equal to HD tree metadata after the folder is put back:", a == b, len(a), len(b))
print("packages", len(json.loads(a)["packages"]), "nodes", len(json.loads(a)["resolve"]["nodes"]))
print("control, one byte changed:", a == b[:-2] + b"x" + b[-1:])
'
  STDOUT_TO=/dev/null bash $Q/helpers/run.sh orphan-$k-plain $T $Q/tmd -- metadata --manifest-path $T/apps/desktop/Cargo.toml --offline --format-version 1
  cat $L/orphan-$k-plain.log
  echo "lock after the plain run:"; shasum -a 256 $T/apps/desktop/Cargo.lock
done
date '+%F %T %Z'
