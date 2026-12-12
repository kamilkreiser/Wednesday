#!/bin/bash
# point 4 and cell (M)'s light runs
Q=/private/tmp/qal-c2fcc7; L=$Q/logs
R='/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/2_Project_Files'
HD=4e6673a3e92e539b97cfbb142682ef680f11bb2f
PY="/opt/homebrew/bin/python3.12 -I -B"
date '+%F %T %Z'
echo "== point 4"
shasum -a 256 $Q/md/apps/desktop/Cargo.lock
STDOUT_TO=$L/md-locked.json bash $Q/helpers/run.sh metadata-locked $Q/md $Q/tmd -- metadata --manifest-path $Q/md/apps/desktop/Cargo.toml --locked --offline --format-version 1
shasum -a 256 $Q/md/apps/desktop/Cargo.lock
STDOUT_TO=$L/md-plain.json bash $Q/helpers/run.sh metadata-plain $Q/md $Q/tmd -- metadata --manifest-path $Q/md/apps/desktop/Cargo.toml --offline --format-version 1
shasum -a 256 $Q/md/apps/desktop/Cargo.lock
echo "-- comparer md / ref"; $PY $Q/helpers/treecmp.py $Q/md $Q/ref
echo "== comparer control: one byte of one file changed"
mkdir $Q/ctl; git -C "$R" archive $HD | tar -x -C $Q/ctl
$PY -c 'p="/private/tmp/qal-c2fcc7/ctl/README.md"; d=bytearray(open(p,"rb").read()); d[10]^=1; open(p,"wb").write(d)'
$PY $Q/helpers/treecmp.py $Q/ref $Q/ctl
echo "== mutants"
n=0
for k in M1 M2 M3 own1 own2; do
  n=$((n+1)); T=$Q/k$n; F=$T/apps/desktop/Cargo.lock
  echo "---- $k in k$n"
  mkdir $T; git -C "$R" archive $HD | tar -x -C $T
  echo "before the edit:"; $PY $Q/helpers/treecmp.py $Q/ref $T
  $PY $Q/helpers/apply.py $F $Q/mu/$k.old $Q/mu/$k.new; echo "apply rc $?"
  s1=$(shasum -a 256 $F); wc -c $F
  $PY $Q/helpers/apply.py $F $Q/mu/$k.old $Q/mu/$k.new; echo "second application rc $?"
  s2=$(shasum -a 256 $F); [ "$s1" = "$s2" ] && echo "unchanged by the second: $s1"
  echo "after the edit:"; $PY $Q/helpers/treecmp.py $Q/ref $T
  STDOUT_TO=/dev/null bash $Q/helpers/run.sh mutant-$k $T $Q/tk$n -- metadata --manifest-path $T/apps/desktop/Cargo.toml --locked --offline --format-version 1
  cat $L/mutant-$k.log
done
date '+%F %T %Z'
