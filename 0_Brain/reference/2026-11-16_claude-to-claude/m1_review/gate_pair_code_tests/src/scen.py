"""QA-PAIR-CODE scenarios S1..S14 (checker's own). Usage: python3 -B scen.py <S1|S2|...> [tag]"""
import json, re, sys, time, os
sys.path.insert(0, '/private/tmp/qa-pc-6eef74/src')
from shlib import *

CODE_RE = re.compile(r'^[1-9][0-9]{0,3}-[a-z]+-[a-z]+-[a-z]+$')
OUT = {}


def wait(pred, secs, step=0.2):
    t = time.time()
    while time.time() - t < secs:
        v = pred()
        if v: return v
        time.sleep(step)
    return pred()


def pstate(sc, k):
    return (sc.status(k, 'pstate').get('pairing') or {}).get('state')


def summary_status(st):
    s = st.get('session') or {}
    return {'pairing': st.get('pairing'), 'contacts': len(st.get('contacts') or []),
            'contact_relays': [c.get('relays') for c in (st.get('contacts') or [])] if st.get('contacts') else [],
            'session': bool(s), 'session_relays': s.get('relays'), 'verified': (s.get('verify') or {}).get('verified')}


def wrong_word(code, k, words_list):
    p = code.split('-')
    for w in words_list:
        if w != p[k]:
            p[k] = w; return '-'.join(p)


def word_list():
    src = open(f'{Q}/h/crates/coagent-crypto/src/words.rs').read()
    return re.findall(r'"([a-z]+)"', src)


def full_scan(sc, code, keys, relays, label):
    needles = sc.word_needles(code) if code else {}
    for rk, r in relays.items():
        needles.update(sc.fp_needles(r, rk))
    h = sc.scan(needles, keys)
    OUT.setdefault('scans', {})[label] = {k: sorted(set(v)) for k, v in h.items()}
    return h


def control_scan(sc, key, word, fphex):
    """Planted file holding one word and one fp in a COPY of a data folder: both must be found."""
    import shutil
    src = sc.daemons[key]['dir']; cp = sc.root / f'{key}_copy'
    shutil.copytree(src, cp, symlinks=True, ignore=shutil.ignore_patterns('*.sock'))
    (cp / 'planted.bin').write_bytes(b'xx' + word.encode('utf-16-le') + b'yy' + fphex.upper().encode())
    sc.daemons[key + '_copy'] = dict(dir=cp, proc=None, bindir=BIN, args=[])
    nd = {**{k: v for k, v in sc.word_needles('1-' + word + '-' + word + '-' + word).items() if k.startswith(word + '/utf16')}, **sc.fp_needles(fphex, 'planted')}
    h = sc.scan(nd, [key + '_copy'])
    ok = any(k.endswith('utf16le') for k in h) and 'planted/upper' in h
    OUT['control_scan'] = {'found': sorted(h), 'ok': ok}
    del sc.daemons[key + '_copy']
    return ok


def pair_steps(sc, a, b, code, url, msgs=True, verify=True):
    j = sc.bg(b, 'join_code', {'code': code, 'relay_url': url})
    j['thread'].join(120)
    r = j.get('reply', {})
    OUT['join_reply'] = redact(json.dumps(r), code)
    ok = r.get('ok') is True and r.get('result', {}).get('paired') is True
    OUT['paired'] = ok
    if not ok: return False
    wait(lambda: (sc.status(a, 'conn').get('session') or {}).get('connected') and (sc.status(b, 'conn').get('session') or {}).get('connected'), 30)
    if msgs:
        sc.ctl(a, 'send', {'kind': 'chat', 'text': 'qa from a'}); sc.ctl(b, 'send', {'kind': 'chat', 'text': 'qa from b'})
        got_b = wait(lambda: [m.get('text') for m in (sc.ctl(b, 'inbox_read', {}).get('result') or {}).get('messages', []) if m.get('text')], 30)
        got_a = wait(lambda: [m.get('text') for m in (sc.ctl(a, 'inbox_read', {}).get('result') or {}).get('messages', []) if m.get('text')], 30)
        OUT['msgs'] = {'b_got': got_b, 'a_got': got_a}
    if verify:
        sc.ctl(a, 'verify_start', {}); time.sleep(0.2); vs = sc.ctl(b, 'verify_start', {})
        words = lambda k: ((sc.status(k, 'verify').get('session') or {}).get('verify') or {}).get('words')
        wait(lambda: words(a) and words(b), 20)
        wa, wb = words(a), words(b)
        OUT['verify_words_equal'] = (wa == wb and wa is not None, len(wa or []))
        ca = sc.ctl(a, 'verify_confirm', {'words': wa, 'match': True}); cb = sc.ctl(b, 'verify_confirm', {'words': wb, 'match': True})
        ver = lambda k: ((sc.status(k, 'verified').get('session') or {}).get('verify') or {}).get('verified')
        wait(lambda: ver(a) and ver(b), 20)
        OUT['verify'] = {'confirm_a': ca.get('result'), 'confirm_b': cb.get('result'), 'verified_a': ver(a), 'verified_b': ver(b)}
    return True


SECRETS = []


def redact(s, *codes):
    for c in list(codes) + SECRETS:
        if not c: continue
        s = s.replace(c, '<code>')
        for i, w in enumerate(c.split('-')[1:]):
            s = re.sub(r'\b' + re.escape(w) + r'\b', f'<w{i+1}>', s)
            s = re.sub(r'\b' + re.escape(w.upper()) + r'\b', f'<W{i+1}>', s)
    return s


def invite_code(sc, a):
    r = sc.ctl(a, 'invite_code')
    res = r.get('result') or {}
    code = res.get('code', '')
    SECRETS.append(code)
    OUT.setdefault('invite_code', []).append({'ok': r.get('ok'), 'code_shape_ok': bool(CODE_RE.match(code)), 'nameplate': code.split('-')[0] if code else None,
                                              'relay_url': res.get('relay_url'), 'relay_url_local_only': res.get('relay_url_local_only'),
                                              'expires_in_s': res.get('expires_in_s'), 'keys': sorted(res), 'error': r.get('error')})
    return code, res.get('relay_url')


def end_record(sc, keys, code, relays):
    for k in keys: OUT.setdefault('status_after', {})[k] = summary_status(sc.status(k, 'after'))
    full_scan(sc, code, keys, relays, 'before_stop')
    for k in keys: sc.stop_daemon(k)
    for k in keys: OUT.setdefault('listing', {})[k] = sc.listing(k)
    full_scan(sc, code, keys, relays, 'after_stop')


# ------------------------------------------------------------------------------------------------
def S1(tag=''):
    sc = Scen('S1' + tag)
    R = sc.relay('R')
    a = 'a'; b = 'b'
    sc.daemon(a, ['--relay-url', R['url'], '--relay-pin', R['hex']]); sc.daemon(b)
    OUT['status_before'] = {k: summary_status(sc.status(k, 'before')) for k in (a, b)}
    code, url = invite_code(sc, a)
    OUT['pair'] = pair_steps(sc, a, b, code, url)
    sa, sb = sc.status(a, 'pins'), sc.status(b, 'pins')
    pa = ((sa.get('session') or {}).get('relays') or [{}])[0].get('pin'); pb = ((sb.get('session') or {}).get('relays') or [{}])[0].get('pin')
    OUT['pins'] = {'R': R['hex'], 'a_session': pa, 'b_session': pb, 'b_eq_R': pb == R['hex'], 'a_eq_R': pa == R['hex'],
                   'b_contact_relays': [c.get('relays') for c in sb.get('contacts', [])], 'b_url': ((sb.get('session') or {}).get('relays') or [{}])[0].get('url')}
    # S9 (a): after success, B ends and tries the same code again.
    e = sc.ctl(b, 'end'); time.sleep(1)
    again = sc.ctl(b, 'join_code', {'code': code, 'relay_url': url}, id=12)
    OUT['S9a_reuse_after_success'] = {'end': e.get('ok'), 'reply': redact(json.dumps(again), code)}
    end_record(sc, [a, b], code, {'R': R['hex']})
    OUT['control_scan'] = control_scan(sc, a, code.split('-')[1], R['hex'])
    sc.finish(); return sc


def S2(tag=''):
    sc = Scen('S2' + tag)
    a = 'a'; b = 'b'
    sc.daemon(a); sc.daemon(b)
    code, url = invite_code(sc, a)
    st = sc.status(a, 'relay')
    own_pin = None
    OUT['own_relay'] = st.get('relay')
    OUT['pair'] = pair_steps(sc, a, b, code, url)
    sa, sb = sc.status(a, 'pins'), sc.status(b, 'pins')
    pa = ((sa.get('session') or {}).get('relays') or [{}])[0].get('pin'); pb = ((sb.get('session') or {}).get('relays') or [{}])[0].get('pin')
    OUT['pins'] = {'a_session': pa, 'b_session': pb, 'equal': pa == pb and pa is not None, 'lowerhex64': bool(pb and re.fullmatch(r'[0-9a-f]{64}', pb))}
    end_record(sc, [a, b], code, {'own': pa or '0' * 64})
    sc.finish(); return sc


def S3(tag=''):
    W = word_list()
    for sub in 'abcde':
        sc = Scen(f'S3{sub}{tag}')
        a, b = 'a', 'b'
        sc.daemon(a); sc.daemon(b)
        code, url = invite_code(sc, a)
        p = code.split('-')
        if sub in 'abc':
            bad = wrong_word(code, 'abc'.index(sub) + 1, W)
        elif sub == 'd':
            perms = [[p[2], p[1], p[3]], [p[1], p[3], p[2]], [p[3], p[2], p[1]]]
            perm = next(x for x in perms if x != p[1:])
            bad = '-'.join([p[0]] + perm)
        else:
            bad = '-'.join([str(int(p[0]) + 1)] + p[1:])
        SECRETS.append(bad)
        r = sc.ctl(b, 'join_code', {'code': bad, 'relay_url': url}, id=11, timeout=120)
        time.sleep(0.5)
        sta = wait(lambda: pstate(sc, a) != 'waiting', 20) if sub != 'e' else None
        res = {'b_reply': redact(json.dumps(r), code, bad), 'a_state': pstate(sc, a), 'b_state': pstate(sc, b),
               'a': summary_status(sc.status(a, 'after_wrong')), 'b': summary_status(sc.status(b, 'after_wrong'))}
        r2 = sc.ctl(b, 'join_code', {'code': code, 'relay_url': url}, id=12, timeout=120)
        res['right_after'] = redact(json.dumps(r2), code)
        res['a_after_right'] = summary_status(sc.status(a, 'after_right'))
        pin = (sc.status(a, 'pin').get('relay') or {})
        OUT[f'S3{sub}'] = res
        end_record(sc, [a, b], code, {})
        sc.finish()
    return None


def S4(tag=''):
    sc = Scen('S4' + tag)
    a, b = 'a', 'b'
    sc.daemon(a); sc.daemon(b)
    code, url = invite_code(sc, a)
    n, w1, w2, w3 = code.split('-')
    L = Listener(); lu = f'wss://127.0.0.1:{L.port}/v1'
    codes = ['', '7', '7-a-b', f'x-{w1}-{w2}-{w3}', f'7-{w1}-{w2}-{w3}-{w1}', f'7-{w1}-{w2}-notaword', f'-{w1}-{w2}-{w3}',
             f'1234567890-{w1}-{w2}-{w3}', f'7_{w1}_{w2}_{w3}', 'x' * 10000]
    res = []
    for c in codes:
        r = sc.ctl(b, 'join_code', {'code': c, 'relay_url': lu}, id=11, timeout=60)
        res.append({'code_len': len(c), 'reply': redact(json.dumps(r), code), 'L_accepts': L.accepts})
    OUT['S4_unreadable'] = res
    OUT['S4_a_state'] = pstate(sc, a)
    before = L.accepts
    ctrl = f'{n}-{w1}-{w2}-{W_other(w3)}'
    SECRETS.append(ctrl)
    rc = sc.ctl(b, 'join_code', {'code': ctrl, 'relay_url': lu}, id=12, timeout=60)
    time.sleep(0.5)
    OUT['S4_control'] = {'reply': redact(json.dumps(rc), code, ctrl), 'accepts_added': L.accepts - before}
    OUT['S4_b_state'] = summary_status(sc.status(b, 'b'))
    r = sc.ctl(b, 'join_code', {'code': code, 'relay_url': url}, id=13, timeout=120)
    OUT['S4_right_pairs'] = redact(json.dumps(r), code)
    L.close()
    end_record(sc, [a, b], code, {})
    sc.finish()
    # S4b: upper case with blanks
    sc = Scen('S4b' + tag)
    sc.daemon(a); sc.daemon(b)
    code, url = invite_code(sc, a)
    r = sc.ctl(b, 'join_code', {'code': '  ' + code.upper() + '  ', 'relay_url': url}, id=11, timeout=120)
    OUT['S4b_upper_blanks'] = redact(json.dumps(r), code)
    end_record(sc, [a, b], code, {})
    sc.finish()


def W_other(w):
    W = word_list()
    return next(x for x in W if x != w)


def S5(tag=''):
    sc = Scen('S5' + tag)
    a, b = 'a', 'b'
    sc.daemon(a); sc.daemon(b)
    code, url = invite_code(sc, a)
    L = Listener(); q = L.port
    long = f'wss://127.0.0.1:{q}/'
    long += 'a' * (257 - len(long))
    urls = [f'http://127.0.0.1:{q}/v1', f'ws://127.0.0.1:{q}/v1', 'wss://', long, 'wss://127.0.0.1:0/v1', f'wss://user@127.0.0.1:{q}/v1']
    res = []
    for u in urls:
        before = L.accepts
        r = sc.ctl(b, 'join_code', {'code': code, 'relay_url': u}, id=11, timeout=60)
        res.append({'url_len': len(u), 'url': u if len(u) < 80 else u[:40] + '…', 'reply': redact(json.dumps(r), code), 'L_accepts_added': L.accepts - before})
    OUT['S5'] = res
    OUT['S5_a_state'] = pstate(sc, a)
    r = sc.ctl(b, 'join_code', {'code': code, 'relay_url': url}, id=13, timeout=120)
    OUT['S5_right_pairs'] = redact(json.dumps(r), code)
    L.close()
    end_record(sc, [a, b], code, {})
    sc.finish()


def S6(tag=''):
    sc = Scen('S6' + tag)
    R = sc.relay('R'); R2 = sc.relay('R2')
    a, b = 'a', 'b'
    sc.daemon(a, ['--relay-url', R['url'], '--relay-pin', R['hex']]); sc.daemon(b)
    code, url = invite_code(sc, a)
    r = sc.ctl(b, 'join_code', {'code': code, 'relay_url': R2['url']}, id=11, timeout=120)
    OUT['S6_wrong_relay'] = redact(json.dumps(r), code)
    OUT['S6_a_state'] = pstate(sc, a)
    OUT['S6_b'] = summary_status(sc.status(b, 'after_wrong'))
    h = full_scan(sc, code, [b], {'R2': R2['hex']}, 'b_after_wrong')
    r = sc.ctl(b, 'join_code', {'code': code, 'relay_url': R['url']}, id=12, timeout=120)
    OUT['S6_right_pairs'] = redact(json.dumps(r), code)
    end_record(sc, [a, b], code, {'R': R['hex'], 'R2': R2['hex']})
    sc.finish()


def S7(tag='', bindir=None):
    sc = Scen('S7' + tag)
    R = sc.relay('R')
    a, b = 'a', 'b'
    sc.daemon(a, ['--relay-url', R['url'], '--relay-pin', R['hex']], bindir=bindir); sc.daemon(b, bindir=bindir)
    D = Tool(sc, 'D', 'fwd', QA_LISTEN='127.0.0.1:0', QA_UP_URL=R['url'], QA_UP_PIN=R['hex'])
    dpin, daddr = D.ready_text.split()
    durl = f'wss://{daddr}/v1'
    code, url = invite_code(sc, a)
    r = sc.ctl(b, 'join_code', {'code': code, 'relay_url': durl}, id=11, timeout=120)
    OUT['S7_b_reply'] = redact(json.dumps(r), code)
    wait(lambda: pstate(sc, a) != 'waiting', 20)
    OUT['S7_a_state'] = pstate(sc, a); OUT['S7_b_state'] = pstate(sc, b)
    OUT['S7_a'] = summary_status(sc.status(a, 'a')); OUT['S7_b'] = summary_status(sc.status(b, 'b'))
    time.sleep(1)
    D.stop()
    recs = D.records()
    OUT['S7_D'] = d_summary(recs)
    end_record(sc, [a, b], code, {'R': R['hex'], 'D': dpin})
    sc.finish()
    return recs, code


def d_summary(recs):
    joined_at = None; up_bin = down_bin = 0; texts = []; joins = 0; acc = {'tcp': 0, 'tls': 0, 'ws': 0}; sni = []
    for i, r in enumerate(recs):
        if r['ev'] == 'tcp_accept': acc['tcp'] += 1
        if r['ev'] == 'tls_accept': acc['tls'] += 1; sni.append(r.get('sni'))
        if r['ev'] == 'ws_accept': acc['ws'] += 1
        if r['ev'] == 'msg' and r['kind'] == 'text':
            texts.append((r['dir'], r['text'][:120]))
            if r['dir'] == 'up' and 'mailbox.join' in r['text']: joins += 1; joined_at = joined_at or i
        if r['ev'] == 'msg' and r['kind'] == 'binary' and joined_at is not None:
            if r['dir'] == 'up': up_bin += 1
            else: down_bin += 1
    sizes = [(r['dir'], r['size']) for r in recs if r['ev'] == 'msg' and r['kind'] == 'binary']
    return {'accepts': acc, 'sni': sni, 'texts': texts, 'mailbox_join_frames': joins, 'binary_after_join': {'up': up_bin, 'down': down_bin},
            'binary_sizes': sizes, 'step5_ok': up_bin >= 1 and down_bin >= 1}


def S7b(tag='', bindir=None):
    sc = Scen('S7b' + tag)
    p = free_port()
    R = sc.relay('R', port=p, host='127.0.0.1')
    # order probe: does `localhost` reach ::1 first? (D on ::1 at the same port, then a pinned reach)
    D = Tool(sc, 'D', 'fwd', QA_LISTEN=f'[::1]:{p}', QA_UP_URL=R['url'], QA_UP_PIN=R['hex'])
    dpin, daddr = D.ready_text.split()
    pr = Tool(sc, 'reach', 'reach', QA_UP_URL=f'wss://localhost:{p}/v1', QA_UP_PIN=dpin)
    pr.p.wait(20)
    OUT['S7b_order_probe'] = pr.records()
    D.stop()
    first_v6 = any(x['ev'] == 'reach_ok' for x in OUT['S7b_order_probe'])
    OUT['S7b_localhost_reaches_v6_first'] = first_v6
    if not first_v6:
        sc.finish(); return None
    a, b = 'a', 'b'
    sc.daemon(a, ['--relay-url', f'wss://localhost:{p}/v1', '--relay-pin', R['hex']], bindir=bindir); sc.daemon(b, bindir=bindir)
    # A opens its code mailbox BEFORE D exists (localhost falls through to 127.0.0.1 = R)
    code, url = invite_code(sc, a)
    D2 = Tool(sc, 'D2', 'fwd', QA_LISTEN=f'[::1]:{p}', QA_UP_URL=R['url'], QA_UP_PIN=R['hex'])
    d2pin, _ = D2.ready_text.split()
    r = sc.ctl(b, 'join_code', {'code': code, 'relay_url': url}, id=11, timeout=120)
    OUT['S7b_b_reply'] = redact(json.dumps(r), code)
    wait(lambda: pstate(sc, a) != 'waiting', 20)
    OUT['S7b_a_state'] = pstate(sc, a); OUT['S7b_b_state'] = pstate(sc, b)
    OUT['S7b_a'] = summary_status(sc.status(a, 'a')); OUT['S7b_b'] = summary_status(sc.status(b, 'b'))
    time.sleep(1); D2.stop()
    OUT['S7b_D'] = d_summary(D2.records())
    end_record(sc, [a, b], code, {'R': R['hex'], 'D2': d2pin})
    sc.finish()


def S8(tag=''):
    sc = Scen('S8' + tag)
    R = sc.relay('R'); R3 = sc.relay('R3')
    a, b, x = 'a', 'b', 'x'
    sc.daemon(a, ['--relay-url', R['url'], '--relay-pin', R['hex']]); sc.daemon(b)
    sc.daemon(x, ['--relay-url', R3['url'], '--relay-pin', R3['hex']])
    code, url = invite_code(sc, a)
    xcode, xurl = invite_code(sc, x)
    mixed = xcode.split('-')[0] + '-' + '-'.join(code.split('-')[1:])
    SECRETS.append(mixed)
    r = sc.ctl(b, 'join_code', {'code': mixed, 'relay_url': R3['url']}, id=11, timeout=120)
    OUT['S8_b_reply'] = redact(json.dumps(r), code, xcode, mixed)
    wait(lambda: pstate(sc, x) != 'waiting', 20)
    OUT['S8_x_state'] = pstate(sc, x); OUT['S8_a_state'] = pstate(sc, a); OUT['S8_b_state'] = pstate(sc, b)
    OUT['S8_b'] = summary_status(sc.status(b, 'b')); OUT['S8_x'] = summary_status(sc.status(x, 'x'))
    full_scan(sc, code, [b], {'R3': R3['hex']}, 'b_after_impostor')
    r = sc.ctl(b, 'join_code', {'code': code, 'relay_url': R['url']}, id=12, timeout=120)
    OUT['S8_right_pairs'] = redact(json.dumps(r), code)
    end_record(sc, [a, b, x], code, {'R': R['hex'], 'R3': R3['hex']})
    sc.finish()


def S9(tag=''):
    sc = Scen('S9' + tag)
    a, b = 'a', 'b'
    sc.daemon(a); sc.daemon(b)
    code, url = invite_code(sc, a)
    t0 = time.time()
    samples = []
    while time.time() - t0 < 605:
        time.sleep(30)
        samples.append((round(time.time() - t0), pstate(sc, a)))
        sc.ev(ev='S9_wait', at=samples[-1])
    OUT['S9_a_pairing_605'] = sc.status(a, 'a605').get('pairing')
    OUT['S9_samples'] = samples
    r = sc.ctl(b, 'join_code', {'code': code, 'relay_url': url}, id=11, timeout=120)
    OUT['S9_b_reply'] = redact(json.dumps(r), code)
    OUT['S9_b'] = summary_status(sc.status(b, 'b'))
    end_record(sc, [a, b], code, {})
    sc.finish()


def S10(tag=''):
    sc = Scen('S10' + tag)
    R = sc.relay('R')
    a, b = 'a', 'b'
    sc.daemon(a, ['--relay-url', R['url'], '--relay-pin', R['hex']]); sc.daemon(b)
    code, url = invite_code(sc, a)
    P = Tool(sc, 'P', 'probe', QA_UP_URL=R['url'], QA_UP_PIN=R['hex'], QA_NAMEPLATE=code.split('-')[0])
    time.sleep(0.5)
    r = sc.ctl(b, 'join_code', {'code': code, 'relay_url': url}, id=11, timeout=120)
    OUT['S10_b_reply'] = redact(json.dumps(r), code)
    time.sleep(5)
    OUT['S10_a_pairing_plus5'] = sc.status(a, 'a5').get('pairing')
    OUT['S10_b_words'] = ((sc.status(b, 'bw').get('session') or {}).get('verify') or {}).get('words')
    P.stop(); time.sleep(5)
    OUT['S10_a_pairing_after_probe_left_plus5'] = sc.status(a, 'a10').get('pairing')
    OUT['S10_probe'] = P.records()
    end_record(sc, [a, b], code, {'R': R['hex']})
    sc.finish()


def S11(tag=''):
    res = {}
    sc = Scen('S11' + tag)
    a, b = 'a', 'b'
    sc.daemon(a); sc.daemon(b)
    c1, u1 = invite_code(sc, a)
    res['a_second_invite_code'] = sc.ctl(a, 'invite_code').get('error')
    sc.ctl(a, 'end'); time.sleep(0.5)
    res['b_invite_then_code'] = (sc.ctl(a, 'invite').get('ok'), sc.ctl(a, 'invite_code').get('error'))
    sc.ctl(a, 'end'); time.sleep(0.5)
    c3, u3 = invite_code(sc, a)
    sc.ctl(a, 'end'); time.sleep(0.5)
    res['c_join_after_end'] = redact(json.dumps(sc.ctl(b, 'join_code', {'code': c3, 'relay_url': u3}, id=11, timeout=120)), c3)
    c4, u4 = invite_code(sc, a)
    res['c_invite_code_again_ok'] = bool(c4)
    j = sc.ctl(b, 'join_code', {'code': c4, 'relay_url': u4}, id=12, timeout=120)
    res['d_pair'] = j.get('ok')
    res['d_join_code_in_session'] = sc.ctl(b, 'join_code', {'code': c4, 'relay_url': u4}, id=13).get('error')
    end_record(sc, [a, b], c4, {})
    sc.finish()
    # (e) shutdown while a code waits
    sc = Scen('S11e' + tag)
    sc.daemon(a); sc.daemon(b)
    c5, u5 = invite_code(sc, a)
    res['e_shutdown_reply'] = sc.ctl(a, 'shutdown')
    try: res['e_a_exit'] = sc.daemons[a]['proc'].wait(15)
    except Exception as e: res['e_a_exit'] = str(e)
    sc.daemon(a)
    res['e_after_restart_pairing'] = sc.status(a, 'restart').get('pairing')
    res['e_b_join'] = redact(json.dumps(sc.ctl(b, 'join_code', {'code': c5, 'relay_url': u5}, id=11, timeout=120)), c5)
    end_record(sc, [a, b], c5, {})
    sc.finish()
    OUT['S11'] = res


def S12(tag=''):
    sc = Scen('S12' + tag)
    a, b = 'a', 'b'
    sc.daemon(a); sc.daemon(b)
    L = Listener(); u = f'wss://127.0.0.1:{L.port}/v1'; c = '7-harbor-violin-mango'
    ABSENT = object()
    shapes = [ABSENT, None, {}, {"x": 1}, [], "s", 1]
    res = {'invite_code': [], 'invite': []}
    for s in shapes:
        for cmd in ('invite_code', 'invite'):
            o = {"v": 1, "id": 7, "cmd": cmd}
            if s is not ABSENT: o['args'] = s
            r = sc.ctl_raw(a, o)
            res[cmd].append((repr(s) if s is not ABSENT else 'absent', r.get('ok'), (r.get('error') or {}).get('code'), (r.get('error') or {}).get('message')))
            if r.get('ok'): sc.ctl(a, 'end'); time.sleep(0.3)
    jshapes = [ABSENT, None, {}, {"code": c}, {"relay_url": u}, {"code": c, "relay_url": u, "x": 1}, {"code": 7, "relay_url": u},
               {"code": None, "relay_url": u}, {"code": c, "relay_url": [u]}, {"Code": c, "relay_url": u}, [], c]
    res['join_code'] = []
    for s in jshapes:
        o = {"v": 1, "id": 7, "cmd": "join_code"}
        if s is not ABSENT: o['args'] = s
        r = sc.ctl_raw(b, o, timeout=60)
        res['join_code'].append((json.dumps(s) if s is not ABSENT else 'absent', r.get('ok'), (r.get('error') or {}).get('code'), (r.get('error') or {}).get('message')))
    res['valid_shape_to_L'] = sc.ctl(b, 'join_code', {'code': c, 'relay_url': u}, timeout=60).get('error')
    res['names'] = [(n, sc.ctl(a, n).get('error')) for n in ('Invite_code', 'invite_code ', 'join-code')]
    res['L_accepts'] = L.accepts
    L.close()
    OUT['S12'] = res
    end_record(sc, [a, b], '', {})
    sc.finish()


def S14(tag=''):
    sc = Scen('S14' + tag)
    R = sc.relay('R')
    up = ':'.join(R['hex'].upper()[i:i + 2] for i in range(0, 64, 2))
    a, b = 'a', 'b'
    sc.daemon(a, ['--relay-url', R['url'], '--relay-pin', up]); sc.daemon(b)
    code, url = invite_code(sc, a)
    OUT['S14_pin_given'] = 'UPPER:COLON form, %d chars' % len(up)
    OUT['pair'] = pair_steps(sc, a, b, code, url, verify=False)
    sa, sb = sc.status(a, 'pins'), sc.status(b, 'pins')
    OUT['S14_pins'] = {'R': R['hex'], 'a': ((sa.get('session') or {}).get('relays') or [{}])[0].get('pin'), 'b': ((sb.get('session') or {}).get('relays') or [{}])[0].get('pin')}
    end_record(sc, [a, b], code, {'R': R['hex']})
    sc.finish()


if __name__ == '__main__':
    which = sys.argv[1]; tag = sys.argv[2] if len(sys.argv) > 2 else ''
    t0 = time.time()
    try:
        ret = globals()[which](tag)
    finally:
        OUT['seconds'] = round(time.time() - t0, 1)
        OUT['longest_socket'] = LONGEST
        raw = json.dumps(OUT, indent=1, default=str)
        open(f'{Q}/s/{which}{tag}.result.json', 'w').write(raw)
        open(f'{Q}/s/{which}{tag}.result.redacted.json', 'w').write(redact(raw))
        print(redact(raw))
