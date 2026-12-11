#!/bin/bash
# (G) main-plus-P-plus-lane tree in Q/mg (no remote). Main = B (section 0), so main-plus-lane = H's tree.
set -u
Q=/private/tmp/qan-190b740; R='/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/2_Project_Files'
export HOME=$Q/home GIT_CONFIG_GLOBAL=/dev/null GIT_CONFIG_NOSYSTEM=1
C="-c user.name=check -c user.email=check@invalid -c commit.gpgsign=false"
mkdir $Q/p && git -C "$R" archive fc59c31c648cbfaf0d3c1846ca25af8904edc860 | tar -x -C $Q/p
git init -q $Q/mg; git -C $Q/mg remote -v; echo "remotes: $(git -C $Q/mg remote | wc -l)"
git -C $Q/mg --work-tree=$Q/b add -A && git $C -C $Q/mg commit -q -m B
git -C $Q/mg branch h; git -C $Q/mg branch p
git -C $Q/mg symbolic-ref HEAD refs/heads/h; git -C $Q/mg --work-tree=$Q/h add -A; git $C -C $Q/mg commit -q -m H
git -C $Q/mg symbolic-ref HEAD refs/heads/p; git -C $Q/mg --work-tree=$Q/p add -A; git $C -C $Q/mg commit -q -m P
for b in master h p; do echo "tree $b $(git -C $Q/mg rev-parse $b^{tree} 2>/dev/null || git -C $Q/mg rev-parse main^{tree})"; done
echo "real B $(git -C "$R" rev-parse 82617aeec08413eade5180d3596ca2eebd44e22b^{tree}) H $(git -C "$R" rev-parse 190b740a40f5fed5a84cadeaf1ee7ae92a881c1e^{tree}) P $(git -C "$R" rev-parse fc59c31c648cbfaf0d3c1846ca25af8904edc860^{tree})"
