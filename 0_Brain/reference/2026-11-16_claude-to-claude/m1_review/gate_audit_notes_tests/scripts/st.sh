#!/bin/bash
# usage: st.sh "<new last line>"  ; body text on stdin appended before it
S='/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/5_Project_History/STATUS_QA_AUDIT_NOTES.md'
last=$(tail -n 1 "$S")
case "$last" in "IN PROGRESS: "*) /usr/bin/sed -i '' '$d' "$S";; esac
cat >> "$S"
printf '%s\n' "$1" >> "$S"
