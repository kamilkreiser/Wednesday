#!/bin/bash
# l2world.sh <world dir> <scenario: a|b|c|e>   — makes a stand-in world (no real hdiutil call, nothing built)
set -eu
W="$1"; SC="$2"; mkdir "$W"
mkdir -p "$W/shim" "$W/tools/cargo/bin" "$W/tools/tauri-kit/bin" "$W/tools/cargo/registry/src/idx/tauri-cli-2.13.0" "$W/target" "$W/pkb" "$W/outside"
T="$(cd "$W/target" && pwd -P)"
echo "$SC" > "$W/scenario"; : > "$W/calls.log"
# state: one record per line: <dev>|<image-path>
case "$SC" in
  a|b|c) printf '%s\n' "/dev/disk91|$T/foreign/P2FOREIGN.dmg" "/dev/disk92|$W/outside/OUT.dmg" > "$W/state" ;;
  e) printf '%s\n' "/dev/disk92|$W/outside/OUT.dmg" > "$W/state" ;;
esac
cat > "$W/shim/hdiutil" <<SH
#!/bin/bash
W="$W"
echo "hdiutil \$*" >> "\$W/calls.log"
case "\$1" in
  info)
    n=\$(grep -c '^hdiutil info' "\$W/calls.log")
    if [ "\$(cat \$W/scenario)" = c ] && [ "\$n" = 1 ]; then echo "hdiutil: info failed - stand-in (scenario c, first call)" >&2; exit 1; fi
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
    if grep -q "^\$d|" "\$W/state"; then grep -v "^\$d|" "\$W/state" > "\$W/state.n"; mv "\$W/state.n" "\$W/state"; echo "\"\${d##*/}\" ejected."; else echo "hdiutil: detach failed - No such file or directory" >&2; exit 1; fi ;;
  *) echo "UNEXPECTED hdiutil \$*" >> "\$W/calls.log"; exit 1 ;;
esac
SH
cat > "$W/tools/cargo/bin/cargo" <<SH
#!/bin/bash
W="$W"
echo "cargo \$*" >> "\$W/calls.log"
if [ "\$1" = tauri ] && [ "\${2:-}" = --version ]; then echo "tauri-cli 2.13.0"; exit 0; fi
if [ "\$1" = test ]; then echo "pinned: stand-in (no test run)"; exit 0; fi
if [ "\$1" = build ]; then mkdir -p "\$CARGO_TARGET_DIR/aarch64-apple-darwin/release"; for p in coagentd coagent coagent-mcp coagent-hook; do echo "stand-in \$p" > "\$CARGO_TARGET_DIR/aarch64-apple-darwin/release/\$p"; done; exit 0; fi
if [ "\$1" = tauri ] && [ "\${2:-}" = build ]; then
  T="\$(cd "\$CARGO_TARGET_DIR" && pwd -P)"
  if [ "\$(cat \$W/scenario)" = b ]; then grep -v '^/dev/disk91|' "\$W/state" > "\$W/state.n"; mv "\$W/state.n" "\$W/state"; dev=/dev/disk91; echo "stand-in: the recorded disk91 went away; the bundler's image gets disk91" >&2; else dev=/dev/disk93; fi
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
echo "world $W scenario $SC; state:"; cat "$W/state"
