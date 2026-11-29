#!/bin/bash
# Z9 — AFTER the check: sha256 of every file of the lane and of the three earlier checkers' folders, and the
# top-level listing of the two NAS mounts, compared with the lists taken at 13:36 before any test ran
# (scripts/Z0_hashes.sh before). Then: no process of this checker left under its scratch, no git change of mine.
Q=/Volumes/DevMASTER/WEDNESDAY/2_Project_Files/qa-checks/nasbackup-r4b
bash "$Q/scripts/Z0_hashes.sh" after
echo "lane: $(wc -l < $Q/raw/00_hash_lane_before.txt | tr -d ' ') files before, $(wc -l < $Q/raw/99_hash_lane_after.txt | tr -d ' ') after; differing lines:"; diff $Q/raw/00_hash_lane_before.txt $Q/raw/99_hash_lane_after.txt; echo "  diff rc=$?"
echo "earlier checkers' folders: $(wc -l < $Q/raw/00_hash_checkers_before.txt | tr -d ' ') files before, $(wc -l < $Q/raw/99_hash_checkers_after.txt | tr -d ' ') after; differing lines:"; diff $Q/raw/00_hash_checkers_before.txt $Q/raw/99_hash_checkers_after.txt; echo "  diff rc=$?"
echo "NAS top-level listings ($(wc -l < $Q/raw/00_nas_toplevel_before.txt | tr -d ' ') lines); differing lines:"; diff $Q/raw/00_nas_toplevel_before.txt $Q/raw/99_nas_toplevel_after.txt; echo "  diff rc=$?"
echo "CAN-FAIL control: the same diff against a copy with one character changed:"; sed '3s/^./X/' $Q/raw/00_hash_lane_before.txt > /private/tmp/qa4nb/o/hash_control.txt; diff -q $Q/raw/00_hash_lane_before.txt /private/tmp/qa4nb/o/hash_control.txt; echo "  diff rc=$? (1 = it can tell)"
echo "the checker's snapshot against the lane now (the code a run would execute): $(for f in nb_core.py tests/run.sh tests/mutants.sh; do cmp -s /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/nas-backup/$f /private/tmp/qa4nb/run/WEDNESDAY/2_Project_Files/nas-backup/$f && printf 'same ' || printf 'DIFFERS:%s ' "$f"; done)"
echo "processes still running under the checker's scratch: $(pgrep -f '/private/tmp/qa4nb' | wc -l | tr -d ' ') ; rsync processes naming it: $(pgrep -fl rsync | /usr/bin/grep -c -F qa4nb) ; disk images of mine: $(mount | /usr/bin/grep -c -F qa4nb)"
echo "a path under a NAS mount named in any script of mine (lines with /Volumes/Backup or /Volumes/DEV-Working outside comments and the two listing lines of Z0): $(/usr/bin/grep -h -E '/Volumes/(Backup|DEV-Working)' $Q/scripts/*.sh $Q/scripts/*.py 2>/dev/null | /usr/bin/grep -v -E '^\s*#|for m in /Volumes/Backup /Volumes/DEV-Working' | wc -l | tr -d ' ')"
echo "git status lines for the lane and the earlier checkers' folders (0 = nothing of theirs changed in the work tree):"; git -C /Volumes/DevMASTER/WEDNESDAY status --porcelain -- 2_Project_Files/nas-backup 2_Project_Files/qa-checks/nasbackup-r3 0_Brain/reference/2026-11-27_qa-nasbackup 0_Brain/reference/2026-11-27_qa-nasbackup-r2 2>&1 | wc -l | tr -d ' '
echo "what git sees of mine:"; git -C /Volumes/DevMASTER/WEDNESDAY status --porcelain -- 2_Project_Files/qa-checks/nasbackup-r4b 2>&1 | cut -c1-100 | head -3
date; df -h / | tail -1
