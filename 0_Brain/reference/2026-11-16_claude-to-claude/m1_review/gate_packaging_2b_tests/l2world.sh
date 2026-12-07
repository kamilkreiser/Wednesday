#!/bin/bash
# l2world.sh <world dir> <scenario: a|b|c|e|n|s|f|g|d|p|q> [target folder name]  — makes a stand-in world (no real hdiutil call, nothing built)
# QA-PACKAGING-2A copy of <ev1>/l2world.sh (sha256 7383cea7…); changes listed in STATUS_QA_PACKAGING_2A.md items 5-8.
# QA-PACKAGING-2B copy of <ev2a>/l2world.sh (sha256 0309ab7b…): worlds g0, h, k added (STATUS_QA_PACKAGING_2B.md section 3).
set -eu
W="$1"; SC="$2"; TG="${3:-target}"; mkdir "$W"
mkdir -p "$W/shim" "$W/tools/cargo/bin" "$W/tools/tauri-kit/bin" "$W/tools/cargo/registry/src/idx/tauri-cli-2.13.0" "$W/$TG" "$W/pkb" "$W/outside"
T="$(cd "$W/$TG" && pwd -P)"
echo "$TG" > "$W/tgt"
echo "$SC" > "$W/scenario"; : > "$W/calls.log"
# state: one record per line: <dev>|<image-path>
case "$SC" in
  a|b|c|f|g|d) printf '%s\n' "/dev/disk91|$T/foreign/P2FOREIGN.dmg" "/dev/disk92|$W/outside/OUT.dmg" > "$W/state" ;;
  e|n|s|p|q|g0|h|k) printf '%s\n' "/dev/disk92|$W/outside/OUT.dmg" > "$W/state" ;;
esac
cat > "$W/shim/hdiutil" <<SH
#!/bin/bash
W="$W"
echo "hdiutil \$*" >> "\$W/calls.log"
sc="\$(cat "\$W/scenario")"
case "\$1" in
  info)
    n=\$(grep -c '^hdiutil info' "\$W/calls.log")
    if [ "\$sc" = c ] && [ "\$n" = 1 ]; then echo "hdiutil: info failed - stand-in (scenario c, first call)" >&2; exit 1; fi
    if [ "\$sc" = f ] && [ -e "\$W/built" ]; then echo "hdiutil: info failed - stand-in (scenario f, after the bundler)" >&2; exit 1; fi
    if [ -e "\$W/built" ]; then echo x >> "\$W/after.log"; m=\$(wc -l < "\$W/after.log" | tr -d ' '); case "\$sc:\$m" in g0:1|h:2|k:3) echo "hdiutil: info failed - stand-in (scenario \$sc, call \$m after the bundler)" >&2; exit 1 ;; esac; fi
    if [ "\$sc" = g ] && [ -e "\$W/built" ] && [ ! -e "\$W/g_failed" ]; then : > "\$W/g_failed"; echo "hdiutil: info failed - stand-in (scenario g, first call after the bundler)" >&2; exit 1; fi
    echo "framework       : 710"; echo "driver          : 710"
    while IFS='|' read -r dev path; do
      [ -n "\$dev" ] || continue
      echo "================================================"
      echo "image-path      : \$path"
      echo "image-alias     : \$path"
      echo "shadow-path     : <none>"
      echo "image-type      : read/write disk image"
      echo "system-image    : false"
      printf '%s\t%s\t\n' "\$dev" "GUID_partition_scheme"
      printf '%s\t%s\t%s\n' "\${dev}s1" "Apple_HFS" "/Volumes/.stand-in-\${dev##*/}"
    done < "\$W/state" ;;
  detach)
    d="\${@: -1}"
    if [ "\$sc" = s ]; then echo "hdiutil: couldn't unmount \"\${d##*/}\" - Resource busy (stand-in scenario s)" >&2; exit 16; fi
    if grep -q "^\$d|" "\$W/state"; then grep -v "^\$d|" "\$W/state" > "\$W/state.n"; mv "\$W/state.n" "\$W/state"; echo "\"\${d##*/}\" ejected."; else echo "hdiutil: detach failed - No such file or directory" >&2; exit 1; fi ;;
  *) echo "UNEXPECTED hdiutil \$*" >> "\$W/calls.log"; exit 1 ;;
esac
SH
cat > "$W/tools/cargo/bin/cargo" <<SH
#!/bin/bash
W="$W"
echo "cargo \$*" >> "\$W/calls.log"
sc="\$(cat "\$W/scenario")"
if [ "\$1" = tauri ] && [ "\${2:-}" = --version ]; then echo "tauri-cli 2.13.0"; exit 0; fi
if [ "\$1" = test ] && [ "\$sc" = p ]; then echo "test pk_bundler_pin ... FAILED (stand-in scenario p)"; echo "test result: FAILED. 0 passed; 1 failed"; exit 1; fi
if [ "\$1" = test ] && [ "\$sc" = q ]; then echo "pinned: stand-in (scenario q, then exit 1)"; exit 1; fi
if [ "\$1" = test ]; then echo "pinned: stand-in (no test run)"; exit 0; fi
if [ "\$1" = build ]; then mkdir -p "\$CARGO_TARGET_DIR/aarch64-apple-darwin/release"; for p in coagentd coagent coagent-mcp coagent-hook; do echo "stand-in \$p" > "\$CARGO_TARGET_DIR/aarch64-apple-darwin/release/\$p"; done; exit 0; fi
if [ "\$1" = tauri ] && [ "\${2:-}" = build ]; then
  : > "\$W/built"
  T="\$(cd "\$CARGO_TARGET_DIR" && pwd -P)"
  if [ "\$sc" = n ]; then echo "stand-in bundler: failing on purpose BEFORE any attach" >&2; exit 1; fi
  if [ "\$sc" = g0 ]; then echo "stand-in bundler: failing on purpose BEFORE any attach (g0)" >&2; exit 1; fi
  if [ "\$sc" = b ]; then grep -v '^/dev/disk91|' "\$W/state" > "\$W/state.n"; mv "\$W/state.n" "\$W/state"; dev=/dev/disk91; echo "stand-in: the recorded disk91 went away; the bundler's image gets disk91" >&2
  elif [ "\$sc" = d ]; then grep -v '^/dev/disk91|' "\$W/state" > "\$W/state.n"; mv "\$W/state.n" "\$W/state"; dev=/dev/disk93; echo "stand-in: the recorded disk91 went away (number not reused); the bundler's image gets disk93" >&2
  else dev=/dev/disk93; fi
  echo "\$dev|\$T/aarch64-apple-darwin/release/bundle/macos/rw.1.CoAgent_0.0.1_aarch64.dmg" >> "\$W/state"
  echo "stand-in bundler: attached \$dev under the target, now failing on purpose" >&2; exit 1
fi
echo "UNEXPECTED cargo \$*" >> "\$W/calls.log"; exit 1
SH
cat > "$W/tools/cargo/bin/rustc" <<SH
#!/bin/bash
echo "rustc \$*" >> "$W/calls.log"; echo "rustc 1.100.0 (stand-in)"
SH
cp "$W/tools/cargo/bin/cargo" "$W/tools/tauri-kit/bin/cargo-tauri"
chmod +x "$W/shim/hdiutil" "$W/tools/cargo/bin/cargo" "$W/tools/cargo/bin/rustc" "$W/tools/tauri-kit/bin/cargo-tauri"
echo "world $W scenario $SC target folder '$TG'; state:"; cat "$W/state"
