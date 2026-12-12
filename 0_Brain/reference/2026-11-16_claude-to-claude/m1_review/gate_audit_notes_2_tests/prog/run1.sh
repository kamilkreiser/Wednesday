#!/bin/bash
# one heavy run: slot rule, start and end in STATUS, leftovers. run1.sh <label> <log> <command...>
S='/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/5_Project_History/STATUS_QA_AUDIT_NOTES_2.md'
l=$1; g=$2; shift 2
bash /private/tmp/qn2/prog/slot.sh "$l" > /dev/null || exit 9
echo "- $l: start $(date +%T)" >> "$S"
RUSTUP_TOOLCHAIN=1.100.0 bash -c '"$@"' _ "$@" > "$g" 2>&1
echo "- $l: end $(date +%T), log ${g##*/}; leftovers: $(pgrep -fl '/private/tmp/qn[2]/' | grep -v -e '/prog/' -e 'zsh -c' | wc -l | tr -d ' ')" >> "$S"
