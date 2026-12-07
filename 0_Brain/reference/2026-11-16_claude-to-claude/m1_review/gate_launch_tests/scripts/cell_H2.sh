Q=/private/tmp/ql2-68cd610; G="git -C $Q/gho"; H=68cd610ac1a5d54547917e7d088d26eca4047061; M=3266ab971e28b7827e26e761f420d412b02b1a5c
A=apps/desktop; S=$A/src-tauri; T=$S/tests
paths="$A/README.md $S/capabilities $A/ui/app.js $A/ui/app.css $S/src/client.rs $S/src/views.rs $S/src/main.rs $S/src/plugin $S/src/service $S/src/settings.rs $T/as_short_code_is_inert.rs $T/as_scan $T/as_daemon $T/sv_support $S/tauri.conf.json $A/Cargo.toml $S/Cargo.toml $A/Cargo.lock $A/deny.toml $A/THIRD-PARTY-NOTICES.md BACKLOG.md Cargo.toml Cargo.lock deny.toml crates docs scripts preview $A/templates"
for f in $($G ls-tree --name-only $H $T/ | grep -E '/(sv_|pk_|pr_)'); do paths="$paths $f"; done
n=0; bad=0
for p in $paths; do a=$($G rev-parse -q --verify "${M}:$p" 2>/dev/null); b=$($G rev-parse -q --verify "${H}:$p" 2>/dev/null)
  if [ -z "$a" ] || [ -z "$b" ]; then echo "ABSENT at M or H: $p ($a/$b)"; bad=$((bad+1)); continue; fi
  n=$((n+1)); [ "$a" = "$b" ] || { echo "DIFFERS: $p"; bad=$((bad+1)); }; done
echo "NOT-this-lane's: $n paths compared by object id, equal unless listed; problems $bad"
echo "--control absent path:"; $G rev-parse -q --verify "${H}:$A/THIRD-PARTY-NOTICES-x.md" ; echo "rev-parse exit $? (non-zero = refused, not hashed empty)"
echo "--control differing path:"; [ "$($G rev-parse ${M}:$S/src/tray.rs)" = "$($G rev-parse ${H}:$S/src/tray.rs)" ] || echo "tray.rs differs (control fired)"
echo "--count of sv_/pk_/pr_ entries:"; $G ls-tree --name-only $H $T/ | grep -c -E '/(sv_|pk_|pr_)'
