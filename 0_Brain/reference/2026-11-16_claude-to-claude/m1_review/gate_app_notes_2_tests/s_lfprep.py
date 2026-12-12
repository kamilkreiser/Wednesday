"""Folders, the stand-in, and the row tables with their expected answers, for cells (L) and (F). Run once."""
import os
Q = '/private/tmp/qa2n'; L = Q + '/lf'; W = Q + '/w'; D = '/System/Volumes/Data'
mk = lambda p: os.makedirs(p, exist_ok=True)
for d in (L, L + '/rec', L + '/out', L + '/plug'): mk(d)
# --- the stand-in
open(L + '/claude', 'w').write(f'#!/bin/sh\n/usr/bin/env -0 > {L}/rec/env\n/bin/pwd -P > {L}/rec/pwd\nexit 0\n'); os.chmod(L + '/claude', 0o755)
# --- (L): one work folder per swap
emit = []
for n in ('base', 'sx', 'real', 'gone', 'cut', 'sxe', 'gonee'): mk(f'{L}/wk/{n}'); emit.append((n, f'{L}/wk/{n}'))
for n in ('upl', 'upr'): mk(f'{L}/wk/{n}/up/w'); emit.append((n, f'{L}/wk/{n}/up/w'))
mk(L + '/other/w')
open(L + '/emit.tsv', 'w').write(''.join(f'{L}/out/{n}.command\t{L}/claude\t{L}/plug\t{w}\n' for n, w in emit))
# --- (F): the test's world
H = W + '/users/home'; CO = H + '/Library/Application Support/CoAgent'; C = W + '/elsewhere/cfg'
for d in (CO + '/data', H + '/.claude/projects/x', C + '/projects', H + '/Documents/code', W + '/ordinary', W + '/byname/.claude/w', W + '/byname2/.CLAUDE/w',
          W + '/v/.claude-old/w', W + '/v/x.claude/w', W + '/v/.claude.json/w', W + '/v/.claude-notes/w', W + '/v2/.ClAuDe/a/b', W + '/v3/.Claude/w', W + '/deep/.claude/a/b', W + '/deep/.claude/a/b/c/d',
          W + '/plain/w', W + '/named', W + '/proj/.claude', W + '/proj/src'): mk(d)
os.symlink(W + '/byname2/.CLAUDE', W + '/bylink'); os.symlink(W + '/plain', W + '/named/.claude'); os.symlink(W, Q + '/wlink')
R = [  # name, work, HOME, CLAUDE_CONFIG_DIR, expected, what it stands for
 ('row96', W + '/byname/.claude/w', H, C, 'Some(Claude)', 'the test\'s row'),
 ('row97', W + '/byname2/.CLAUDE/w', H, C, 'Some(Claude)', 'the test\'s row'),
 ('row98', W + '/byname/.claude', H, C, 'Some(Claude)', 'the test\'s row'),
 ('row99', W + '/bylink/w', H, C, 'Some(Claude)', 'the test\'s row'),
 ('suffix-old', W + '/v/.claude-old/w', H, C, 'None', 'R2 variant: only begins with the name'),
 ('prefix-x', W + '/v/x.claude/w', H, C, 'None', 'R2 variant: only ends with the name'),
 ('dotjson', W + '/v/.claude.json/w', H, C, 'None', 'mine'),
 ('notes', W + '/v/.claude-notes/w', H, C, 'None', 'QO2\'s input'),
 ('mixed-deep', W + '/v2/.ClAuDe/a/b', H, C, 'Some(Claude)', 'R2 variant: mixed case, depth 2'),
 ('mixed-1', W + '/v3/.Claude/w', H, C, 'Some(Claude)', 'mine'),
 ('deep-2', W + '/deep/.claude/a/b', H, C, 'Some(Claude)', 'QO1\'s input'),
 ('deep-4', W + '/deep/.claude/a/b/c/d', H, C, 'Some(Claude)', 'mine'),
 ('data-disk', D + W + '/byname/.claude/w', H, C, 'Some(Claude)', 'the data disk\'s spelling'),
 ('named-link', W + '/named/.claude/w', H, C, 'Some(Claude)', 'a link NAMED .claude to an ordinary folder'),
 ('last-link', W + '/named/.claude', H, C, 'Some(NotAFolder)', 'the link itself'),
 ('plain', W + '/plain/w', H, C, 'None', 'control: the same folder by its own name'),
 ('no-home', W + '/byname/.claude/w', '-', '-', 'Some(Claude)', 'no HOME, no CLAUDE_CONFIG_DIR'),
 ('holds-claude', W + '/proj', H, C, 'None', 'a project that holds a .claude'),
 ('beside', W + '/proj/src', H, C, 'None', 'beside a .claude'),
 ('ordinary', W + '/ordinary', H, C, 'None', 'control'),
 ('case-home', Q + '/W/USERS/HOME', H, C, 'Some(Home)', 'README: another letter case'),
 ('case-cfg', W + '/ELSEWHERE/CFG', H, C, 'Some(Claude)', 'README: another letter case'),
 ('case-coagent', H + '/library/application support/coagent', H, C, 'Some(CoAgent)', 'README: another letter case'),
 ('link-home', Q + '/wlink/users/home', H, C, 'Some(Home)', 'README: a link in a folder above'),
 ('link-cfg', Q + '/wlink/elsewhere/cfg/projects', H, C, 'Some(Claude)', 'README: a link in a folder above'),
 ('link-coagent', Q + '/wlink/users/home/Library/Application Support/CoAgent', H, C, 'Some(CoAgent)', 'README: a link in a folder above'),
]
open(L + '/rules.tsv', 'w').write(''.join('\t'.join((n, w, h, c, CO)) + '\n' for n, w, h, c, *_ in R))
open(L + '/rules_want.tsv', 'w').write(''.join(f'{n}\t{e}\n' for n, _, _, _, e, _ in R))
Y = [('M-a unset', H, '-'), ('M-c usual parent, other name', H, H + '/Library/Application Support/CoAgent/elsename'), ('M-d through a link', H, Q + '/wlink/users/home/Library/Application Support/CoAgent/data'),
     ('M-d other letter case', H, H + '/library/application support/coagent/data'), ('M-d with ..', H, H + '/Library/Application Support/CoAgent/x/../data'), ('M-e elsewhere', H, W + '/ordinary/data'),
     ('M-f relative data', H, 'data'), ('M-f relative a/data', H, 'a/data'), ('M-g root', H, '/')]
open(L + '/layout.tsv', 'w').write(''.join('\t'.join(y) + '\n' for y in Y))
with open(L + '/expect_f.md', 'w') as f:
    f.write('\n### (F) rows and expected answers at N3 (before the run)\nHOME = Q/w/users/home, CLAUDE_CONFIG_DIR = Q/w/elsewhere/cfg, `<CoAgent>` in that home. Under BM-1 (copy `Q/bm1p`) rows 96 to 99 are expected `None`, each.\n\n| row | folder | expected | stands for |\n|---|---|---|---|\n')
    for n, w, h, c, e, t in R: f.write(f'| {n} | {w.replace(Q, "Q")} | {e} | {t} |\n')
print('rows', len(R))
