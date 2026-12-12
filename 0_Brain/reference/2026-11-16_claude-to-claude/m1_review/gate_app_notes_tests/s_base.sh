# base.sh <pid to wait for>: after that run has ended, two load reads, then (T1) at M and the -v clippy; each step noted in STATUS
Q=/private/tmp/qapn-6c2db79
while kill -0 "$1" 2>/dev/null; do /bin/sleep 2; done
R=$(bash $Q/s/gated.sh)
/usr/bin/python3 -B $Q/s/st.py -l "(T1) at M begins: $R; heavy_runs.sh printed $(bash /Volumes/Laptop-DEV/FRIDAY/2_Project_Files/fleet/heavy_runs.sh | tr '\n' ' '); free GiB $(df -g /private/tmp /Volumes/Laptop-DEV | awk 'NR>1{printf $4" "}'); targets Q/tb, Q/tbr, scratch Q/ib"
bash $Q/s/loop.sh $$ & L=$!
echo "loop pid $L"
bash $Q/s/t1.sh b b
RUSTUP_TOOLCHAIN=1.100.0 bash $Q/s/frame.sh $Q/b $Q/tb $Q/tbr $Q/tbr/debug $Q/ib clippyv > $Q/t1_b_5clippyv.log 2>&1
kill $L
/usr/bin/python3 -B $Q/s/st.py -l "(T1) at M ended"
pgrep -fl '/private/tmp/qapn-6c2db7[9]' | cut -c1-200
date
