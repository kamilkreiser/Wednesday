#!/bin/bash
# usage: plan.sh <PL name> <grammar it should equal or -> : comparer base vs the PL copy on every corpus, grammar 'new' (headline + (vi)); then vs its own grammar
W="/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/tools/tmp/qae5/a9ce68"; B=/private/tmp/qae5-a9ce68; N=$1; G=$2; T=${N}_0609a3f
for c in c3 c2 c1 cb ce ce5 cf cq cg cw ci1 ci2; do
  [ -s $B/corp/$c.$T.out ] || { echo "$N $c MISSING"; continue; }
  python3 -B -I "$W/h/qae5_diff.py" "$W/h" $B/corp/$c.hex $B/corp/$c.base.out $B/corp/$c.$T.out new $N-$c 1 > $B/logs/pl_${N}_$c.json
  r=$(python3 -B -c "import json; d=json.load(open('$B/logs/pl_${N}_$c.json')); f=d['first']; print(d['differing'], 'headline', d['headline'], 'vi', d['ora_head'], '| first headline:', repr(f.get('headline',[{}])[0].get('text','')[:90]), f.get('headline',[{}])[0].get('headline',''), '| first vi:', repr(f.get('ora_head',[{}])[0].get('text','')[:90]))")
  if [ "$G" != "-" ]; then python3 -B -I "$W/h/qae5_diff.py" "$W/h" $B/corp/$c.hex $B/corp/$c.base.out $B/corp/$c.$T.out $G $N-$c-$G 1 > $B/logs/pl_${N}_${c}_$G.json; g=$(python3 -B -c "import json; print(json.load(open('$B/logs/pl_${N}_${c}_$G.json'))['ora_head'])"); else g=-; fi
  echo "$N $c differing $r | vs grammar $G: $g"
done
