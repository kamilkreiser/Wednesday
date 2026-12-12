#!/bin/bash
# (G) step 1: the one ls-remote left, then the read verbs of g.py
R='/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/2_Project_Files'
date
git -C "$R" ls-remote origin refs/heads/main refs/heads/audit-notes > /private/tmp/qn2/g_refs.txt; echo "rc $?"
date
cat /private/tmp/qn2/g_refs.txt
MG=$(sed -n 's#\trefs/heads/main$##p' /private/tmp/qn2/g_refs.txt)
/usr/bin/python3 -B /private/tmp/qn2/prog/g.py "$MG"
