#!/bin/bash
Q=/private/tmp/qlk-113217d
while true; do
  bash $Q/sc/heavy.sh t2b $Q/h $Q/th $Q/it2 t2 --test as_ipc_against_a_real_daemon --test as_join_blob_not_logged --test lk_join_words --test lk_invite_view -- --nocapture > $Q/t2b3.log 2>&1; rc=$?
  [ $rc -eq 3 ] && { echo "t2b load wait $(date +%T)" >> $Q/m_waits.txt; sleep 300; continue; }; break
done
echo "t2b done rc=$rc"
