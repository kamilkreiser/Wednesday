#!/bin/bash
set -u
out="test result: FAILED. 0 passed
$(head -c 2000000 /dev/zero | tr '\0' 'x' | fold -w 100)"
old=0; new=0
for i in $(seq 1 20); do
  if printf '%s\n' "$out" | grep -q 'test result: FAILED'; then old=$((old+1)); fi
  if grep -q 'test result: FAILED' <<<"$out"; then new=$((new+1)); fi
done
echo "out bytes ${#out}; old form (printf|grep -q) judged FAILED in $old/20; new form (here-string) $new/20"
# RED MISSING branch residual pipe (printf | grep -E | head -5): not a judgement
r=$(printf '%s\n' "$out" | grep -E 'x' | head -5 | wc -l); echo "residual pipe prints $r lines (exit status not used for judgement)"
# control: a small out
out2="test result: FAILED"; printf '%s\n' "$out2" | grep -q 'test result: FAILED' && echo "control small: old form OK"
