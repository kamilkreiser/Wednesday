set -u
Q=/private/tmp/qa-pc-6eef74
df -h /private/tmp /Volumes/Laptop-DEV | tail -2 > $Q/logs/w.df
mkdir $Q/wctl && git -C $Q/gho archive c5aba93db422445af036387e7ad9a30c516a6482 | tar -x -C $Q/wctl
python3 -B - <<'PY'
p='/private/tmp/qa-pc-6eef74/wctl/crates/coagent-daemon/src/engine.rs'; s=open(p).read()
old='    async fn cmd_invite_code(&mut self, id: u64) -> Response {\n'; assert s.count(old)==1
open(p,'w').write(s.replace(old, old+'        let _: u32 = "x";\n'))
PY
diff -r $Q/h $Q/wctl > $Q/logs/w_ctl_diff.txt
W() { tree=$1; tgt=$2; log=$3; shift 3; t0=$(date +%s)
  env COAGENT_TOOLS=$Q/tools TMPDIR=$Q/tools/tmp CARGO_TARGET_DIR=$tgt XWIN_CACHE_DIR=/Volumes/Laptop-DEV/coagent-xwin-cache PATH="$Q/tools/xwin-kit/bin:$PATH" \
    python3 -B -c 'import subprocess,sys; sys.exit(subprocess.run(["bash","-c",". scripts/env.sh && export PATH=\"'$Q'/tools/xwin-kit/bin:$PATH\" && exec cargo \"$@\"","w"]+sys.argv[2:],cwd=sys.argv[1]).returncode)' $tree "$@" > $Q/logs/$log.log 2>&1
  echo "$log exit=$? seconds=$(( $(date +%s)-t0 ))"; }
W $Q/h $Q/twin w1_daemon xwin check -v --locked --target x86_64-pc-windows-msvc -p coagent-daemon --lib --bins --test win_rules --test win_datadir --test win_guest --test pc_code_win
W $Q/h $Q/twin w2_relay xwin check -v --locked --target x86_64-pc-windows-msvc -p coagent-relay --lib --test learn_pin
W $Q/wctl $Q/twinctl w1_control xwin check --locked --target x86_64-pc-windows-msvc -p coagent-daemon --lib --bins --test win_rules --test win_datadir --test win_guest --test pc_code_win
echo W_DONE
