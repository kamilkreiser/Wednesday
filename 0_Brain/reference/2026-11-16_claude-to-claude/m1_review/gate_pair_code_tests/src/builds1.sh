set -u
for spec in "h th build_h_debug" "b tb build_b_debug" "h trh build_h_release --release" "b trb build_b_release --release"; do
  set -- $spec
  df -h /private/tmp /Volumes/Laptop-DEV | tail -2 >> /private/tmp/qa-pc-6eef74/logs/builds1.df
  python3 -B /private/tmp/qa-pc-6eef74/src/cg.py /private/tmp/qa-pc-6eef74/$1 /private/tmp/qa-pc-6eef74/$2 $3 -- build ${4:-} --workspace --bins --locked
done
echo ALLDONE
