#!/bin/bash
# render.sh <stage dir> <scratch dir>: PNG per frame (v2 and landed) and a DOM probe per frame (overflow, smallest text and target)
ST="$1"; S="$2"
C="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
mkdir -p "$ST/png" "$ST/evidence/landed-png" "$S/probe"
PROBE_FILE="$(dirname "$0")/probe.js.html"
shot() { # src png w h
  "$C" --headless=new --disable-gpu --hide-scrollbars --force-device-scale-factor=1 --user-data-dir="$S/chrome-prof" \
    --window-size=$3,$4 --screenshot="$2" "file://$1" 2>/dev/null >/dev/null
}
probe() { # src name w h
  local d; d=$(dirname "$1"); local t="$d/_probe_$2.html"
  python3 -c 'import sys;s=open(sys.argv[1]).read();j=open(sys.argv[2]).read();open(sys.argv[3],"w").write(s.replace("</body>",j+"</body>",1))' "$1" "$PROBE_FILE" "$t"
  "$C" --headless=new --disable-gpu --user-data-dir="$S/chrome-prof" --window-size=$3,$4 --virtual-time-budget=3000 --dump-dom "file://$t" 2>/dev/null \
    | sed -n '/<pre id="probe">/,/<\/pre>/p' | sed 's/<[^>]*>//g' > "$S/probe/$2.txt"
  mv "$t" "$S/probe/"
}
for r in 480x272 800x600 1024x768 1280x800; do
  w=${r%x*}; h=${r#*x}
  shot "$ST/frame/r$r-PH.html" "$ST/png/r$r-PH.png" $w $h
  probe "$ST/frame/r$r-PH.html" "v2-r$r" $w $h
  if [ -f "$ST/landed/r$r-landed.html" ]; then
    shot "$ST/landed/r$r-landed.html" "$ST/evidence/landed-png/r$r-landed.png" $w $h
    probe "$ST/landed/r$r-landed.html" "landed-r$r" $w $h
  fi
done
for f in "$S"/probe/*.txt; do echo "== $(basename "$f")"; cat "$f"; done
