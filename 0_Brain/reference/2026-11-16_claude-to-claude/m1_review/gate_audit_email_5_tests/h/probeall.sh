#!/bin/bash
# usage: probeall.sh <copy> <target> <tag> <corpus...>
W="/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/tools/tmp/qae5/a9ce68"; B=/private/tmp/qae5-a9ce68
C=$1; T=$2; G=$3; shift 3
for c in "$@"; do bash "$W/h/probe.sh" $C $T $c $G > $B/logs/probe_${c}_$G.log 2>&1; echo "$c $G $(grep -E 'QAE probe|^exit=' $B/logs/probe_${c}_$G.log | tr '\n' ' ')"; done
