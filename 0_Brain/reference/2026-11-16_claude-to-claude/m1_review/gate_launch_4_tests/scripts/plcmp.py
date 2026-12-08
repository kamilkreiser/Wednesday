# plcmp.py <ev2 rows dir> <row>... : (PL) comparer. PLAN_WAITS_TEXT read by program from words.rs at H (Q/h).
import json, sys, re
Q = '/private/tmp/ql4-d3f9f3f'
w = open(Q + '/h/apps/desktop/src-tauri/src/launch/words.rs').read()
m = re.findall(r'pub const PLAN_WAITS_TEXT: &str = "([^"]*)";', w)
assert len(m) == 1
WAITS = m[0]
print('PLAN_WAITS_TEXT at H:', repr(WAITS))
EV = sys.argv[1]
PARTS = ['claude', 'work_folder', 'addon', 'program', 'plan']
def checks(p):
    r = json.load(open(p))
    return r, [s for s in r['steps'] if 'check' in s], [s for s in r['steps'] if 'start' in s]
for n in sys.argv[2:]:
    r, cs, ss = checks(f'{Q}/rows/{n}/result.json')
    dv = json.load(open(f'{Q}/rows/{n}/drive.json'))
    try:
        r0, cs0, ss0 = checks(f'{EV}/{n}/result.json')
    except FileNotFoundError:
        r0, cs0, ss0 = None, [], []
    # F(home) created or changed (listing rows under .../CoAgent/launch)
    def launch_rows(lst):
        out = {}
        for root, rows in lst.items():
            for row in rows:
                rel = bytes.fromhex(row[0])
                if b'CoAgent/launch' in rel: out[rel] = row
        return out
    lb, la = launch_rows(r['before']), launch_rows(r['after'])
    print(f'== {n}: checks={len(cs)} starts={len(ss)} opener_calls={len(dv["open"])} file_runs={len(dv.get("fo_run", []))} launch_before={len(lb)} launch_after={len(la)} launch_changed={lb != la}')
    for i, c in enumerate(cs):
        cc = c['check']
        line = {k: (cc[k]['ok'], cc[k]['lines']) for k in PARTS}
        others = all(cc[k]['ok'] for k in PARTS[:4])
        plan_ok, plan_lines = line['plan']
        print(f'  check{i}: ready={cc["ready"]} others_ok={others}')
        for k in PARTS: print(f'    {k}: ok={line[k][0]} lines={line[k][1]}')
        if i < len(cs0):
            c0 = cs0[i]['check']
            same = {k: (c0[k]['ok'], c0[k]['lines']) == line[k] for k in PARTS}
            q2 = lambda s: s.replace('ql3-2f27833', 'ql4-d3f9f3f').replace('/rows/' , '/rows/')
            same_norm = {k: (c0[k]['ok'], [q2(x) for x in c0[k]['lines']]) == line[k] for k in PARTS}
            print(f'    vs H0 (ev2) equal per part (folder name normalised): {same_norm}; H0 ready={c0["ready"]}; H0 plan={c0["plan"]}')
        verdict = []
        if not others and plan_ok: verdict.append('FAIL: OK plan under a blocked part')
        if not others and plan_lines == ['Ready to start.']: verdict.append('FAIL: Ready to start. under a blocked part')
        if others and cc['ready'] != plan_ok: verdict.append('FAIL: ready != plan.ok with others OK')
        print('    grade:', verdict or 'ok')
    for i, s in enumerate(ss):
        print(f'  start{i}: ok={s["ok"]} answer={s["start"]}')
        if i < len(ss0): print(f'    H0 start{i}: {ss0[i]["start"]}')
