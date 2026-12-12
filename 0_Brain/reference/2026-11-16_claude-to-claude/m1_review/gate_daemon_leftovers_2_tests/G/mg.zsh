. /private/tmp/qdl2-58ef160/v.zsh
MG=7034b233cfd781eec5802c97550e67fd95d0bacb
sg() { HOME=$Q/home TMPDIR=$Q/tmpd GIT_CONFIG_GLOBAL=/dev/null GIT_CONFIG_NOSYSTEM=1 git -c user.name=check -c user.email=check@invalid -c commit.gpgsign=false "$@"; }
mkdir $Q/mgb $Q/mgm $Q/mgh
g archive $M | tar -x -C $Q/mgb; g archive $MG | tar -x -C $Q/mgm; g archive $H | tar -x -C $Q/mgh
sg init -q $Q/mg
GD=$Q/mg/.git
sg --git-dir=$GD --work-tree=$Q/mgb add -A -f; sg --git-dir=$GD --work-tree=$Q/mgb commit -q -m base
sg -C $Q/mg branch h; sg -C $Q/mg branch m; sg -C $Q/mg tag base
for p in h:mgh m:mgm; do
  b=${p%%:*}; d=${p##*:}
  sg -C $Q/mg symbolic-ref HEAD refs/heads/$b
  sg --git-dir=$GD --work-tree=$Q/$d add -A -f; sg --git-dir=$GD --work-tree=$Q/$d commit -q -m $b
done
echo scratch; sg -C $Q/mg rev-parse 'base^{tree}' 'h^{tree}' 'm^{tree}'
echo repo; g rev-parse "${M}^{tree}" "${H}^{tree}" "${MG}^{tree}"
sg -C $Q/mg remote | wc -l
sg -C $Q/mg checkout -q -f h; sg -C $Q/mg rev-parse --abbrev-ref HEAD
date; sg -C $Q/mg merge --no-ff --no-edit m; echo "merge exit $?"
echo "conflicted:"; sg -C $Q/mg diff --name-only --diff-filter=U
