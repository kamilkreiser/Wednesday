
### (F) rows and expected answers at N3 (before the run)
HOME = Q/w/users/home, CLAUDE_CONFIG_DIR = Q/w/elsewhere/cfg, `<CoAgent>` in that home. Under BM-1 (copy `Q/bm1p`) rows 96 to 99 are expected `None`, each.

| row | folder | expected | stands for |
|---|---|---|---|
| row96 | Q/w/byname/.claude/w | Some(Claude) | the test's row |
| row97 | Q/w/byname2/.CLAUDE/w | Some(Claude) | the test's row |
| row98 | Q/w/byname/.claude | Some(Claude) | the test's row |
| row99 | Q/w/bylink/w | Some(Claude) | the test's row |
| suffix-old | Q/w/v/.claude-old/w | None | R2 variant: only begins with the name |
| prefix-x | Q/w/v/x.claude/w | None | R2 variant: only ends with the name |
| dotjson | Q/w/v/.claude.json/w | None | mine |
| notes | Q/w/v/.claude-notes/w | None | QO2's input |
| mixed-deep | Q/w/v2/.ClAuDe/a/b | Some(Claude) | R2 variant: mixed case, depth 2 |
| mixed-1 | Q/w/v3/.Claude/w | Some(Claude) | mine |
| deep-2 | Q/w/deep/.claude/a/b | Some(Claude) | QO1's input |
| deep-4 | Q/w/deep/.claude/a/b/c/d | Some(Claude) | mine |
| data-disk | /System/Volumes/DataQ/w/byname/.claude/w | Some(Claude) | the data disk's spelling |
| named-link | Q/w/named/.claude/w | Some(Claude) | a link NAMED .claude to an ordinary folder |
| last-link | Q/w/named/.claude | Some(NotAFolder) | the link itself |
| plain | Q/w/plain/w | None | control: the same folder by its own name |
| no-home | Q/w/byname/.claude/w | Some(Claude) | no HOME, no CLAUDE_CONFIG_DIR |
| holds-claude | Q/w/proj | None | a project that holds a .claude |
| beside | Q/w/proj/src | None | beside a .claude |
| ordinary | Q/w/ordinary | None | control |
| case-home | Q/W/USERS/HOME | Some(Home) | README: another letter case |
| case-cfg | Q/w/ELSEWHERE/CFG | Some(Claude) | README: another letter case |
| case-coagent | Q/w/users/home/library/application support/coagent | Some(CoAgent) | README: another letter case |
| link-home | Q/wlink/users/home | Some(Home) | README: a link in a folder above |
| link-cfg | Q/wlink/elsewhere/cfg/projects | Some(Claude) | README: a link in a folder above |
| link-coagent | Q/wlink/users/home/Library/Application Support/CoAgent | Some(CoAgent) | README: a link in a folder above |
