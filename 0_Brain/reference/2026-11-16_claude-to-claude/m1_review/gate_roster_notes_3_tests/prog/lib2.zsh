# second seat's queue library (ADDENDUM-1): the slot rule, the run form, the leftover check by pid
. /private/tmp/r3qa/prog/env.zsh
load1() { uptime | /usr/bin/sed -E 's/.*load averages?: ([0-9.]+).*/\1/'; }
avail() { df -g "$1" | tail -n 1 | /usr/bin/sed -E 's/^[^ ]+ +[0-9]+ +[0-9]+ +([0-9]+) .*/\1/'; }
slot() {
  while true; do
    local a=$(avail /private/tmp) b=$(avail /Volumes/Laptop-DEV)
    if (( a < 8 || b <= 5 )); then st "floor met before $1: /private/tmp $a, /Volumes/Laptop-DEV $b"; print -r -- "STOP Q-DISK" >> "$S"; return 9; fi
    local l1=$(load1); sleep 20; local l2=$(load1)
    if (( l1 < 8 && l2 < 8 )); then st "SLOT $1: load $l1 then $l2 (20 s apart); df avail /private/tmp $a, Laptop-DEV $b: start"; return 0; fi
    st "WAIT $1: load $l1 then $l2; df $a / $b; waiting 5 minutes"; sleep 300
  done
}
left() { # leftovers of Q but my queue programs and my own command shells
  local p o; for p in $(pgrep -f '/private/tmp/r3q[a]/'); do o=$(/bin/ps -o command= -p $p | head -n 1 | cut -c1-220); [[ -z "$o" || "$o" == *prog/queue4.zsh* || "$o" == *shell-snapshots* ]] || st "LEFTOVER after $1: pid $p $o"; done; }
cg() { # cg <step> <tree> <target> <subcommand> <args>; RED=<control> for a by-hand row
  local step=$1 tree=$2 tgt=$3 sub=$4 rest=$5
  { date '+%F %T %Z'; print -r -- "tree $tree target $tgt: cargo $sub --manifest-path $tree/Cargo.toml $rest (red: ${RED:-none})"
    ( [ -n "$RED" ] && export COAGENT_RED_ROSTER=$RED
    COAGENT_TOOLS=/private/tmp/r3qa/tl CARGO_NET_OFFLINE=true RUSTUP_TOOLCHAIN=1.100.0 HOME=/private/tmp/r3qa/home TMPDIR=/private/tmp/r3qa/tmpd CARGO_TARGET_DIR=$tgt bash -c ". $tree/scripts/env.sh && command -v cargo && rustc -V && cargo $sub --manifest-path $tree/Cargo.toml $rest" )
    echo "exit=$?"; date '+%F %T %Z'; } > $Q/logs/$step.log 2>&1
  st "RAN $step: $(/usr/bin/grep '^exit=' $Q/logs/$step.log | tail -n 1), start $(head -n 1 $Q/logs/$step.log), end $(tail -n 1 $Q/logs/$step.log)"; left $step
}
