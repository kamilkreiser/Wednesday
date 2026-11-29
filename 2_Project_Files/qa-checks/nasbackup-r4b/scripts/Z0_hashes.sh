#!/bin/bash
# Z0 — sha256 of every file of the lane and of the three earlier checkers' folders, and the top-level listing of the two
# NAS mounts. Usage: Z0_hashes.sh before|after   (writes raw/00_*_before.* or raw/99_*_after.*)
# Read-only everywhere except this checker's own raw/ folder.
Q=/Volumes/DevMASTER/WEDNESDAY/2_Project_Files/qa-checks/nasbackup-r4b
L=/Volumes/DevMASTER/WEDNESDAY/2_Project_Files/nas-backup
W=/Volumes/DevMASTER/WEDNESDAY
case "$1" in before) P=00; T=before;; after) P=99; T=after;; *) echo "usage: before|after"; exit 2;; esac
date
find "$L" -type f -print0 | sort -z | xargs -0 shasum -a 256 > "$Q/raw/${P}_hash_lane_$T.txt" 2> "$Q/raw/${P}_hash_lane_$T.err"
echo "lane: $(find "$L" -type f | wc -l | tr -d ' ') files found, $(wc -l < "$Q/raw/${P}_hash_lane_$T.txt" | tr -d ' ') hashed"
# scope-ok: three small folders of the earlier checkers, named one by one
find "$W/0_Brain/reference/2026-11-27_qa-nasbackup-r2" "$W/0_Brain/reference/2026-11-27_qa-nasbackup" "$W/2_Project_Files/qa-checks/nasbackup-r3" -type f -print0 | sort -z | xargs -0 shasum -a 256 > "$Q/raw/${P}_hash_checkers_$T.txt" 2> "$Q/raw/${P}_hash_checkers_$T.err"
echo "earlier checkers: $(find "$W/0_Brain/reference/2026-11-27_qa-nasbackup-r2" "$W/0_Brain/reference/2026-11-27_qa-nasbackup" "$W/2_Project_Files/qa-checks/nasbackup-r3" -type f | wc -l | tr -d ' ') files found, $(wc -l < "$Q/raw/${P}_hash_checkers_$T.txt" | tr -d ' ') hashed"
for m in /Volumes/Backup /Volumes/DEV-Working; do echo "== $m"; ls -la "$m" 2>&1; done > "$Q/raw/${P}_nas_toplevel_$T.txt" 2>&1
echo "NAS top-level listing lines: $(wc -l < "$Q/raw/${P}_nas_toplevel_$T.txt" | tr -d ' ')"
echo "stderr lines of the hashing: $(cat "$Q/raw/${P}_hash_lane_$T.err" "$Q/raw/${P}_hash_checkers_$T.err" | wc -l | tr -d ' ')"
date
