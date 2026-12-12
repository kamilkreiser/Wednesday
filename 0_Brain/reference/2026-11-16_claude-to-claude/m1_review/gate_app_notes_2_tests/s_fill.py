p='/private/tmp/qa2n/prog/verdict_body.md'; s=open(p,encoding='utf-8').read().lstrip('\n')
def r(a,b,n=1):
    global s; assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
r('@@O_ROWS@@','''| QO1 (mine) | the name counts only for the folder itself or its direct parent, `workfolder.rs:173` | 17:20:52; 17:22:25 to 17:26:55 | 186/0 | survives: Note |
| QO2 (mine) | any name that begins `.claude` is refused, `checks.rs:274` | 17:27:17; 17:28:08 to 17:32:31 | 186/0 | survives: Note |
| QO3 (mine) | a program with the recorded pid is taken as the app's own with no other check, `service/mod.rs:1505` | 17:32:52; 17:33:39 to 17:38:15 | 186/0 | survives: Note |''')
r('@@PROBES@@','''All three of mine were written down as "survives" before they ran. **The probes** (the file `Q/pf` ran at `N3`, byte-identical, in a copy of each mutant; built 17:38:37 to 17:57:42 behind the slot rule; `probecmp.log`):

| Copy | Run | Answers unlike `N3`'s |
|---|---|---|
| BM-1, the row probe | 17:48:13 to 17:48:18 | all four rows `None` where `N3` says `Some(Claude)`, so **each row holds BM-1 on its own**; 7 more `.claude` rows of mine too |
| QO1 | 17:48:18 to 17:48:20 | `.ClAuDe/a/b`, `.claude/a/b`, `.claude/a/b/c/d`: `None`, refused at `N3` |
| QO2 | 17:57:49 to 17:57:50 | `.claude-old/w`, `.claude.json/w`, `.claude-notes/w`: refused, accepted at `N3` |
| QO3 | 17:57:50 to 17:58:10 | the saved work folder changed between End's look and the restart's: `SessionOff` with the program held; `N3`: `RunningOutsideUnchecked`, none held |

None of the three is equivalent. `N3` answers rightly in each; what is missing is a test.''')
r('@@W8@@','(run)'); r('@@ROWPROBE@@','Each of the four rows also goes red under BM-1 on its own, by the row probe.')
r('@@ROWPROBE2@@','They did show each of the four rows holding BM-1 on its own.')
r('@@O_NOTES@@','''- No test holds the `.claude` rule two or more folders deep (QO1). Input: a work folder `<x>/.claude/a/b`. Fix: one more row in `sv_work_folder_rule`, expected `Claude`.
- No test holds that a folder whose name only begins with `.claude` is accepted (QO2). Input: `<x>/.claude-notes/w`. Fix: one more row, expected `None`.
- No test holds End's restart over the app's own program when the saved settings have changed since End's look (QO3). Input: the probe `zz_end_other_settings`. Fix: one more row in `tests/sv_end_restart.rs`, expected the not-ours line and nothing held.
  These three are older code, for the next lane (RULED 3). Reproduction: `/usr/bin/python3 -B /private/tmp/qa2n/prog/probecmp.py`.''')
r('@@SLIPS@@','After QO3\'s probe one `coagentd` of the test\'s own was still listed at 17:58:10; the probe had just sent it its stop, and the next listing showed nothing.')
r("- Second seat: two of my own reading commands held a `cd` or a variable of that name, against \"never `cd`\"; nothing was written or run elsewhere.","- Second seat: two of my reading commands used `cd`, against \"never `cd`\" (the first before I had read that rule); nothing was written there.")
r("read every result below from its log, and ran again the one build that had been cut.","read every result below from its log, and ran again the one build that had been cut. Work by the clock: 41 minutes, then about 50, of which about 17 were waits for the load.")
open(p,'w',encoding='utf-8').write(s); import re; print('tokens left',re.findall(r'@@\w+@@',s))
