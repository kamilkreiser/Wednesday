#!/bin/bash
# usage: mutsum.sh <name> <rev7> : the suite's failures (tparse) and, for the head copies, the headline search of the mutant AGAINST THE HEAD on ci1, ci2, cr
W="/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/tools/tmp/qae5/a9ce68"; B=/private/tmp/qae5-a9ce68; N=$1; R=$2
echo "######## $N @ $R  $(cat $B/logs/pl/${N}_$R.head.txt | tr '\n' ' ' | cut -c1-300)"
[ -e $B/logs/pl/${N}_$R.diff ] && sed 's/^/   diff: /' $B/logs/pl/${N}_$R.diff | head -8
[ -e $B/logs/pl/${N}_$R.tests.log ] && python3 -B -I "$W/h/tparse.py" $B/logs/pl/${N}_$R.tests.log | cut -c1-300
for c in ci1 ci2 cr; do
  [ -s $B/corp/$c.${N}_$R.out ] || continue
  python3 -B -I "$W/h/qae5_diff.py" "$W/h" $B/corp/$c.hex $B/corp/$c.head.out $B/corp/$c.${N}_$R.out new $N-vs-head-$c 1 > $B/logs/mut_${N}_$c.json
  python3 -B -c "import json; d=json.load(open('$B/logs/mut_${N}_$c.json')); f=d['first']; print('   vs HEAD on $c: inputs', d['inputs'], 'differing', d['differing'], 'shows a byte the head masks:', d['headline'], '| first:', repr(f.get('headline',[{}])[0].get('text','')[:100]), '| (vi) vs new grammar:', d['ora_head'])"
done
