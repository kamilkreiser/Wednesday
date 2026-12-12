# (T1): the README block at N3, each step its own log.
CG="bash /private/tmp/qa2n/prog/cg.sh"
M=apps/desktop/Cargo.toml
$CG t1_1build h th build $M --locked --offline
$CG t1_2fmt h th fmt $M --all --check
$CG t1_3clippy h th clippy $M --all-targets --locked --offline -- -D warnings
$CG t1_4root h thr build Cargo.toml --locked --offline -p coagent-daemon -p coagent-cli --bins
BIN_DIR_T=thr SCR_T=it $CG t1_5suite h th test $M --locked --offline -- --test-threads=1
BIN_DIR_T=thr SCR_T=it $CG t1_6list h th test $M --locked --offline -- --list
date '+%F %T %Z' > /private/tmp/qa2n/logs/t1_done.txt
