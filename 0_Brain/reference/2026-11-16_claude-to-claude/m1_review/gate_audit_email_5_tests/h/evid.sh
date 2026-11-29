#!/bin/bash
# evidence matrix at the head (W-12): AE5-1 and AE5-3 each alone (--exact) under every email_* cfg name of build.rs at the head,
# p7, p7b, p7m, M-1, M-2, M-7, PL-7 and the positive control `none`; one reused target B/tm; count = grep -A12 'panicked at' | grep -cF <evidence>
W="/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/tools/tmp/qae5/a9ce68"; B=/private/tmp/qae5-a9ce68; H=0609a3f6612134f3a50d1e14cefb09b60c0e0c2e
mkdir -p $B/logs/evid $B/em
[ -e $B/em/head ] || bash "$W/h/mkcopy.sh" em/head $H > /dev/null
for p in p7b p7m; do [ -e $B/em/$p ] || { bash "$W/h/mkcopy.sh" em/$p $H > /dev/null; python3 -B -I "$W/h/qae5_plant.py" $B/em/$p $p > /dev/null; }; done
for p in PL-9:p7 M-1:M-1 M-2:M-2 M-7:M-7 PL-7:PL-7; do n=${p#*:}; k=${p%%:*}; [ -e $B/em/$n ] || { bash "$W/h/mkcopy.sh" em/$n $H > /dev/null; python3 -B -I "$W/h/qae5_plant.py" $B/em/$n $k > /dev/null; }; done
NAMES=$(python3 -B -c "
import re; s=open('$B/em/head/crates/coagent-audit/build.rs').read(); i=s.index('const RED'); j=s.index('];', i)
print(' '.join(re.findall(r'\"(email_[a-z0-9_]+)\"', s[i:j])))")
echo "email cfg names at the head: $(echo $NAMES | wc -w)"
row() { # <label> <copy> <red or ->
  for t in "ae5_path_led_colon_address_is_masked|AE5-1: address shown: subject led by /" "ae5_git_token_of_another_user_is_masked|AE5-3: address shown: a .git token"; do
    tn=${t%%|*}; ev=${t#*|}; L=$B/logs/evid/$1__$tn.log
    for f in $(find $B/em/$2 -name '*.rs'); do touch "$f"; done
    if [ "$3" != "-" ]; then export COAGENT_AUDIT_RED=$3; else unset COAGENT_AUDIT_RED; fi
    bash "$W/r.sh" $B/em/$2 $B/tm cargo test --locked -p coagent-audit --test ae5_email -- --exact $tn > $L 2>&1; ex=$?
    own=$(grep -c "Compiling coagent-audit v0.0.1 ($B/em/$2/" $L); rm_=$(grep -c "RED CONTROL BUILD" $L)
    cnt=$(grep -A12 'panicked at' $L | grep -cF -- "$ev"); first=$(grep -A1 'panicked at' $L | sed -n 2p | cut -c1-170)
    echo "$1 | $tn | exit=$ex red-marker=$rm_ own-compile=$own evidence-count=$cnt | first: $first"
  done
}
row none head -
for n in $NAMES; do row $n head $n; done
for p in p7 p7b p7m M-1 M-2 M-7 PL-7; do row $p $p -; done
# extra (the seat's UNVERIFIED N-R2-5): AE5-2k alone under email_eats_scp_and_urls
for f in $(find $B/em/head -name '*.rs'); do touch "$f"; done
COAGENT_AUDIT_RED=email_eats_scp_and_urls bash "$W/r.sh" $B/em/head $B/tm cargo test --locked -p coagent-audit --test ae5_email -- --exact ae5_git_remotes_still_kept > $B/logs/evid/extra_AE5-2k_eats.log 2>&1
echo "extra AE5-2k under email_eats_scp_and_urls: exit=$? first: $(grep -A1 'panicked at' $B/logs/evid/extra_AE5-2k_eats.log | sed -n 2p | cut -c1-170)"
echo "EVID DONE $(date +%T)"
