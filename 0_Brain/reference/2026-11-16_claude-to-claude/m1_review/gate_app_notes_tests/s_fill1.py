# fill1.py: the parts that do not wait for (T1) at M or (G)
import json,re
Q='/private/tmp/qapn-6c2db79/'
rd=lambda n:open(Q+n,encoding='utf8').read()
def wr(n,t): open(Q+n,'w',encoding='utf8').write(t)
f=rd('findings.md')
f=f.replace('@REASON2@','''2. **N2 (RULED 2 (e)): the rule that refuses a folder by the name `.claude` has no test.** `src/service/workfolder.rs:171`, the half `checks::forbidden(work, env).is_err()`. The lane brief's W1 (4) orders it. The code does it. With that half taken out (mutant BM-1), all 21 tests of the six files that reach the rule stay green, and `<an ordinary folder>/.claude/w` is then accepted, where `H` refuses it: one answer of 82 changed.
   - Reproduction: `diff /private/tmp/qapn-6c2db79/lf/answers.tsv /private/tmp/qapn-6c2db79/lf2/answers.tsv` (`H`, then the mutant).
   - Fix in words: one row in `sv_work_folder_rule`: a folder inside one named `.claude` (and one in other letters) that lies outside the home and outside `CLAUDE_CONFIG_DIR`, expected `Claude`; show it red with the half taken out.

3. **N2 (RULED 2 (e)): End's restart over a program that is not the app's own has no test.** `src/service/mod.rs:1505-1507`, the return when `found` answers false. The lane brief (:60) orders "else the not-ours line", and nothing started. The code does it. With the return taken out (mutant BM-3), all 14 tests of the five files stay green; with a stranger answering at the name after End, `H` says `RunningOutsideUnchecked` and the mutant says `SessionOff`, so the owner would be told the session is simply off while an unknown program answers.
   - Reproduction: `grep '^QA' /private/tmp/qapn-6c2db79/m_pe.log /private/tmp/qapn-6c2db79/m_y3p.log` (`H`, then the mutant; the probe is in STATUS).
   - Fix in words: one more row in `tests/sv_end_restart.rs`: the held program gone and a program that is not adoptable at its name when End's restart looks; expected the not-ours line, nothing started, nothing sent to it but the status request; show it red with the return taken out.''')
f=re.sub(r'(?m)^([3-6])\. (`)',lambda m:f'{int(m.group(1))+1}. {m.group(2)}',f)
f=f.replace('@MUTMAJOR@\n','').replace('@MUTMINOR@\n','')
f=f.replace('**Notes**\n','**Notes**\n\n- Mutant Y-NR (the data step no longer asks whether the app holds a relay) survives and is EQUIVALENT: the relay is set only at `service/mod.rs:1366`, reached from Start session (refused at :1182 once the service is done) and from the relay watcher (returns at :1388 then); the uninstall takes the relay and marks the service done, for good, before the data step.',1)
f=f.replace('the words of Major 3','the words of Major 4')
f+='''- C9. The lane brief (:60) orders the not-ours line at End's restart and lists rows a, b, c and silence, none for that line; W1 (4) orders the `.claude` name and lists no row for it.
'''
wr('findings.md',f)
i=rd('items.md')
for k,v in {'XS1':'row a and d seen red by me','XU1':'row o seen red by me','XW1':'`_at_the_starts` seen red by me','XB1':'both tests seen red by me','Y1':'mutant survives, equivalent','Y2':'NO ROW, graded N2 in (M)','Y3':'NO ROW, graded N2 in (M)'}.items():
    assert i.count('@'+k+'@')==1,k; i=i.replace('@'+k+'@',v)
wr('items.md',i)
h=rd('verdict_head.md')
h=h.replace('@MUTROWS@','''| X-W1, the starts without the rule | 13:29:56, 13:30:31 | red: `sv_work_folder.rs:264` "app start": `Running`, wanted `WorkFolderMissing` | killed |
| Y-NR (mandatory), the held-relay leg | 13:31:35, 13:32:57 | 4 tests green | survives; EQUIVALENT, RULED 2 (d), Note |
| BM-1 (mine), the `.claude` name | 13:33:20, 13:33:59; its input 13:35:59, 13:36:31 | 21 tests green; the input moves the answer from `Claude` to accepted | survives: N2, RULED 2 (e) |
| BM-3 (mine), the return after `found` = false | 13:39:10, 13:42:14; input at `H` 13:45:32, 13:46:33; in the mutant 13:47:09, 13:48:00 | 14 tests green; the input moves the line from `RunningOutsideUnchecked` to `SessionOff` | survives: N2, RULED 2 (e) |''')
h=h.replace('@MUTTEXT@','''All four of the lane's red controls that I was told to make again fired, each at a line that checks the property. Y-EX, Y-DD, Y-8A and Y-RS were not made (three of my own at most). The two reds I looked for and did not find are rows the orders did not list either (finding C9).''')
h=h.replace('@BLUF1@','one sentence that promises more than the code does, and two ordered behaviours that work but that no test holds. All three are small fixes.')
h=h.replace('@STOPQ8@','Friday answered it at 13:34 (ADDENDUM-1 of this check): graded by its table, three Minors in one finding, not N1.')
h=h.replace('@BLINDNOTE@','The readings of my list that a run later confirmed: BL-1, BL-3 and BL-8 (w1, w2, w3).')
h=h.replace('@WEIGHD@','Green at `H`. The four controls made again fired; Y-NR is equivalent; two ordered behaviours have no test that holds them.')
h=h.replace('**(f) The words.** One sentence claims too much, two are false in a corner, the rest hold.','**(f) The words.** One sentence claims too much (N4), four are false in a corner (Major), one is wider than the code (Minor), the rest hold.')
h=h.replace('13, hold. 14: below.','13 hold. 14: below.')
h=h.replace('\n@@FIND@@','''- **What the orders asked that the head may not do:** L13 (a): no test skips for want of the other two programs, so two are enough. S5 (c) and N-11: untested by ruling. The scratch's real-path assertion: there. M4: both Unicode directions are rows. N8: the test's rule is compared with `never_passed` and with the file's run. R-6: both lines are there. The letter-case row prints which kind of disk it met. Rows whose only control is a copy: X-S1's was ordered so; the rest are finding C7.
- **The findings seeded against the coordinator:** LaunchAgents confirmed (C6); the two wizard sentences confirmed (C8); controls living only in copies confirmed (C7); the real launch cannot be replaced by this check, confirmed; "a sub-folder of `/private/tmp` accepted" holds only for a home outside it, confirmed by my rows (`/private/tmp` is AboveHome for my throwaway home, and a sibling folder under it is accepted).

@@FIND@@''')
h=h.replace('its environment, by NAME only, holds none','its environment, by NAME only (`ps -wwE -o command= -p <pid>` piped at once into `/usr/bin/grep -c -i -E \'^ ?(anthropic_|claude_config_dir=|claudecode=|claude_code_entrypoint=)\'` after `/usr/bin/grep -o -E \'(^| )[A-Za-z_][A-Za-z0-9_]*=\'`; not shown to work on this macOS), holds none')
h=h.replace('are there (control: the window\'s login shell)','are there, about as many names as the last launch\'s 27 (control: the same counts on the window\'s login shell)')
h=h.replace('@NOTMORE@','''- A Save between the two settings reads of one start; the uninstall's condition (iii) and its "a program answers" leg at the data step.
- Cut under RULED 1: nothing.''')
h=h.replace('@SLIPS@','''- After a second compaction (about 13:26) I again ran and wrote before re-reading the brief; re-read whole by 13:46:59, nothing had to change.
- STATUS said at 13:42:20 that I had signalled a leftover program; it had ended by itself (corrected beside the line).
- A wait loop of mine failed at 13:42 and nothing ran in it.''')
wr('verdict_head.md',h)
o=rd('owner.md')
o=o.replace('that is the main thing to correct.','that has to be corrected before this lands. Two other things work today but have no test to keep them working, and need one first.')
wr('owner.md',o)
print(re.findall(r'@[A-Z0-9]+@',h+f+i+o))
