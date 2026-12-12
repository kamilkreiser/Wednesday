#!/bin/bash
Q=/private/tmp/qal-c2fcc7
R='/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/2_Project_Files'
LB='/Volumes/Laptop-DEV/FRIDAY/2_Project_Files/friday/briefs_drafts/2026-12-12_coagent_APP-LOCK_brief.md'
HD=4e6673a3e92e539b97cfbb142682ef680f11bb2f; B=7034b233cfd781eec5802c97550e67fd95d0bacb
PY="/opt/homebrew/bin/python3.12 -I -B"
L=$Q/logs
date '+%F %T %Z'
echo "== 2.1 paths"
git -C "$R" diff --stat $B $HD
git -C "$R" diff --numstat $B $HD
git -C "$R" diff --name-only $B $HD > $L/names.txt
printf 'BACKLOG.md\napps/desktop/Cargo.lock\n' > $L/names.want
cmp $L/names.txt $L/names.want; echo "exactly the two paths: rc $?"
printf 'BACKLOG.md\n' > $L/names.short
cmp $L/names.txt $L/names.short; echo "control, one name dropped: rc $? (not 0 wanted)"
echo "== 2.2 root lock and crates"
git -C "$R" rev-parse "${B}:Cargo.lock" "${HD}:Cargo.lock"
echo "filtered diff lines: $(git -C "$R" diff --stat $B $HD -- Cargo.lock Cargo.toml crates apps/desktop/src-tauri apps/desktop/Cargo.toml | wc -l)"
echo "control: $(git -C "$R" diff --stat 23b11bad0b452b7a4ee3f502f4bb3972937c844b $B -- Cargo.lock Cargo.toml crates apps/desktop/src-tauri apps/desktop/Cargo.toml | tail -1)"
echo "== 2.3 BACKLOG bytes"
git -C "$R" show "${B}:BACKLOG.md" > $L/backlog.base
git -C "$R" show "${HD}:BACKLOG.md" > $L/backlog.head
sed -n '92,96p' "$LB" > $L/block.tpl
$PY $Q/helpers/prefix.py $L/backlog.base $L/backlog.head $L/block.tpl 101 'error: cannot update the lock file apps/desktop/Cargo.lock because --locked was passed to prevent this' 2026-12-12 $L/backlog.added
echo "== 2.4 the lock by my parser"
git -C "$R" show "${B}:apps/desktop/Cargo.lock" > $L/old.lock
git -C "$R" show "${HD}:apps/desktop/Cargo.lock" > $L/new.lock
git -C "$R" show "${HD}:Cargo.lock" > $L/root.lock
shasum -a 256 $L/old.lock $L/new.lock
$PY $Q/helpers/lockparse.py $L/old.lock $L/new.lock $L/root.lock
echo "== 2.5 every + and - line"
git -C "$R" diff -U3 $B $HD -- apps/desktop/Cargo.lock > $L/lock.diff
/usr/bin/grep -n -e '^[+-]' $L/lock.diff
echo "minus lines, header aside: $(/usr/bin/grep -e '^-' $L/lock.diff | /usr/bin/grep -v -c -e '^--- ')"
echo "== 2.6 parser over mutants"
for k in M1 M2 M3 own1 own2; do
  cp $L/new.lock $L/$k.lock
  $PY $Q/helpers/apply.py $L/$k.lock $Q/mu/$k.old $Q/mu/$k.new; echo "apply $k rc $?"
  echo "-- parser, $k"; $PY $Q/helpers/lockparse.py $L/old.lock $L/$k.lock $L/root.lock
done
date '+%F %T %Z'
