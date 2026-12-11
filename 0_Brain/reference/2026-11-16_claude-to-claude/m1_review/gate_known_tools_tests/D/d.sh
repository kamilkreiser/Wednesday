#!/bin/bash
R='/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/2_Project_Files'; H=75805f2e4ebb969293b82d665b25787116ed7f4c; D=82617aeec08413eade5180d3596ca2eebd44e22b; O=d3f9f3fcc06c6a77828f3a506d6f3674ecfc266c
Q=/private/tmp/qkt-75805f2; W=$Q/dcell; LB=/Volumes/Laptop-DEV/FRIDAY/2_Project_Files/friday/briefs_drafts/2026-12-11_coagent_KNOWN-TOOLS_brief.md
echo "== names"; git -C "$R" diff --name-only $D $H > $W/names.txt; wc -l < $W/names.txt
cat > $W/owned.pat <<'P'
^BACKLOG\.md$
^docs/POLICY\.md$
^crates/coagent-policy/src/known\.rs$
^crates/coagent-policy/src/action\.rs$
^crates/coagent-policy/src/path/winrules\.rs$
^crates/coagent-policy/Cargo\.toml$
^crates/coagent-policy/red-controls\.sh$
^crates/coagent-policy/tests/t30_own_inbox_tools\.rs$
^crates/coagent-policy/tests/t(19_strict|21_bypass_refusals|22_bypass_allows|25_owner_allow|29_free_text)\.rs$
P
echo "filter H (expect empty):"; grep -v -E -f $W/owned.pat $W/names.txt; echo "[end]"
echo "control O..D filter (expect non-empty) count: $(git -C "$R" diff --name-only $O $D | grep -v -E -f $W/owned.pat | wc -l)"
echo "forbidden check:"; grep -E '^(Cargo\.toml|Cargo\.lock|rust-toolchain\.toml|docs/DAEMON\.md|docs/M0-OUTCOMES\.md|apps/|preview/|spikes/|scripts/)|_quarantine_|src/(engine|bypass|owner_mode)\.rs$' $W/names.txt; grep -v -E '^(crates/coagent-policy/|docs/POLICY\.md$|BACKLOG\.md$)' $W/names.txt; echo "[end forbidden]"
echo "== protected sha256 (table extracted from lb by program)"
sed -n '117,134p' $LB | grep -o '`[^`]*\.rs`[^|]*| `[0-9a-f]\{64\}`' | sed -E 's/^`([^`]*)`.*`([0-9a-f]{64})`$/\2 \1/' > $W/prot.txt; wc -l < $W/prot.txt
chk(){ while read -r h f; do g=$(git -C "$R" show "${H}:crates/coagent-policy/tests/$f" | shasum -a 256 | cut -c1-64); [ "$g" = "$h" ] && echo "EQ $f" || echo "DIFF $f"; done < "$1"; }
chk $W/prot.txt
echo "control (one hash changed):"; sed '1s/^./0/' $W/prot.txt > $W/prot_ctl.txt; head -1 $W/prot.txt | cut -c1-3; chk $W/prot_ctl.txt | head -1
echo "t21 diff -U0:"; git -C "$R" diff -U0 $D $H -- crates/coagent-policy/tests/t21_bypass_refusals.rs | grep -E '^(@@|[-+])' | grep -v -E '^(---|\+\+\+)'
echo "t21 removed lines at D 164-167:"; git -C "$R" show "${D}:crates/coagent-policy/tests/t21_bypass_refusals.rs" | sed -n 164,167p
echo "== blob/tree ids D vs H"
for p in crates/coagent-policy/src/engine.rs crates/coagent-policy/src/bypass.rs crates/coagent-policy/src/owner_mode.rs Cargo.toml Cargo.lock rust-toolchain.toml docs/DAEMON.md docs/M0-OUTCOMES.md crates/coagent-daemon crates/coagent-hook crates/coagent-mcp apps preview spikes scripts $(git -C "$R" ls-tree -d --name-only $H crates/coagent-policy/ | grep _quarantine_) crates/coagent-policy/src/action.rs; do a=$(git -C "$R" rev-parse "${D}:$p"); b=$(git -C "$R" rev-parse "${H}:$p"); [ "$a" = "$b" ] && echo "EQ $p" || echo "DIFF $p"; done
