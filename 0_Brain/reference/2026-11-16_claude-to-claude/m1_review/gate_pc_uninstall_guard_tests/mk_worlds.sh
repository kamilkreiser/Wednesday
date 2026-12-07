#!/bin/bash
# Builds the blind-list worlds under /private/tmp/qg-c8c078/w<n>. No removal anywhere.
set -eu
Q=/private/tmp/qg-c8c078
base() { # $1 = world dir; makes p/AppData/Local/CoAgent/data with plain content + out/
  local w=$1; mkdir -p "$w/p/AppData/Local/CoAgent/data/audit/2026" "$w/p/AppData/Local/CoAgent/plugin" "$w/out/dir"
  echo log > "$w/p/AppData/Local/CoAgent/data/audit/2026/a.log"; echo id > "$w/p/AppData/Local/CoAgent/data/identity.json"
  echo keep > "$w/out/dir/precious.txt"; echo keep > "$w/out/file.txt"
}
D=p/AppData/Local/CoAgent/data
# w1 B1 clean + FIFO
base $Q/w1; mkfifo $Q/w1/$D/audit/pipe
# w2 B2 p is a symlink -> p_real
mkdir -p $Q/w2; base $Q/w2; mv $Q/w2/p $Q/w2/p_real; ln -s $Q/w2/p_real $Q/w2/p
# w3 B3 p/AppData is a symlink
base $Q/w3; mv $Q/w3/p/AppData $Q/w3/out/AppData; ln -s $Q/w3/out/AppData $Q/w3/p/AppData
# w4 B4 data itself a symlink
base $Q/w4; mv $Q/w4/$D $Q/w4/out/data; ln -s $Q/w4/out/data $Q/w4/$D
# w5 B5 data/x -> outside folder
base $Q/w5; ln -s $Q/w5/out/dir $Q/w5/$D/x
# w6 B6 data/a/b/lnk two levels under
base $Q/w6; mkdir -p $Q/w6/$D/a/b; ln -s $Q/w6/out/dir $Q/w6/$D/a/b/lnk
# w7 B7 dangling
base $Q/w7; ln -s $Q/w7/out/nothing-here $Q/w7/$D/dang
# w8 B8 file link
base $Q/w8; ln -s $Q/w8/out/file.txt $Q/w8/$D/f
# w9 B9 data mode 000 (locked at run time)
base $Q/w9
# w10 B9b p/AppData mode 000 (locked at run time)
base $Q/w10
# w11 B10 data/a 000 (at run time), data/c/lnk
base $Q/w11; mkdir -p $Q/w11/$D/a $Q/w11/$D/c; echo s > $Q/w11/$D/a/secret; ln -s $Q/w11/out/dir $Q/w11/$D/c/lnk
# w12 B10b data/a 000 (at run time), data/b clean
base $Q/w12; mkdir -p $Q/w12/$D/a $Q/w12/$D/b; echo s > $Q/w12/$D/a/secret; echo s > $Q/w12/$D/b/plain
# w13 B11 data/r 0444 (at run time) holding r/lnk
base $Q/w13; mkdir -p $Q/w13/$D/r; ln -s $Q/w13/out/dir $Q/w13/$D/r/lnk
# w14 B12a = B4 tree, trailing slash
base $Q/w14; mv $Q/w14/$D $Q/w14/out/data; ln -s $Q/w14/out/data $Q/w14/$D
# w15 B12b clean, "." spelling
base $Q/w15
# w16 B12c clean, ".." spelling
base $Q/w16; mkdir -p $Q/w16/p/AppData/Local/CoAgent/x
# w17 B12d = B5 tree, doubled slash
base $Q/w17; ln -s $Q/w17/out/dir $Q/w17/$D/x
# w18 B12e clean, relative
base $Q/w18
# w19 B12f = B5 tree, other case of the HOME part
base $Q/w19; ln -s $Q/w19/out/dir $Q/w19/$D/x
# w20 B13 data = profile
base $Q/w20
# w21 B14 outside
base $Q/w21; mkdir -p $Q/w21/other
# w22 B15 absent
base $Q/w22; mv $Q/w22/$D $Q/w22/out/moved-data
echo built
