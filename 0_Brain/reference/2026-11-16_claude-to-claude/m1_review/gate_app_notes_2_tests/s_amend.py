"""The second seat's corrections to its own verdict after reading the brief again; then the new evidence copies and the manifest."""
import hashlib, os, pwd, re, subprocess
Q = '/private/tmp/qa2n'; REV = '/Volumes/Laptop-DEV/FRIDAY/0_Brain/reference/2026-11-16_claude-to-claude/m1_review'
E = REV + '/gate_app_notes_2_tests'; V = REV + '/gate_APP_NOTES_2_verdict.md'
S = '/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/5_Project_History/STATUS_QA_APP_NOTES_2.md'
now = subprocess.run(['date', '+%F %T %Z'], capture_output=True, text=True).stdout.strip()
s = open(V, encoding='utf-8').read(); first = s.split('\n')[0]


def r(a, b):
    global s
    assert s.count(a) == 1, (a[:80], s.count(a))
    s = s.replace(a, b)


r("under ADDENDUM-1, at 17:18.", "under ADDENDUM-1, at 17:19:08.")
r("Work by the clock: 41 minutes, then about 43, of which about 16 were waits for the load.",
  f"Work by the clock: 41 minutes, then from 17:19:08 to {now[11:19]}, of which 15 minutes were waits for the load.")

tab = open(Q + '/logs/etable.md', encoding='utf-8').read().split('\n\nTimes written')[0].strip()
assert tab.count('\n| ') == 62 and tab.startswith('| log |'), tab.count('\n| ')
r("The run table, one row for each of 62 logs, is `etable.md` in the evidence folder (and STATUS 157-233). Every log's",
  "The run table, one row for each of its 62 logs (`<ls>` = the lane's STATUS; `<an3>` = its scratch folder; the times are the logs' own):\n\n" + tab + "\n\nEvery log's")

r("README block, `Q/h`:", "README block at `N3`, `apps/desktop/README.md:122-131` (lines 124-130 followed, `--offline` added), `Q/h`:")
r("- `ln_spawn_pc_console` and `pr_make_plugin_live` answer",
  "- No `panicked at` line. One warning, known before this round: `unused workspace dependency `rand_core``, from the root programs' build.\n- `ln_spawn_pc_console` and `pr_make_plugin_live` answer")
r("- `sv_end_restart` 7 of 7 and `sv_work_folder` 2 of 2 ok.",
  "- `sv_end_restart` 7 of 7 ok: `sv_end_restart_of_a_held_program`, `…_over_a_program_not_ours`, `…_over_an_adoptable_program`, `…_over_nothing_or_silence`, `sv_page_adopts_a_repeat_that_became_adoptable`, `sv_start_keeps_the_not_ours_line`, `sv_unchecked_program_that_is_not_stopped`. `sv_work_folder` 2 of 2 ok: `sv_work_folder_at_the_starts`, `sv_work_folder_rule`.")
r("the four new rows print `Some(Claude)`.", "the four new rows print `Some(Claude)`. Longest daemon socket path printed: 89 bytes, and 90 in the probe (the brief expected up to 93; the bound is 103).")

r("than the `.claude` rule those tests ask for.",
  "than the `.claude` rule those tests ask for. Each was run again alone in its mutant's own tree and target (light, nothing compiled; both trees first compared with `Q/ref`: the one edited file and the six build-output paths), and each is red again at the same line:\n\n"
  "| Run alone | Start, end | Result |\n|---|---|---|\n"
  "| AB-1, `pr_refusals` | 18:00:36, 18:00:49 | red at `pr_refusals.rs:212:22`, the link into `.claude`: `Link` instead of the `.claude` refusal |\n"
  "| AB-1, `pr_writes_confined` | 18:00:49, 18:00:50 | red at `pr_writes_confined.rs:153:5`: `Link` |\n"
  "| AB-2, `pr_refusals` | 18:00:50, 18:00:51 | red at `pr_refusals.rs:212:22`, `.CLAUDE`: `Missing` |")

r("The file as emitted removed every planted name each time.",
  "The file as emitted removed every planted name each time. The name whose OWN value holds the byte is removed here; the doc does not speak of it (a Note only).")
r("`mod.rs:1366, 1388, 1835` (read) | true |", "`mod.rs:1366, 1388, 1835` (read; (3) to (10) laid against the code a second time after the order was read again) | true |")

i = s.index("- Second seat: two of my reading commands"); j = s.index("\n", i)
s = s[:i] + ("- Second seat:\n"
  "  - **After its context was compacted it wrote STATUS (from QO1's result on) and a first text of this verdict BEFORE reading again what the brief's L202 names.** It then read all of it whole and corrected this text. That reading showed one step missing: the reds under AB-1 and AB-2 that their rows do not name had not been run again alone; they now are, with the same result. No grade changed.\n"
  "  - The lock step of (G), light, ran at 17:27:18 to 17:27:37, while QO2's build was going: against \"one run at a time\".\n"
  "  - It used `cd` twice, against \"never `cd`\": once to read, once into the evidence folder to check the manifest. It wrote some files by shell heredoc, against section 3.\n"
  "  - One script failed on a syntax error (`e_lane2.log`) and ran again under a new log name.\n"
  "  - After QO3's probe one `coagentd` of the probe's own was listed at 17:58:10; the probe had just sent it its stop, and the next listing showed nothing.") + s[j:]

i = s.index("- `gate_app_notes_2_tests/`: 138 files"); j = s.index("\n", i)
new = [(f'{Q}/logs/{f}', f) for f in ('alone_trees.log', 'alone_a1_refusals.log', 'alone_a1_confined.log', 'alone_a2_refusals.log', 'alone_left.log')]
new += [(f'{Q}/prog/{f}', 's_' + f) for f in ('alone.sh', 'amend.py')]
user = pwd.getpwuid(os.getuid()).pw_name.encode()
host = subprocess.run(['hostname', '-s'], capture_output=True).stdout.strip()
for p, n in new:
    d = open(p, 'rb').read()
    assert user not in d and host.lower() not in d.lower() and not any(c < 9 for c in d), n
    with open(f'{E}/{n}', 'xb') as f:
        f.write(d)
files = [x for x in sorted(os.listdir(E)) if x != 'MANIFEST.sha256']
s = s[:i] + f"- `gate_app_notes_2_tests/`: {len(files)} files and `MANIFEST.sha256`: the logs, the tables and the programs (`s_*`) of both seats. Over 5 MB: none." + s[j:]
s = s.rstrip('\n') + ("\n- Targets in `Q` (`du -sh`): `th` 1.4G, `thr` 313M, `tm1` `tm3` `ta1` `ta2` `ta3` `to1r` `to2` `to3` 1.2G each, `tbm1p` `tp1` `tp2` `tp3` `tpf` 1.0G each, "
  "`to1` 292M (the cut build, used by nothing).\n")
assert s.split('\n')[0] == first and '@@' not in s
open(V, 'w', encoding='utf-8').write(s)
with open(E + '/MANIFEST.sha256', 'w') as f:
    for x in files:
        f.write(hashlib.sha256(open(f'{E}/{x}', 'rb').read()).hexdigest() + '  ' + x + '\n')
bad = [l for l in open(E + '/MANIFEST.sha256') if hashlib.sha256(open(E + '/' + l[66:].strip(), 'rb').read()).hexdigest() != l[:64]]
assert not bad and first.startswith('VERDICT: GO WITH NOTES — head e87103b')
left = subprocess.run(['pgrep', '-fl', '/private/tmp/qa2[n]/'], capture_output=True, text=True).stdout
left = [l for l in left.split('\n') if l and str(os.getpid()) != l.split()[0] and 'amend.py' not in l]
print('files', len(files), 'manifest bad', len(bad), 'processes left', left)
assert not left
with open(S, 'a', encoding='utf-8') as f:
    f.write(f'''
**The reds AB-1 and AB-2's rows do not name, run again alone** (18:00:36 to 18:00:51, logs alone_*; trees compared first: `checks.rs` and the six gen paths; nothing compiled; no leftover): AB-1 `pr_refusals` red at :212:22, `pr_writes_confined` red at :153:5; AB-2 `pr_refusals` red at :212:22. The same lines as in the whole suites: the grades stand.
Corrections: QO3's anchor is `service/mod.rs:1505` (`copy_o3.log`), not 1504. Waits for the load: three, 15 minutes. Slips of the second seat beyond the one above: the lock step ran during QO2's build; `cd` used twice; some files written by heredoc.
Targets, `du -sh`: th 1.4G; thr 313M; tm1, tm3, ta1, ta2, ta3, to1r, to2, to3 1.2G each; tbm1p, tp1, tp2, tp3, tpf 1.0G each; to1 292M. `Q` 17G.
The verdict was corrected after the re-reading; evidence {len(files)} files and the manifest, re-read: 0 bad. `pgrep` shows nothing of mine. {now}
Fixed: nothing (a check changes no code). Deferred: the BACKLOG line and the notes the verdict gives. Open: none.

VERDICT WRITTEN: {first}
''')
