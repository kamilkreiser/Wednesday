#!/bin/bash
# Runs each named mutant/probe in turn: own tree Q/<n>, own empty target Q/t<n>, scratch Q/i<n>, home Q/hm/<n>.
Q=/private/tmp/qlk-113217d
flags() { case $1 in
  x1) echo "--test as_join_blob_not_logged --test lk_join_words";;
  x2a|x2b) echo "--test as_join_blob_not_logged --test lk_invite_view";;
  x3a|x3b) echo "--test as_short_code_is_inert --test lk_page --test as_web_view_rules";;
  x4) echo "--lib --test as_join_blob_not_logged --test lk_invite_view";;
  x5) echo "--lib";;
  x6|x7|x8a|x8b|x10) echo "--test lk_page";;
  x9a|x9b) echo "--test as_short_code_is_inert --test lk_page";;
  p1) echo "--test qlk_probe";;
  x11) echo "--test as_short_code_is_inert --test as_join_blob_not_logged --test as_ipc_against_a_real_daemon --test as_client_has_six_commands --test as_handler_list_is_closed --test as_web_view_rules --test wz_words";;
esac; }
for n in "$@"; do
  while true; do
    bash $Q/sc/heavy.sh $n $Q/$n $Q/t$n $Q/i$n $n $(flags $n) -- --test-threads=1 --nocapture > $Q/m_$n.log 2>&1; rc=$?
    if [ $rc -eq 3 ]; then echo "$n load wait $(date +%T)" >> $Q/m_waits.txt; sleep 300; continue; fi
    break
  done
  echo "$n done rc=$rc $(date +%T): $(grep -c 'test result: ok' $Q/m_$n.log) ok, $(grep 'test result:' $Q/m_$n.log | grep -v -c 'test result: ok') not ok"
done
