#!/bin/bash
W="/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/tools/tmp/qae5/a9ce68"; B=/private/tmp/qae5-a9ce68
for c in ${CORPORA:-c3 c2 c1 cb ce ce5 cf cq cg cw ci1 ci2}; do
  python3 -B -I "$W/h/qae5_diff.py" "$W/h" $B/corp/$c.hex $B/corp/$c.base.out $B/corp/$c.head.out new $c 3 > $B/logs/diff_$c.json || echo "FAIL $c"
  python3 -B -c "import json; d=json.load(open('$B/logs/diff_$c.json')); d.pop('first'); print(json.dumps(d))"
done
