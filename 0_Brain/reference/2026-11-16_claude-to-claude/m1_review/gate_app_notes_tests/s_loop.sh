# loop.sh <pid to watch> <log prefix>: one STATUS line every 15 minutes until that pid ends
W=$1; n=0
while kill -0 "$W" 2>/dev/null; do
  sleep 5; n=$((n+5))
  if [ $n -ge 900 ]; then n=0
    L=$(ls -t /private/tmp/qapn-6c2db79 | /usr/bin/grep '\.log$' | head -1)
    /usr/bin/python3 -B /private/tmp/qapn-6c2db79/s/st.py -l "waiting: load $(sysctl -n vm.loadavg); $L: $(tail -1 "/private/tmp/qapn-6c2db79/$L" | cut -c1-160)"
  fi
done
