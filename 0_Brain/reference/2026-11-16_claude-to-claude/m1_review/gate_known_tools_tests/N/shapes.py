#!/usr/bin/python3 -B
import sys, re, hashlib
t = sys.stdin.read()
pats = {'toolu': r'toolu_[A-Za-z0-9]+', 'uuid': r'\b[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}\b',
        'hex64': r'\b[0-9a-f]{64}\b', 'hex32': r'(?<![0-9a-f])[0-9a-f]{32}(?![0-9a-f])', 'cardid': r'\b[a-z0-9]+(?:-[a-z0-9]+)+-[0-9]{4}\b',
        'cred': r'(?i)(?:api[_-]?key|secret|passw(?:or)?d|bearer)\s*[:=]\s*["\']?[A-Za-z0-9_\-]{12,}|sk-[A-Za-z0-9]{20,}|AKIA[0-9A-Z]{16}|-----BEGIN [A-Z ]*PRIVATE KEY'}
for k, p in pats.items():
    hits = re.findall(p, t)
    print(k, len(hits), sorted({h if k in ('cardid','hex64','hex32') else hashlib.sha256(h.encode()).hexdigest()[:12] for h in hits})[:40])
