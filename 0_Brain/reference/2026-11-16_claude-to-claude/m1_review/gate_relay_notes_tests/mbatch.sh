. /private/tmp/qrn-82c0fc5/slot.sh
Q=/private/tmp/qrn-82c0fc5
for x in x1a x1 x2 x3 x4 x5 x6 x7; do
  slot "M-$x"
  ( . $Q/env.sh $x t$x tmpd; date '+START %H:%M:%S'; cargo test --manifest-path $Q/$x/Cargo.toml -p coagent-cli --locked --offline --no-fail-fast; echo "EXIT $?"; date '+END %H:%M:%S' ) > $Q/m_${x}_tmpd.log 2>&1
  leftovers "M-$x-tmpd"
  ( . $Q/env.sh $x t$x cs; date '+START %H:%M:%S'; cargo test --manifest-path $Q/$x/Cargo.toml -p coagent-cli --locked --offline --no-fail-fast; echo "EXIT $?"; date '+END %H:%M:%S' ) > $Q/m_${x}_cs.log 2>&1
  leftovers "M-$x-cs"; du -sh "$TMPDIR" >/dev/null 2>&1
  echo "$(date '+%H:%M:%S') CS du: $(du -sh '/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/tools/tmp/qrn-cs-82c0fc5' | cut -f1)" >> $Q/slot.log
done
for y in y1 y2 y3 y4; do
  slot "M-$y"
  ( . $Q/env.sh $y t$y tmpd; date '+START %H:%M:%S'; cargo test --manifest-path $Q/$y/Cargo.toml -p coagent-relay --locked --offline --no-fail-fast --test rn_slow_reader -- --nocapture; echo "EXIT $?"; date '+END %H:%M:%S' ) > $Q/m_${y}.log 2>&1
  leftovers "M-$y"
done
for x in x8 x9; do
  slot "M-$x"
  ( . $Q/env.sh $x t$x tmpd; date '+START %H:%M:%S'; cargo test --manifest-path $Q/$x/Cargo.toml -p coagent-cli --locked --offline --no-fail-fast; echo "EXIT $?"; date '+END %H:%M:%S' ) > $Q/m_${x}_tmpd.log 2>&1
  leftovers "M-$x-tmpd"
  ( . $Q/env.sh $x t$x cs; date '+START %H:%M:%S'; cargo test --manifest-path $Q/$x/Cargo.toml -p coagent-cli --locked --offline --no-fail-fast; echo "EXIT $?"; date '+END %H:%M:%S' ) > $Q/m_${x}_cs.log 2>&1
  leftovers "M-$x-cs"
done
for p in px2 px3 px4 px5 px6; do
  slot "PX-$p"
  ( . $Q/env.sh $p t$p tmpd; export QRN_MATCH_OUT=$Q/match_$p.txt; cargo test --manifest-path $Q/$p/Cargo.toml -p coagent-cli --locked --offline --test qrn_probe -- --nocapture --test-threads=1; echo "EXIT $?" ) > $Q/p_${p}_tmpd.log 2>&1
  ( . $Q/env.sh $p t$p cs; cargo test --manifest-path $Q/$p/Cargo.toml -p coagent-cli --locked --offline --test qrn_probe -- --nocapture --test-threads=1; echo "EXIT $?" ) > $Q/p_${p}_cs.log 2>&1
  leftovers "PX-$p"
done
echo MBATCH-DONE >> $Q/slot.log
