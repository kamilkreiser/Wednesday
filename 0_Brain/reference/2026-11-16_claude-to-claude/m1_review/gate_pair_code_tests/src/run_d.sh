set -u
Q=/private/tmp/qa-pc-6eef74; SEED=482951753
df -h /private/tmp /Volumes/Laptop-DEV | tail -2 > $Q/logs/d.df
python3 -B $Q/src/cg.py $Q/pl3 $Q/tpl3 pl3_release -- build --release --workspace --bins --locked
mkdir -p $Q/d/r
for spec in "base $Q/trb/release" "base2 $Q/trb/release" "head $Q/trh/release" "pl3 $Q/tpl3/release"; do
  set -- $spec; t0=$(date +%s)
  mkdir -p $Q/d/copy_$1 && cp $Q/d/harness.py $Q/d/compare.py $Q/d/copy_$1/ && cmp $Q/d/harness.py $Q/d/copy_$1/harness.py && cmp $Q/d/compare.py $Q/d/copy_$1/compare.py
  python3 -B $Q/d/copy_$1/harness.py $2 $Q/d/r/$1 $Q/d/r/$1.json $SEED > $Q/logs/d_$1.log 2>&1
  echo "run $1 exit=$? seconds=$(( $(date +%s)-t0 ))"
done
echo D_DONE
