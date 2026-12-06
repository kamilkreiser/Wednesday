#!/usr/bin/env python3
"""B2432B R379 helper: frozen texts, fills, the project's scanner, the P-checks, the proofs, the HOLD J fence.
Run: python3 -I -B b2432b.py <command> ...   (commands at the end of the file)
Never prints a credential: the Jira login is read in-process by name only (env_names)."""
import sys, os, re, json, hashlib, importlib.util, time, uuid, base64, urllib.request, urllib.error, urllib.parse

P = '/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2'
T = P + '/.tools/b2432b-r379'
KIT = P + '/1_Project_Definition/Briefs/2026-12-02_B2432B_SEAT-R379_oxpd2-feedback-design-records.md'
CLAR = P + '/1_Project_Definition/CLARIFICATIONS.md'
BACK = P + '/BACKLOG.md'
HIST = P + '/5_Project_History/history.md'
REG = P + '/1_Project_Definition/Registers/DEVIATION-REGISTER_DRAFT.md'
MATRIX = P + '/1_Project_Definition/Registers/SCREEN-REQUIREMENTS-MATRIX_feedback-v1.1.md'
D = P + '/1_Project_Definition/Design'
R378_STATUS = P + '/1_Project_Definition/Briefs/2026-12-02_B2422B_R378_STATUS.md'
R378_MAN = P + '/.tools/b2422b-r378/READY.manifest'
STATUS = P + '/1_Project_Definition/Briefs/2026-12-02_B2432B_R379_STATUS.md'
FB = '/Volumes/Datasec_DEV/TUESDAY/0_Brain/reference/2026-11-30_kam-oxpd-feedback/feedback_v1.1.txt'
ITEM = '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-11-30_B2297_OXPD-1X-FEEDBACK-ITEMISED.md'

SOURCES = [
    (1, '6fa998c3d69f9ebbac704044332f9a91ff76031486584ce3dfadae0a98d55191', FB),
    (2, 'a1ea58d1789c1a24a572f69cc681fd5417fdf6089078943e6a97468524ec8176', ITEM),
    (3, 'c038588ab9522dbef0f0aeb9c35711bb5f2bd2954a5fcd5d70bfdfbc2bc1460a', '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-11-23_B1996_OXPD-DESIGN-REVIEW.md'),
    (4, '3dca2b4ef597129c3c7aa0ffe01bb81aa46cbcfc8faa418174230ac42f1a9cdf', '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s320/A/docx02.py'),
    (5, 'a9a08c3ba4d28387b7fbc4baee750f2991f0a3707864ccdf7dde869f02464c58', '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s320/P/docx03.py'),
    (6, '5e766b28f9b90f8f02b371e0acadee39b9f0cafd5e94a9e8d51924f1e868a078', P + '/.tools/b1785/b1785.py'),
    (7, '961e7c9bd3384a179fab737d6883d27d06b9c675bbc401b02dfb565cd0372347', '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-11-24_B2040_SEAT-R313_oxpd2-r-design-recent-records.md'),
    (8, 'd6a560b876b81e1562366a783fa6d9bf343ba6caee78620b569b6fa90ebed446', '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-02_B2422B_SEAT-R378_oxpd2-records-118-121.md'),
    (9, '29db9dc789a82e54dd7f50682687e41382dad8646efc52415badf3773430dbe5', R378_MAN),
    (10, 'f97c64b0b58cf126d644314784664bc115d451c3593221d78c96644788e4363a', R378_STATUS),
    (11, 'bd96df4e0525c0eed490077d3547fb50ad994e6e816c94c29d105eb087e72142', '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-02_B2432_OXPD-OL1-OL5-OL12-AND-MPS-READINGS_COMMISSION.md'),
]
PINS = {
    D + '/02_architecture.md': '7ca385fe2fa9b24385819306e3e9795c882c1ff443ba1ccdd5713ef520e1f81e',
    D + '/03_plan-of-attack-and-build.md': '389c4c53c1d3bb588fbb144d5186f1befe9e389a47759c6109d76745d5f9054c',
    D + '/02_architecture.docx': 'beaade022c01f2ebd0fb22d7adf716ccfcd2595867bcd5e380db98406ba3bf73',
    D + '/02_architecture.pdf': 'ac0258926e266fd6c38a41e15bc9bf2f91ce5cc25b634c95b849dd2a55e2a259',
    D + '/03_plan-of-attack-and-build.docx': '8b38ad00f94fa74f8e767643497582ad7a95f3bc0a930550802a2393f47ee584',
    D + '/03_plan-of-attack-and-build.pdf': '4eb8c6c495fe75ab6e337aa04b230784cec9543049e425b54f609ff0eb715372',
    D + '/05_readiness-to-build.md': '868e6adbee625829da1d899e9e8cc3c383187f0fb3ef602774cf28c40fb0f67b',
    REG: 'e2621f1b80a26a522144252184c9dc4a28d7f52faacc7e54fa70249bd460e558',
    P + '/CLAUDE.md': '0f1fccc0ca2e61a85d37e405c14312bc92ba249a961f6fd50a4c651360cb0422',
    P + '/SETUP_RUNBOOK.md': 'bb3b51f810694d93cbcb90701c910dab4eb28b37e04b6633664e491786b54b4a',
}
IDS_HASH = '16edd98848c25c149b74d08d06d1d7d4608967ca7d57f9de404527b0330ae5b0'
P1_HASH = '54692ecad7891134edcd4b2cc5d670fb16e6b2a193cab0c54485510248a7ec80'
PREFIX = {
    'L-92': "The coordinator's design review of 2026-11-23 (the design documents against what is built and against the M577 finding)",
    'L-212': "Mailflow library: the plan's exit E3.4 (a send failure after the draft is made leaves no draft) is built with a deviation",
    'L-226': "The product owner's OXPd 1.x Development Feedback v1.1 and his answers to its 15 questions (C-142, C-143)",
}
TICKLIT = {
    'L-92': 'this item stays open until A1 to A4 and A16 are written',
    'L-212': 'this item stays open until the row is approved or the rule changes',
    'L-226': 'this item stays open until the design text and the release artefact carry his answers',
}
JKEYS = ['OXPD2-55', 'OXPD2-65', 'OXPD2-66', 'OXPD2-19', 'OXPD2-83']
UPLOAD_NAMES = ['02_architecture.docx', '02_architecture.pdf', '03_plan-of-attack-and-build.docx', '03_plan-of-attack-and-build.pdf']
OLD_ATT = {'23947': ('02_architecture.docx', 164538), '23948': ('02_architecture.pdf', 2808081),
           '23949': ('03_plan-of-attack-and-build.docx', 105985), '23950': ('03_plan-of-attack-and-build.pdf', 1601991),
           '23951': ('02_architecture.docx', 171728), '23952': ('02_architecture.pdf', 2883651),
           '23953': ('03_plan-of-attack-and-build.docx', 111438), '23954': ('03_plan-of-attack-and-build.pdf', 1663567)}


class Stop(Exception):
    pass


def need(cond, msg):
    if not cond:
        raise Stop(msg)


def sha(b):
    if isinstance(b, str):
        b = b.encode('utf-8')
    return hashlib.sha256(b).hexdigest()


def rb(p):
    with open(p, 'rb') as f:
        return f.read()


def lines_of(b):
    """bytes -> list of lines (str, utf-8), split on LF only, no line ends."""
    return b.decode('utf-8').split('\n')


# ------------------------------------------------------------------ frozen texts and fills
def parse_texts(kit_text):
    out, L, i = {}, kit_text.split('\n'), 0
    while i < len(L):
        if L[i] == '```' and i + 1 < len(L):
            m = re.match(r'^\[\[TEXT ([A-Z0-9-]+)\]\]$', L[i + 1])
            if m:
                j = i + 2
                body = []
                while L[j] != '```':
                    body.append(L[j]); j += 1
                need(m.group(1) not in out, 'TEXT twice ' + m.group(1))
                out[m.group(1)] = '\n'.join(body)
                i = j + 1
                continue
        i += 1
    return out


def parse_frozen_table(kit_text):
    out, on = {}, False
    for ln in kit_text.split('\n'):
        if ln.startswith('## THE FROZEN TABLE'):
            on = True; continue
        if on and ln.startswith('## '):
            break
        m = on and re.match(r'^\| ([A-Z0-9-]+) \| (\d+) \| (\d+) \| `([0-9a-f]{64})` \|$', ln)
        if m:
            out[m.group(1)] = (int(m.group(2)), int(m.group(3)), m.group(4))
    return out


def check_frozen(texts, table):
    probs = []
    need(len(table) == 17 and set(table) == set(texts), 'frozen ids %s vs %s' % (sorted(table), sorted(texts)))
    for k, (c, n, h) in table.items():
        t = texts[k]
        got = (len(t), t.count('\n') + 1, sha(t))
        if got != (c, n, h):
            probs.append('%s table %s got %s' % (k, (c, n, h), got))
    return probs


def fill(text, fills):
    def rep(m):
        need(m.group(1) in fills, 'no fill for ' + m.group(1))
        return str(fills[m.group(1)])
    out = re.sub(r'<<([A-Z0-9-]+)>>', rep, text)
    need('<<' not in out and '>>' not in out, 'fill left a marker')
    return out


# ------------------------------------------------------------------ the project's scanner (a cmp-equal copy, loaded, never run)
_SC = []


def scanner():
    if not _SC:
        spec = importlib.util.spec_from_file_location('proj_b1785_copy', T + '/proj_b1785_copy.py')
        m = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(m)
        _SC.append(m)
    return _SC[0]


def scan_lines(text, kind):
    sc = scanner()
    f = sc.scan_record if kind == 'record' else sc.scan_jira
    return [(i + 1, p) for i, ln in enumerate(text.split('\n')) for p in [f(ln)] if p]


# ------------------------------------------------------------------ THE NORMALISATION (C-142's rule)
NORM = {'×': 'x', '–': '-', '—': '-', '·': '-', '→': '->', '“': "'", '”': "'"}


def normalise(s):
    for a, b in NORM.items():
        s = s.replace(a, b)
    return s


def fb_lines():
    return normalise(rb(FB).decode('utf-8')).split('\n')


def c143_answer_lines(clar_text):
    L = clar_text.split('\n')
    i = L.index('## C-143')
    j = L.index('## C-144')
    return [ln for ln in L[i:j] if re.match(r'^> \d+, ', ln)]


def quote_found(q, fbl, ans):
    qn = q
    return any(qn in ln for ln in fbl) or any(qn in ln for ln in ans)


def quotes_in(text):
    return re.findall(r'"([^"]{20,})"', text)


# ------------------------------------------------------------------ P-I: the itemisation
def parse_items(item_text):
    L = item_text.split('\n')
    rows, section, hdr = [], None, None
    for idx in range(39, 272):  # lines 40 to 272
        ln = L[idx]
        m = re.match(r'^### (2\.\d+) (.*)$', ln)
        if m:
            section = m.group(1) + ' ' + m.group(2); hdr = None; continue
        if not ln.startswith('| '):
            continue
        if L[idx + 1].startswith('|---'):
            hdr = [c.strip() for c in ln.strip().strip('|').split('|')]; continue
        cells = [c.strip() for c in ln.strip()[1:-1].split('|')]
        need(hdr is not None and len(cells) == len(hdr), 'cells %d hdr %s line %d' % (len(cells), hdr, idx + 1))
        d = dict(zip(hdr, cells))
        d['_section'] = section; d['_line'] = idx + 1; d['_hdr'] = hdr
        rows.append(d)
    return rows


def p1_set(rows):
    out = []
    for r in rows:
        if 'Pri' in r['_hdr'] and 'P1' in r['Pri']:
            out.append(r['Id'])
    return out


def expand(tok):
    tok = re.sub(r'\s*\(.*\)$', '', tok.strip())
    m = re.match(r'^([A-Z]+-?)(\d+)-([A-Z]+-?)(\d+)$', tok)
    if m and m.group(1) == m.group(3):
        w = len(m.group(2)) if m.group(2).startswith('0') else 0
        return ['%s%s' % (m.group(1), str(k).zfill(w)) for k in range(int(m.group(2)), int(m.group(4)) + 1)]
    return [tok]


def ticket_map(item_text, ids):
    tk2key = {}
    for n in range(1, 13):
        tk2key['TK-%02d' % n] = 'OXPD2-%d' % (64 + n)
    tk2key['TK-13'] = 'OXPD2-15'
    for n in range(14, 23):
        tk2key['TK-%02d' % n] = 'OXPD2-%d' % (63 + n)
    cover = {}
    for ln in item_text.split('\n'):
        m = re.match(r'^\| (TK-\d\d) \| [^|]* \| ([^|]*) \|', ln)
        if m:
            for tok in m.group(2).split(','):
                for i in expand(tok):
                    need(i in ids, 'ticket id not a row id: %r (%s)' % (i, m.group(1)))
                    cover.setdefault(i, [])
                    if tk2key[m.group(1)] not in cover[i]:
                        cover[i].append(tk2key[m.group(1)])
    unc = [i for i in ids if i not in cover]
    need(unc == ['PF-2'], 'uncovered ids %s' % unc)
    return cover, tk2key


def p_i(item_text):
    rows = parse_items(item_text)
    ids = [r['Id'] for r in rows]
    need(len(rows) == 160 and len(set(ids)) == 160, 'P-I rows %d distinct %d' % (len(rows), len(set(ids))))
    need(sha('\n'.join(ids)) == IDS_HASH, 'P-I ids hash %s' % sha('\n'.join(ids)))
    p1 = p1_set(rows)
    need(len(p1) == 51 and sha('\n'.join(p1)) == P1_HASH, 'P-I P1 %d hash %s' % (len(p1), sha('\n'.join(p1))))
    cover, tk = ticket_map(item_text, ids)
    return rows, ids, p1, cover


# ------------------------------------------------------------------ P-0, P-7, P-4, P-5, LOCATE
def p0(status_b, man_b, live):
    last = [x for x in status_b.decode('utf-8').split('\n') if x][-1]
    need(last.startswith('READY B2422B: ') and 'new owed 263 to 266' in last, 'P-0 status last line')
    hx = last[len('READY B2422B: '):][:40]
    need(sha(man_b)[:40] == hx, 'P-0 manifest hash %s vs %s' % (sha(man_b)[:40], hx))
    man = {}
    for ln in man_b.decode('utf-8').split('\n'):
        m = re.match(r'^([0-9a-f]{64})  (\S+)', ln)
        if m:
            man[m.group(2)] = m.group(1)
    for rel in ['1_Project_Definition/CLARIFICATIONS.md', 'BACKLOG.md', '5_Project_History/history.md']:
        need(man.get(rel) == sha(live[rel]), 'P-0 %s differs from R378 manifest' % rel)
    m = re.search(r'\| C-(\d+) to C-(\d+) \|', last)
    return int(m.group(2))


def p7(clar_b, n_exp):
    L = lines_of(clar_b)
    nums = [int(m.group(1)) for ln in L for m in [re.match(r'^## C-(\d+)$', ln)] if m]
    need(nums == list(range(1, len(nums) + 1)), 'P-7 C headings gap or repeat')
    n = nums[-1]
    need(n == n_exp, 'P-7 n %d expected %d' % (n, n_exp))
    i = L.index('## C-%d' % n)
    ent = '\n'.join(L[i:])
    need(len(re.findall(r'pull request 121, merged', ent, re.I)) == 1, 'P-7 C-n pull request 121')
    a16 = sum(1 for ln in L if re.search(r'amendment A16', ln, re.I))
    c63 = sum(1 for ln in L if 'C-63' in ln)
    need(a16 == 0 and c63 >= 1, 'P-7 amendment A16 %d (control C-63 %d)' % (a16, c63))
    return n, c63


def owed_block(L):
    need(L.count('## Owed') == 1 and L.count('## The no-hardware work packages and their Jira keys') == 1, 'P-4 anchors missing')
    s = L.index('## Owed')
    e = L.index('## The no-hardware work packages and their Jira keys')
    return s, e


def p4(back_b):
    L = lines_of(back_b)
    s, e = owed_block(L)
    nums, xs = [], 0
    for ln in L[s:e]:
        m = re.match(r'^(\d+)\. - \[( |x)\] ', ln)
        if m:
            nums.append(int(m.group(1))); xs += (m.group(2) == 'x')
    need(nums == list(range(1, len(nums) + 1)), 'P-4 owed numbers gap')
    return nums[-1], xs


def p5(hist_b):
    L = lines_of(hist_b)
    need(L[0] == '# OXPd 2: project history (newest at top)' and L[1] == '' and L[2].startswith('## '), 'P-5 head')
    r = [ln for ln in L if ln.startswith('## ') and 'pull requests 118 to 121' in ln and ln.endswith('(records seat)')]
    need(len(r) == 1, 'P-5 R378 heading %d' % len(r))
    mine = [ln for ln in L if ln.startswith('## ') and 'feedback v1.1 written into the design' in ln]
    ctl = [i + 1 for i, ln in enumerate(L) if ln.startswith('## ') and re.search('feedback v1.1', ln, re.I)]
    need(len(mine) == 0, 'P-5 own heading present')
    return ctl


def locate(back_b, key):
    L = lines_of(back_b)
    s, e = owed_block(L)
    hits = []
    for i in range(s, e):
        m = re.match(r'^(\d+)\. - \[( |x)\] (.*)$', L[i])
        if m and m.group(3).startswith(PREFIX[key]):
            hits.append((int(m.group(1)), m.group(2), i))
    need(len(hits) == 1 and hits[0][1] == ' ', 'LOCATE %s %d' % (key, len(hits)))
    num, _, i = hits[0]
    j = i + 1
    while j < e and L[j].startswith('    '):
        j += 1
    block = '\n'.join(L[i:j])
    c = block.count(TICKLIT[key])
    need(c == 1, 'TICK %s literal %d' % (key, c))
    return num, i, j - 1  # 0-based first and last line of the block


# ------------------------------------------------------------------ insertion proofs
def insert_lines(old_b, inserts):
    """inserts: list of (after_index0, [lines]) ; returns new bytes and the new positions (0-based)."""
    L = lines_of(old_b)
    out, pos = [], []
    ins = dict()
    for a, ls in inserts:
        ins.setdefault(a, []).extend(ls)
    for i, ln in enumerate(L):
        out.append(ln)
        if i in ins:
            for x in ins[i]:
                pos.append(len(out)); out.append(x)
    return '\n'.join(out).encode('utf-8'), pos


def prove_insert(old_b, new_b, positions, added):
    L = lines_of(new_b)
    need([L[p] for p in positions] == added, 'insert proof: added lines not at their positions')
    keep = [ln for i, ln in enumerate(L) if i not in set(positions)]
    need('\n'.join(keep).encode('utf-8') == old_b, 'insert proof: removing the added lines does not give the old bytes')
    for x in added:
        need(all(b <= 126 for b in x.encode('utf-8')), 'insert proof: byte above 126 in an added line')
    return True


def prove_prefix(old_b, new_b):
    need(new_b.startswith(old_b), 'prefix proof: old bytes not a prefix')
    return new_b[len(old_b):]


# ------------------------------------------------------------------ HOLD R: the write
def hold_r_write(target, new_b, built_from_sha, allow_new=False):
    tmp = target + '.b2432b.tmp'
    need(not os.path.exists(tmp), 'temp exists ' + tmp)
    with open(tmp, 'wb') as f:
        f.write(new_b); f.flush(); os.fsync(f.fileno())
    need(rb(tmp) == new_b, 'temp read-back differs')
    if allow_new:
        need(not os.path.exists(target), 'new file exists ' + target)
    else:
        now = sha(rb(target))
        if now != built_from_sha:
            raise Stop('%s changed under the build' % target)
    os.replace(tmp, target)
    need(rb(target) == new_b, 'target read-back differs')
    return sha(new_b)


# ------------------------------------------------------------------ the document checks
def body_end(L, heading):
    idx = [i for i, ln in enumerate(L) if ln == heading]
    need(len(idx) == 1, 'change-log heading %r count %d' % (heading, len(idx)))
    return idx[0]


def body_rule_counts(text, heading, lits):
    L = text.split('\n')
    e = body_end(L, heading)
    out = {}
    for lit in lits:
        whole = [i + 1 for i, ln in enumerate(L) if lit in ln]
        body = [i for i in whole if i - 1 < e]
        out[lit] = (len(whole), len(body), whole)
    return out


def line_diff(old_text, new_text):
    """Returns (removed_old_idx, added_new_idx) by difflib opcodes (line level)."""
    import difflib
    a, b = old_text.split('\n'), new_text.split('\n')
    sm = difflib.SequenceMatcher(a=a, b=b, autojunk=False)
    rem, add, rep = [], [], []
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == 'equal':
            continue
        rem.extend(range(i1, i2)); add.extend(range(j1, j2))
        if tag == 'replace':
            rep.append((list(range(i1, i2)), list(range(j1, j2))))
    return rem, add, rep


def marker_problems(new_text, added_idx, allowed=('OXPD2-66', 'OXPD2-83')):
    L = new_text.split('\n')
    bad = []
    for i in added_idx:
        ln = L[i]
        if ln.strip() == '' or re.match(r'^\|(\s*:?-+:?\s*\|)+\s*$', ln):
            continue
        if any(a in ln for a in allowed):
            continue
        if re.match(r'^\| ', ln) and i + 1 < len(L) and re.match(r'^\|(\s*:?-+:?\s*\|)+\s*$', L[i + 1]):
            continue  # a new table's header line
        bad.append(i + 1)
    return bad


# ------------------------------------------------------------------ matrix checks
MCOLS = '| # | source id | section | priority | the item (as itemised) | kind | SDK or API dependency | permission | capability check | acceptance test | disposition | tickets |'
DCOLS = '| decision id | screen id | source requirement | proposed resolution | owner | SDK or API evidence | test results | approval date | status |'
DISP_RE = re.compile(r'^(met by the design \((02|03):\d+(, (02|03):\d+)*\)|design text \(OXPD2-66\)|ruled: C-143 answer \d+|owed: OXPD2-\d+(, OXPD2-\d+)*|P2: separate decision \(OXPD2-84\)|fact to confirm \(OXPD2-85\))$')
OWNERS = {'the product owner', 'the coordinator', 'HP, asked through the product owner'}
STAT_RE = re.compile(r'^(ruled \(C-143 answer \d+\)|ruled in part \(C-143 answer \d+; [^()]+\)|open)$')
OKKEYS = {'OXPD2-15'} | {'OXPD2-%d' % k for k in range(65, 86)}


def table_rows(text, header):
    L = text.split('\n')
    i = L.index(header)
    rows = []
    j = i + 2
    while j < len(L) and L[j].startswith('| '):
        rows.append([c.strip() for c in L[j].strip()[1:-1].split(' | ')]); j += 1
    return rows


def dep_ok(cell, fbl):
    if cell == 'not established':
        return True
    m = re.match(r'^"(.+)" \(FB:(\d+)\)$', cell)
    if not m:
        return False
    n = int(m.group(2))
    return 1 <= n <= len(fbl) and m.group(1) in fbl[n - 1]


def check_matrix(text, ids, p1):
    fbl = fb_lines()
    probs = []
    if any(b > 126 for b in text.encode('utf-8')):
        probs.append('byte above 126')
    rows = table_rows(text, MCOLS)
    if len(rows) != 160:
        probs.append('rows %d' % len(rows))
    got = [r[1] for r in rows if len(r) > 1]
    if sha('\n'.join(got)) != IDS_HASH:
        probs.append('ids hash')
    for r in rows:
        if len(r) != 12:
            probs.append('cells %d in %s' % (len(r), r[:2])); continue
        if any(c == '' for c in r):
            probs.append('empty cell ' + r[1])
        for c in r[6:9]:
            if not dep_ok(c, fbl):
                probs.append('dependency cell %s: %s' % (r[1], c[:60]))
        if not DISP_RE.match(r[10]):
            probs.append('disposition %s: %s' % (r[1], r[10]))
        if r[1] == 'PF-2':
            if not r[10].startswith('met by the design') or r[11] != 'none (met)':
                probs.append('PF-2 disposition or tickets')
        else:
            ks = [k.strip() for k in r[11].split(',')]
            if any(k not in OKKEYS for k in ks):
                probs.append('ticket key %s: %s' % (r[1], r[11]))
        if r[1] != 'PF-2' and r[10].startswith('met by the design'):
            pass
    # P1 trace
    tr = table_rows(text, '| id | test | why |')
    tid = [r[0] for r in tr]
    if len(tr) != 51 or sha('\n'.join(tid)) != P1_HASH:
        probs.append('P1 trace %d rows' % len(tr))
    for r in tr:
        if not (re.match(r'^AT-(0[1-9]|1[01])(, AT-(0[1-9]|1[01]))*$', r[1]) or re.match(r'^test owed: OXPD2-\d+$', r[1])):
            probs.append('P1 test %s: %s' % (r[0], r[1]))
    dr = table_rows(text, DCOLS)
    for r in dr:
        if len(r) != 9:
            probs.append('DR cells ' + r[0]); continue
        if r[4] not in OWNERS:
            probs.append('DR owner %s: %s' % (r[0], r[4]))
        if not STAT_RE.match(r[8]):
            probs.append('DR status %s: %s' % (r[0], r[8]))
        if r[6] != 'none run':
            probs.append('DR test results ' + r[0])
        ruled = r[8].startswith('ruled')
        if (ruled and r[7] != '2026-11-30 (C-143)') or (not ruled and r[7] != 'none'):
            probs.append('DR approval date ' + r[0])
    if [r[0] for r in dr] != ['DR-%02d' % k for k in range(1, len(dr) + 1)]:
        probs.append('DR ids')
    return probs, len(rows), len(tr), len(dr)


# ------------------------------------------------------------------ HOLD J: the Jira fence
def env_names():
    """Reads the Jira login IN-PROCESS by name only; never printed, never written."""
    d = {}
    with open(P + '/4_Credentials/.env', 'r', encoding='utf-8') as f:
        for ln in f:
            ln = ln.strip()
            if ln and not ln.startswith('#') and '=' in ln:
                k, v = ln.split('=', 1)
                k = k.strip()
                if k in ('JIRA_BASE_URL', 'JIRA_SITE', 'JIRA_EMAIL', 'JIRA_API_TOKEN'):
                    d[k] = v.strip().strip('"').strip("'")
    base = d.get('JIRA_BASE_URL') or d.get('JIRA_SITE')
    need(base and d.get('JIRA_EMAIL') and d.get('JIRA_API_TOKEN'), 'Jira login names missing (names only checked)')
    if not base.startswith('https://'):
        base = 'https://' + base
    return base.rstrip('/'), d['JIRA_EMAIL'], d['JIRA_API_TOKEN']


def real_transport(method, path, body=None, headers=None, timeout=90):
    base, user, tok = env_names()
    req = urllib.request.Request(base + path, data=body, method=method)
    req.add_header('Authorization', 'Basic ' + base64.b64encode((user + ':' + tok).encode('utf-8')).decode('ascii'))
    req.add_header('Accept', 'application/json')
    for k, v in (headers or {}).items():
        req.add_header(k, v)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status, r.read()
    except urllib.error.HTTPError as e:
        return e.code, e.read()


def adf(text):
    return {'type': 'doc', 'version': 1, 'content': [
        {'type': 'paragraph', 'content': [{'type': 'text', 'text': ln}]} for ln in text.split('\n')]}


def adf_text(doc):
    paras = []
    for n in doc.get('content', []):
        need(n.get('type') == 'paragraph', 'ADF node not a paragraph: %s' % n.get('type'))
        paras.append(''.join(c.get('text', '') for c in n.get('content', []) if c.get('type') == 'text'))
        need(all(c.get('type') == 'text' for c in n.get('content', [])), 'ADF paragraph holds a non-text node')
    return '\n'.join(paras)


class Fence:
    def __init__(self, transport, comments=None, uploads=None, save=True):
        self.t = transport
        self.comments = comments or {}  # key -> expected filled text
        self.uploads = uploads or {}    # name -> absolute path
        self.done_comment = set()
        self.n_up = 0
        self.save = save
        self.seq = 0

    def _save(self, method, path, code, data):
        if not self.save:
            return
        self.seq += 1
        nm = '%s_%02d_%s_%s' % (time.strftime('%H%M%S'), self.seq, method, re.sub(r'[^A-Za-z0-9]+', '_', path)[:80])
        with open(T + '/jira/' + nm + '.json', 'wb') as f:
            f.write(json.dumps({'code': code}).encode('utf-8') + b'\n' + (data or b''))

    def get(self, path):
        q = urllib.parse.unquote_plus(path)
        if 'jql' in q.lower() or '/search' in q:
            need('project = OXPD2 AND (' in q, 'HOLD J: JQL without the project clause')
        need(path.startswith('/rest/api/3/'), 'HOLD J: path')
        code, data = self.t('GET', path)
        self._save('GET', path, code, data)
        return code, data

    def request(self, method, path, **kw):
        need(method in ('GET', 'POST'), 'HOLD J: method ' + method)
        if method == 'GET':
            return self.get(path)
        return self.post(path, **kw)

    def post(self, path, text=None, upload=None):
        m = re.match(r'^/rest/api/3/issue/(OXPD2-\d+)/(comment|attachments)$', path)
        need(m is not None, 'HOLD J: POST path ' + path)
        key, kind = m.group(1), m.group(2)
        if kind == 'attachments':
            need(key == 'OXPD2-55', 'HOLD J: upload to ' + key)
            need(self.n_up < 4, 'HOLD J: a fifth upload')
            need(upload in self.uploads, 'HOLD J: upload of a file not of PART 6')
            fp = self.uploads[upload]
            data = rb(fp)
            need(len(data) == os.path.getsize(fp), 'HOLD J: upload size differs from disk')
            bnd = uuid.uuid4().hex
            body = (b'--' + bnd.encode() + b'\r\nContent-Disposition: form-data; name="file"; filename="' + upload.encode() +
                    b'"\r\nContent-Type: application/octet-stream\r\n\r\n' + data + b'\r\n--' + bnd.encode() + b'--\r\n')
            self.n_up += 1
            code, resp = self.t('POST', path, body, {'X-Atlassian-Token': 'no-check', 'Content-Type': 'multipart/form-data; boundary=' + bnd})
            self._save('POST', path, code, resp)
            return code, resp
        need(key in JKEYS, 'HOLD J: comment on ' + key)
        need(path not in self.done_comment, 'HOLD J: a second POST to ' + path)
        need(key in self.comments, 'HOLD J: no filled text for ' + key)
        doc = adf(text)
        need(adf_text(doc) == self.comments[key] and text == self.comments[key], 'HOLD J: comment body not EQUAL to its filled text')
        self.done_comment.add(path)
        code, resp = self.t('POST', path, json.dumps({'body': doc}).encode('utf-8'), {'Content-Type': 'application/json'})
        self._save('POST', path, code, resp)
        return code, resp


if __name__ == '__main__':
    cmd = sys.argv[1]
    if cmd == 'frozen':
        kt = rb(KIT).decode('utf-8')
        tx, tb = parse_texts(kt), parse_frozen_table(kt)
        print('texts', len(tx), 'table', len(tb), 'chars', sum(len(t) for t in tx.values()), 'problems', check_frozen(tx, tb))
