# QA-DAEMON-LEFTOVERS probes. usage: python3 -B p.py <bindir> <tagprefix> <probe> [...]
# Prints one JSON line per observation ("OBS {...}") plus readable lines. Expected answers are in STATUS.
import json, os, socket, subprocess, sys, threading, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *

BIN, TAG, WHICH = sys.argv[1], sys.argv[2], sys.argv[3:]
AW = None


def obs(**k):
    print('OBS ' + json.dumps(k, sort_keys=True), flush=True)


def st_summary(d):
    s = d.status()
    sess = s.get('session')
    return {'pairing': s.get('pairing'), 'restored': (sess or {}).get('restored', 'ABSENT') if sess else 'NO-SESSION',
            'connected': (sess or {}).get('connected'), 'ended': (sess or {}).get('ended'), 'kp': kp(s)}


def kp_check(d, role, extra_ok=()):
    s = d.status()
    idle, sess, conv = AW
    want = sorted(set(sess + (conv if role == 'convener' and s.get('relay', {}).get('relay_pid') else [])))
    got = kp(s)
    return {'missing': sorted(set(want) - set(got)), 'added': sorted(set(got) - set(want))}


def end_twice(d, label):
    l1, _ = d.ctl('end')
    s1 = st_summary(d)
    l2, _ = d.ctl('end')
    s2 = st_summary(d)
    obs(probe='end', state=label, end1=l1, end2=l2, status1={k: s1[k] for k in ('pairing', 'restored', 'ended')},
        status2={k: s2[k] for k in ('pairing', 'restored', 'ended')})


def p_end():
    e = Env(BIN, TAG + 'e1')
    try:
        a = e.daemon('a')
        end_twice(a, 'fresh')
        a.ctl('invite', {})
        end_twice(a, 'waiting_invite(convener)')
        a.ctl('invite_code', {})
        end_twice(a, 'waiting_invite_code(convener)')
    finally:
        e.cleanup()
    # joiner waiting: the inviter's engine stopped after its invitation (its relay runs)
    for code in (False, True):
        e = Env(BIN, TAG + ('e2' if not code else 'e3'))
        try:
            a = e.daemon('a'); b = e.daemon('b')
            if code:
                _, inv = a.ctl('invite_code', {}); r = inv['result']; args = {'code': r['code'], 'relay_url': r['relay_url']}; cmd = 'join_code'
            else:
                _, inv = a.ctl('invite', {}); args = {'blob': inv['result']['line']}; cmd = 'join'
            sig(a.p.pid, '-STOP')
            res = {}
            th = threading.Thread(target=lambda: res.update(j=b.ctl(cmd, args, timeout=40)[0]))
            th.start(); time.sleep(3)
            pend = b.status().get('pairing')
            t0 = now(); l1, _ = b.ctl('end', timeout=30); dt = now() - t0
            s1 = st_summary(b)
            l2, _ = b.ctl('end')
            th.join(45)
            sig(a.p.pid, '-CONT')
            obs(probe='end', state=f'waiting_{cmd}(joiner, inviter engine stopped)', pairing_before=pend, end1=l1,
                end1_s=round(dt, 2), end2=l2, status1={k: s1[k] for k in ('pairing', 'restored', 'ended')},
                join_reply=res.get('j'))
        finally:
            e.cleanup()
    # live session, convener ends; joiner sees the peer's end
    e = Env(BIN, TAG + 'e4')
    try:
        a = e.daemon('a', ['--keep-relay-identity']); b = e.daemon('b')
        pair(a, b); wait_until(lambda: connected(a) and connected(b), 30)
        obs(probe='kp', state='live paired-in-this-life', convener=kp_check(a, 'convener'), joiner=kp_check(b, 'joiner'),
            restored_a=st_summary(a)['restored'], restored_b=st_summary(b)['restored'])
        end_twice(a, 'live(convener)')
        wait_until(lambda: (b.status().get('session') or {}).get('ended') is True, 30)
        end_twice(b, 'peer-ended(joiner)')
        # combined state (RULED 8): an ended session + a new invite / invite_code
        li, _ = a.ctl('invite', {})
        lc_s = st_summary(a)
        le, _ = a.ctl('end')
        lic, _ = a.ctl('invite_code', {})
        lec, _ = a.ctl('end')
        obs(probe='combined', invite=li[:200], pairing_after_invite=lc_s['pairing'], end_after_invite=le,
            invite_code=lic[:120] if '"ok":false' in lic else '(ok; code withheld)', end_after_invite_code=lec,
            status_after=st_summary(a)['pairing'])
        # restored ENDED session at start
        a.term(); a.start()
        s = st_summary(a)
        obs(probe='restored', state='restored ended (convener)', restored=s['restored'], pairing=s['pairing'], ended=s['ended'])
        end_twice(a, 'restored ended (convener)')
    finally:
        e.cleanup()
    # live session, joiner ends first
    e = Env(BIN, TAG + 'e5')
    try:
        a = e.daemon('a'); b = e.daemon('b')
        pair(a, b); wait_until(lambda: connected(a) and connected(b), 30)
        end_twice(b, 'live(joiner ends first)')
        wait_until(lambda: (a.status().get('session') or {}).get('ended') is True, 30)
        end_twice(a, 'peer-ended(convener)')
    finally:
        e.cleanup()
    # restored live, both roles
    e = Env(BIN, TAG + 'e6')
    try:
        a = e.daemon('a', ['--keep-relay-identity']); b = e.daemon('b')
        pair(a, b); wait_until(lambda: connected(a) and connected(b), 30)
        b.term(); b.start()
        w = wait_until(lambda: connected(a) and connected(b), 60)
        sb = st_summary(b); sa = st_summary(a)
        obs(probe='restored', state='restored live (joiner restarted)', relinked_s=w, restored_b=sb['restored'],
            restored_a=sa['restored'], pairing_b=sb['pairing'], kp_b=kp_check(b, 'joiner'), kp_a=kp_check(a, 'convener'))
        a.term(); a.start()
        w = wait_until(lambda: connected(a) and connected(b), 60)
        sa = st_summary(a)
        obs(probe='restored', state='restored live (convener restarted)', relinked_s=w, restored_a=sa['restored'],
            pairing_a=sa['pairing'], kp_a=kp_check(a, 'convener'))
        end_twice(a, 'restored live (convener)')
        end_twice(b, 'restored, peer-ended (joiner)')
    finally:
        e.cleanup()


def stuck_stop(how, zombie=False, stopped=True):
    e = Env(BIN, TAG + {'end': 'o1', 'shutdown': 'o2', 'term': 'o3'}[how] + ('z' if zombie else '') + ('' if stopped else 'n'))
    try:
        sib = e.relay()
        a = e.daemon('a'); b = e.daemon('b')
        pair(a, b); wait_until(lambda: connected(a) and connected(b), 30)
        s = a.status(); rp = s['relay']['relay_pid']; gp = s['relay']['guard_pid']
        zinfo = None
        if stopped:
            sig(gp, '-STOP')
        if zombie:
            sig(rp, '-KILL'); time.sleep(0.3)
            zinfo = {'ps_stat': pstat(rp), 'kill0_exit0': alive(rp)}
        t0 = now()
        if how == 'end':
            line, _ = a.ctl('end', timeout=30); dt = now() - t0
            r_at = alive(rp)
            exit_s = None
        else:
            if how == 'shutdown':
                line, _ = a.ctl('shutdown', timeout=30)
            else:
                a.p.send_signal(15); line = 'SIGTERM'
            exit_s = a.wait_exit(t0, 15); dt = exit_s
            r_at = alive(rp)
        time.sleep(0.5)
        r_05 = alive(rp)
        stop_lines = [l for l in a.log().splitlines() if 'relay guard stopped' in l or 'not confirmed within 8 s' in l]
        obs(probe='item1', how=how, guard_stopped=stopped, zombie_before=zinfo, reply=line[:80],
            stop_or_exit_s=round(dt, 3) if dt else None, relay_alive_at_reply_or_exit=r_at, relay_alive_500ms=r_05,
            relay_ps=pstat(rp), guard_alive=alive(gp), sibling_alive=sib.p.poll() is None, stop_lines=stop_lines)
    finally:
        e.cleanup()


def p_item1():
    for how in ('end', 'shutdown', 'term'):
        stuck_stop(how)
    for how in ('end', 'shutdown', 'term'):
        stuck_stop(how, zombie=True)
    stuck_stop('end', stopped=False)


def hold_port(port, secs, box):
    s = socket.socket(); s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    s.bind(('127.0.0.1', port)); s.listen(1)
    box['bound'] = now()
    def rel():
        time.sleep(secs); s.close(); box['released'] = now()
    t = threading.Thread(target=rel); t.start(); return t


def saved_restart(hold, tag, term_at=None):
    e = Env(BIN, TAG + tag)
    try:
        a = e.daemon('a', ['--keep-relay-identity']); b = e.daemon('b')
        pair(a, b); wait_until(lambda: connected(a) and connected(b), 30)
        s = a.status(); saved = port_of(s['relay']['url']); old = [s['relay']['relay_pid'], s['relay']['guard_pid']]
        a.crash()
        wait_until(lambda: not any(alive(p) for p in old), 10, 0.02)
        box = {}
        t = hold_port(saved, hold, box)
        if term_at is not None:
            t0 = a.spawn(); time.sleep(term_at)
            a.p.send_signal(15); ex = a.wait_exit(now(), 10)
            t.join(); time.sleep(1.0)
            left = [l for l in subprocess.run(['/usr/bin/pgrep', '-fl', '/private/tmp/qdl2-58ef16[0]'], capture_output=True, text=True).stdout.splitlines()
                    if (' relay ' in l or 'relay-guard' in l) and str(os.getpid()) not in l]
            obs(probe='item7', case=f'SIGTERM {term_at}s into a {hold}s held-port restart', daemon_exited_s=ex,
                relay_or_guard_left=left)
            return
        t0 = now(); a.spawn()
        while now() - t0 < 25:
            l, v = a.ctl_raw({'v': 1, 'id': 1, 'cmd': 'status'}, timeout=30)
            if v and v.get('ok'):
                break
            time.sleep(0.02)
        ready = now() - t0
        t.join()
        s = a.status()
        now_port = port_of(s['relay']['url'])
        moved = isinstance(s.get('relay_moved_line'), str)
        log = a.log()
        obs(probe='item7', case=f'saved port held {hold}s from spawn', saved=saved, after=now_port, same=now_port == saved,
            relay_moved_line=moved, ipc_ready_s=round(ready, 2), relay_starts_logged=log.count('relay child started'))
    finally:
        e.cleanup()


def p_item7():
    saved_restart(2.5, 's1')
    saved_restart(3.5, 's2')
    saved_restart(5.0, 's3', term_at=1.0)


def p_x8():
    e = Env(BIN, TAG + 'x8')
    try:
        a = e.daemon('a'); b = e.daemon('b')
        pair(a, b); wait_until(lambda: connected(a) and connected(b), 30)
        s = a.status(); port = port_of(s['relay']['url']); rp = s['relay']['relay_pid']
        grab = {}
        def grabber():
            t0 = now()
            while now() - t0 < 8:
                try:
                    so = socket.socket(); so.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1); so.bind(('127.0.0.1', port)); so.listen(1); grab['sock'] = so; grab['t'] = now(); return
                except OSError:
                    so.close(); time.sleep(0.002)
        th = threading.Thread(target=grabber); th.start()
        sig(rp, '-KILL'); tk = now()
        th.join()
        times = []
        t_end = now() + 5
        while now() < t_end:
            t1 = now(); a.ctl('status', timeout=30); times.append(round(now() - t1, 3))
        s = a.status()
        obs(probe='x8scope', grabbed=('t' in grab), grab_after_kill_s=round(grab.get('t', tk) - tk, 3), status_times=times,
            max_status_s=max(times), new_port=port_of((s.get('relay') or {}).get('url')), old_port=port,
            moved_line=isinstance(s.get('relay_moved_line'), str))
        if 'sock' in grab:
            grab['sock'].close()
    finally:
        e.cleanup()


def p_item9():
    e = Env(BIN, TAG + 'i9')
    DOWN = 'session link down (relay identity changed (pin mismatch)); reconnecting'
    TEXT = "The relay's identity changed."
    try:
        a = e.daemon('a', ['--keep-relay-identity']); b = e.daemon('b')
        pair(a, b); wait_until(lambda: connected(a) and connected(b), 30)
        def rc(): return (b.status().get('session') or {}).get('reconnects', 0)
        for n in (1, 2):
            s = a.status(); old = [s['relay']['relay_pid'], s['relay']['guard_pid']]
            a.crash(); wait_until(lambda: not any(alive(p) for p in old), 10, 0.02)
            if n == 2:
                r_a = rc(); wait_until(lambda: rc() >= r_a + 2, 60)   # host down: wait for refused attempts (another cause) in between
                down_between = rc() - r_a
            a.extra = []
            a.start()
            ok = wait_until(lambda: (b.status().get('session') or {}).get('relay_identity_changed') is True, 120)
            r0 = rc()
            wait_until(lambda: rc() >= r0 + 2, 120)
            log = b.log()
            obs(probe='item9', after_change=n, flag_seen_s=ok, reconnects=rc(), per_attempt_lines=log.count(DOWN),
                design06_texts=log.count(TEXT), refused_attempts_between=(down_between if n == 2 else None))
    finally:
        e.cleanup()


def trace(ds, secs, step=0.02):
    out = []
    t0 = now()
    while now() - t0 < secs:
        row = [round(now() - t0, 3)]
        for d in ds:
            s = d.status()
            row.append(((s.get('pairing') or {}).get('state'), (s.get('session') or {}).get('connected')))
        out.append(row)
        time.sleep(step)
    return out


def p_item11():
    for code in (False, True):
        e = Env(BIN, TAG + ('c1' if not code else 'c2'))
        try:
            a = e.daemon('a'); b = e.daemon('b')
            box = {}
            th = threading.Thread(target=lambda: box.update(r=pair(a, b, code)))
            th.start()
            tr = trace([a, b], 8)
            th.join()
            conf_conn = [r for r in tr if any(st == 'confirming' and c is True for st, c in r[1:])]
            seq = []
            for r in tr:
                k = tuple(r[1:])
                if not seq or seq[-1][1] != k:
                    seq.append((r[0], k))
            obs(probe='item11', case=('code' if code else 'line') + ' honest', reads=len(tr),
                reads_connected_and_confirming=len(conf_conn), sequence=seq[:12])
            # latch through an outage of the convener's relay? own relay child: kill guard+relay? use restart of b
            b.term()
            tr2 = trace([a], 2, 0.1)
            obs(probe='item11', case=('code' if code else 'line') + ' convener while joiner down', states=sorted(set(str(r[1]) for r in tr2)))
            b.start()
            s = st_summary(b)
            obs(probe='item11', case=('code' if code else 'line') + ' joiner after its restart', pairing=s['pairing'], restored=s['restored'])
        finally:
            e.cleanup()
    # a peer that never proves itself: stop the other side's ENGINE right after the pairing step
    for victim in ('joiner', 'convener'):
        e = Env(BIN, TAG + ('n1' if victim == 'joiner' else 'n2'))
        try:
            a = e.daemon('a'); b = e.daemon('b')
            _, inv = a.ctl('invite', {})
            if victim == 'convener':
                _, j = b.ctl('join', {'blob': inv['result']['line']})
                sig(a.p.pid, '-STOP'); reader, stopped = b, a
            else:
                res = {}
                th = threading.Thread(target=lambda: res.update(j=b.ctl('join', {'blob': inv['result']['line']})))
                th.start()
                wait_until(lambda: ((a.status().get('pairing') or {}).get('state')) in ('confirming', 'done', 'failed'), 30, 0.01)
                sig(b.p.pid, '-STOP'); reader, stopped = a, b
            tr = trace([reader], 20, 0.25)
            states = sorted(set(str(r[1]) for r in tr))
            sig(stopped.p.pid, '-CONT')
            if victim == 'joiner':
                th.join(30)
            obs(probe='item11', case=f'{victim} engine stopped after the pairing step; reader={"convener" if reader is a else "joiner"}',
                reads=len(tr), states=states)
            l, _ = reader.ctl('end')
            obs(probe='item11', case=f'after end (peer {victim} unproven)', end=l, pairing=(reader.status().get('pairing')))
        finally:
            e.cleanup()


if __name__ == '__main__':
    AW = aw_off_lists('/private/tmp/qdl2-58ef160/h/crates/coagent-daemon/tests/aw_off.rs')
    print('PROBE start', time.strftime('%F %T'), 'bin', BIN, 'probes', WHICH, flush=True)
    for w in WHICH:
        t0 = now()
        globals()['p_' + w]()
        print(f'PROBE {w} done in {now() - t0:.1f}s', flush=True)
    print('PROBE end', time.strftime('%F %T'), flush=True)
