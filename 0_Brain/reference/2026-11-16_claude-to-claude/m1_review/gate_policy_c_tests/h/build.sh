#!/bin/bash
# QA-POLICY-C: build (no run) test targets of a tree into its own target dir. usage: build.sh <tree> <target dir> <release|debug> <targets...>
W="/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/tools/tmp/qpc/81eead"; B=/private/tmp/qpc-81eead
T=$1; TG=$2; PROF=$3; shift 3
R=""; [ "$PROF" = release ] && R="--release"
SEL=""; for x in "$@"; do if [ "$x" = lib ]; then SEL="$SEL --lib"; else SEL="$SEL --test $x"; fi; done
echo "build $T -> $TG $PROF [$*] heavy $(bash /Volumes/Laptop-DEV/FRIDAY/2_Project_Files/fleet/heavy_runs.sh) start $(date '+%F %T')"
df -h /private/tmp /Volumes/Laptop-DEV | tail -2
python3 -B "$W/h/run.py" $B/trees/$T $TG $B/tt/$T $B/logs/redlog_$T.log cargo test -p coagent-policy --locked --offline $R $SEL --no-run 2>&1 | grep -E "RUN |Compiling coagent-policy|Executable|^error|^warning: unused|Finished" | head -40
echo "rc ${PIPESTATUS[0]} end $(date '+%F %T')"
