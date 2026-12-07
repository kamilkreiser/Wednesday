#!/bin/bash
# nscan_run2.sh <files> <commits> [--counts] -- <fixed needles typed on the command line>
# Only the folder lists are computed here at run time; no needle text is held in this file.
Q=/private/tmp/ql2-68cd610
F=$1; C=$2; shift 2; X=(); while [ "$1" != "--" ]; do X+=("$1"); shift; done; shift
N=()
while IFS= read -r x; do N+=("$x"); done < <(grep -h -o -E 'C:\\Users\\[^\\ ]+' /Volumes/Laptop-DEV/FRIDAY/0_Brain/reference/2026-11-16_claude-to-claude/windows/2026-11-23_WO-1*_results*.md | sed 's/.*Users\\//' | sort -u | grep -v -E '^<|^Ab$|^Public$|^Default')
while IFS= read -r x; do N+=("$x"); done < <(ls "/Volumes/Laptop-DEV/!CODING/" | grep -v '^\.')
while IFS= read -r x; do N+=("$x"); done < <(for c in "/Volumes/Laptop-DEV/!CODING/"*/; do ls "$c" 2>/dev/null; done | grep -v -E '^(CLAUDE.md|README.md|BACKLOG.md|tools|docs|scripts|src|tests|_quarantine.*|\..*)$' | sort -u)
/usr/bin/python3 -I -B $Q/scripts/nscan.py "$F" "$C" "${X[@]}" -- "$@" "$(whoami)" "$(hostname -s)" "$HOME" "${N[@]}"
