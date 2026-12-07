# sourced: the check's environment
export COAGENT_TOOLS=/private/tmp/qa-g2-f8533b/tools RUSTUP_TOOLCHAIN=1.100.0 TMPDIR=/private/tmp/qa-g2-f8533b/tools/tmp HOME=/private/tmp/qa-g2-f8533b/home
export CARGO_HOME=/private/tmp/qa-g2-f8533b/tools/cargo RUSTUP_HOME=/private/tmp/qa-g2-f8533b/tools/rustup
export PATH=/private/tmp/qa-g2-f8533b/tools/cargo/bin:/usr/bin:/bin:/usr/sbin:/sbin
unset RUSTFLAGS CARGO_ENCODED_RUSTFLAGS CARGO_BUILD_RUSTFLAGS COAGENT_TAURI_CLI_SRC
for v in $(compgen -e | grep '^COAGENT_RED' || true); do unset $v; done
