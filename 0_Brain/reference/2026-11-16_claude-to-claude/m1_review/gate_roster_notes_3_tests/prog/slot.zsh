# slot <step>: floors, then two 1-minute reads 20 s apart below 8; else wait 5 min. Writes STATUS.
slot() {
  while true; do
    local d=$(df -g /private/tmp /Volumes/Laptop-DEV | tail -n 2)
    local a=$(print -r -- "$d" | sed -n 1p | awk '{print $4}') b=$(print -r -- "$d" | sed -n 2p | awk '{print $4}')
    if (( a < 8 || b <= 5 )); then st "STOP Q-DISK before $1: $d"; return 9; fi
    local l1=$(sysctl -n vm.loadavg | awk '{print $2}'); sleep 20; local l2=$(sysctl -n vm.loadavg | awk '{print $2}')
    if (( l1 < 8 && l2 < 8 )); then st "SLOT $1: load $l1 then $l2 (20 s apart); df avail /private/tmp $a, Laptop-DEV $b: start"; return 0; fi
    st "WAIT $1: load $l1 then $l2; df $a / $b; waiting 5 minutes"; sleep 300
  done
}
# cg <step> <tree> <target> <cargo subcommand> <args string (may hold -- test args)>
cg() {
  local step=$1 tree=$2 tgt=$3 sub=$4 rest=$5
  { date '+%F %T %Z'; print -r -- "tree $tree target $tgt: cargo $sub --manifest-path $tree/Cargo.toml $rest (red: ${RED:-none})"
    if [ -n "$RED" ]; then export COAGENT_RED_ROSTER=$RED; fi
    COAGENT_TOOLS=/private/tmp/r3qa/tl CARGO_NET_OFFLINE=true RUSTUP_TOOLCHAIN=1.100.0 HOME=/private/tmp/r3qa/home TMPDIR=/private/tmp/r3qa/tmpd CARGO_TARGET_DIR=$tgt bash -c ". $tree/scripts/env.sh && command -v cargo && rustc -V && cargo $sub --manifest-path $tree/Cargo.toml $rest"
    echo "exit=$?"; date '+%F %T %Z'; } > $Q/logs/$step.log 2>&1
  unset COAGENT_RED_ROSTER
  local ex=$(/usr/bin/grep '^exit=' $Q/logs/$step.log | tail -n 1)
  st "RAN $step: $ex, start $(sed -n 1p $Q/logs/$step.log), end $(tail -n 1 $Q/logs/$step.log)"
  local left=$(pgrep -fl '/private/tmp/r3q[a]/' | /usr/bin/grep -v -e 'prog/' -e 'zsh -c' -e 'shell-snapshots' | cut -c1-200 )
  [ -n "$left" ] && st "pgrep after $step: $left"
}
