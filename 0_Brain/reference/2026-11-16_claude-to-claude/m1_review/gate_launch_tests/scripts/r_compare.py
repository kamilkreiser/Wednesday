# R7: compare R2a with R7 on the graded keys; report the not-graded ones apart (names only).
import json
L='/private/tmp/ql2-68cd610/L'
a=json.load(open(L+'/r_record_R2a.json')); b=json.load(open(L+'/r_record_R7.json'))
G=['.claude/settings.json','.claude/settings.local.json','plugins_listing_sha256','launchagents_sha256','real_CoAgent_exists','real_CoAgent_listing_sha256']
for k in G: print('GRADED', k, 'SAME' if a[k]==b[k] else f'CHANGED {a[k]} -> {b[k]}')
print('NOT GRADED .claude.json', 'same' if a['.claude.json']==b['.claude.json'] else 'changed (hash only recorded)')
print('NOT GRADED new top-level names under ~/.claude:', sorted(set(b['claude_top_names'])-set(a['claude_top_names'])))
print('pids named claude new:', sorted(set(b['pids_named_claude'])-set(a['pids_named_claude'])), 'plugin-dir now:', b['pids_plugin_dir'])
