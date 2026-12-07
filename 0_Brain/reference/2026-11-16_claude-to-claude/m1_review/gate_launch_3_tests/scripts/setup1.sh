Q=/private/tmp/ql3-2f27833
$Q/scripts/cg.sh $Q/h $Q/tr $Q/logs/fetch_root.log fetch --locked; echo "fetch root $?"
$Q/scripts/cg.sh $Q/h $Q/tr $Q/logs/fetch_app.log fetch --locked --manifest-path apps/desktop/Cargo.toml; echo "fetch app $?"
$Q/scripts/cg.sh $Q/h $Q/tr $Q/logs/build_root.log build --manifest-path Cargo.toml --locked -p coagent-daemon -p coagent-cli -p coagent-hook -p coagent-mcp --bins; echo "root build $?"
ls -la $Q/tr/debug | grep -E 'coagent'
