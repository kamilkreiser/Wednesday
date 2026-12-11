#!/bin/bash
# (G) step 4: scratch repository Q/mg (no remote), trees from archives, proof, merge
Q=/private/tmp/qkt2-88fd7ba; R='/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/2_Project_Files'
M=fc59c31c648cbfaf0d3c1846ca25af8904edc860; H=88fd7ba855d8a0b8364c385ab66a68178a434e87; MG=1d4f136dfed7b0dbcc6bdc8e7d320bc71eb894ac
g(){ HOME=$Q/home TMPDIR=$Q/tmpd GIT_CONFIG_GLOBAL=/dev/null GIT_CONFIG_NOSYSTEM=1 git -c user.name=check -c user.email=check@invalid -c commit.gpgsign=false "$@"; }
mkdir $Q/mgb $Q/mgm && git -C "$R" archive $M | tar -x -C $Q/mgb && git -C "$R" archive $MG | tar -x -C $Q/mgm || exit 1
g init -q $Q/mg
g -C $Q/mg --work-tree=$Q/mgb add -A && g -C $Q/mg --work-tree=$Q/mgb commit -q -m base
g -C $Q/mg branch base; g -C $Q/mg branch h; g -C $Q/mg branch m
g -C $Q/mg symbolic-ref HEAD refs/heads/h && g -C $Q/mg --work-tree=$Q/h add -A && g -C $Q/mg --work-tree=$Q/h commit -q -m h
g -C $Q/mg symbolic-ref HEAD refs/heads/m && g -C $Q/mg read-tree base && g -C $Q/mg --work-tree=$Q/mgm add -A && g -C $Q/mg --work-tree=$Q/mgm commit -q -m m
echo "scratch trees: $(g -C $Q/mg rev-parse 'base^{tree}' 'h^{tree}' 'm^{tree}' | tr '\n' ' ')"
echo "repo trees:    $(git -C "$R" rev-parse "${M}^{tree}" "${H}^{tree}" "${MG}^{tree}" | tr '\n' ' ')"
echo "parents: h=$(g -C $Q/mg rev-parse h^) m=$(g -C $Q/mg rev-parse m^) base=$(g -C $Q/mg rev-parse base)"
