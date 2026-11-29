# QA-AUDIT-EMAIL-4 (d): every documented example (doc comment of `emails`, docs/AUDIT.md, BACKLOG :373/:1857, M0
# :369-406), item 0 of the build brief, and the R-1 control, with the answer the words give. 'K' = kept whole.
# Usage: python3 -B qa4_dtab.py make <prefix> | python3 -B qa4_dtab.py check <prefix> <base.out> <head.out>
import sys, json
K = 'K'
D = [  # (source, input, words' answer at head, words' answer at base or None)
 ('R-1 control', 'https://bob:pw1234@host.example/r', 'https://[REDACTED]@host.example/r', 'https://[REDACTED]@host.example/r'),
 # doc comment redact.rs
 ('doc :208-209', '...@example.com', K, None),
 ('doc :216', 'alice@example.com-1', '[REDACTED]-1', None), ('doc :216', 'alice@example.com2026', '[REDACTED]2026', None),
 ('doc :216', 'alice@example.com--flag', '[REDACTED]--flag', None),
 ('doc :219', '<a@b.example>', '<[REDACTED]>', None), ('doc :220', 'mailto:a@b.example', 'mailto:[REDACTED]', None),
 ('doc :221', 'https://x.example/c?to=a@b.example', 'https://x.example/c?to=[REDACTED]', None),
 ('doc :223', 'a@b.example:8080', '[REDACTED]:8080', None), ('doc :223', 'key:a@b.example:profile', 'key:[REDACTED]:profile', None),
 ('doc :223', 'a@b.example:fix the build', '[REDACTED]:fix the build', None), ('doc :224', 'a@b.example:net/ipv4: fix', '[REDACTED]:net/ipv4: fix', None),
 ('doc :225', 'https://x.example.com,a@b.example', 'https://x.example.com,[REDACTED]', None),
 ('doc :235', 'see ://a@b.example', 'see ://[REDACTED]', None),
 ('doc :236 L3-7', 'x=://a,https://bob@host.example.com/r', 'x=://[REDACTED]/r', 'x=://[REDACTED]/r'),
 ('doc :237', 'https://user:pw@host.example/', 'https://[REDACTED]@host.example/', None),
 ('doc :238', 'https://user@host.example/', K, None),
 ('doc :240 kept', 'https://alice@example.org', K, K), ('doc :240 kept', 'ssh://git@host.example.com/r', K, K), ('doc :240 kept', 'x://alice@example.org', K, K),
 ('doc :244 kept', 'http://localhost=alice@example.org', K, K),
 ('doc :246', 'http://localhost:3000=alice@example.org', 'http://[REDACTED]@example.org', 'http://[REDACTED]@example.org'),
 ('doc :249 L3-2', 'https://bob:p,w@host.example.com/r', 'https://[REDACTED]/r', 'https://[REDACTED]/r'),
 ('doc :250 L3-2', 'https://bob:pw,@host.example.com/r', 'https://[REDACTED]@host.example.com/r', 'https://[REDACTED]@host.example.com/r'),
 ('doc :252 cost', 'https://first.last@git.example.com/r', 'https://[REDACTED]/r', K),
 ('doc :253 cost', 'https://alice%40example.org@git.example.com/repo.git', 'https://[REDACTED]/repo.git', K),
 ('doc :260 colon kept', 'user@host.example.com:/tmp/x', K, K), ('doc :260', 'user@host.example.com:~/x', K, K),
 ('doc :260', 'git@host.example:org/repo', K, K), ('doc :261', 'git@host.example:repo.git', K, K),
 ('doc :262', 'a@b.example:/etc/hosts: fix typo', K, K), ('doc :262', 'a@b.example:~', K, K), ('doc :263', 'a@b.example:~bob/x', K, K),
 ('doc :264', 'git@example.org:security/report', K, K), ('doc :265', 'a@b.example:notes.git', K, K),
 ('doc :266 masked', 'user@host.example.com:rel/path', '[REDACTED]:rel/path', None),
 ('doc :269 B-9', 'alice@host.example.com:~/src$', K, K),
 ('doc :274', '@name', K, None), ('doc :274', '@app.route', K, None), ('doc :275', 'pkg@1.2.3', K, None),
 ('doc :276', 'a@b', K, None), ('doc :276', 'user@localhost', K, None),
 ('doc :278', '"john doe"@example.com', '"john doe"@example.com', None),
 ('doc :280', 'alice@bücher.example', K, None), ('doc :281', 'jörg@example.com', 'jö[REDACTED]', None),
 ('doc :281', 'alice@mail.exämple.test', '[REDACTED]ämple.test', None),
 ('doc :285', 'alice%40example.com', K, None), ('doc :285', 'alice&#64;example.com', K, None),
 ('doc :287', 'a@localhost', K, None), ('doc :287', 'a@[192.0.2.1]', K, None),
 ('doc :289', 'a@b.examplehttps://x.example/p', K, None),
 ('doc :293', 'name@file.rs', '[REDACTED]', None), ('doc :294', 'x@self.weight', '[REDACTED]', None),
 ('doc :294', 'pkg@2.0.0.beta1', '[REDACTED]1', None), ('doc :295', 'torch@2.1.0.dev20231001', '[REDACTED]20231001', None),
 ('doc :296', 'user@host.example.com:22', '[REDACTED]:22', None), ('doc :297', 'user@host.example.com:file.txt', '[REDACTED]:file.txt', None),
 ('doc :297', 'git@host.example:Repo.GIT', '[REDACTED]:Repo.GIT', None), ('doc :298', '(git@host.example:repo.git)', '([REDACTED]:repo.git)', None),
 ('doc :299', 'deploy@host.example.com:backup/', '[REDACTED]:backup/', None), ('doc :300', 'user@host.example.com:releases/v2/', '[REDACTED]:releases/v2/', None),
 ('doc :300', 'user@host.example.com::module/', '[REDACTED]::module/', None), ('doc :301', 'user@host.example.com:C:/x', '[REDACTED]:C:/x', None),
 # docs/AUDIT.md
 ('AUDIT :699', 'https://x.example.com=a@b.example', 'https://x.example.com=[REDACTED]', K),
 ('AUDIT :699', '{"msg":"see http://localhost\\na@b.example"}', '{"msg":"see http://localhost\\[REDACTED]"}', K),
 ('AUDIT :714', 'a@b.example:notes.git', K, K),
 # M0 / BACKLOG
 ('M0 :373', 'https://x.example.com+a@b.example', 'https://[REDACTED]', K),
 ('BACKLOG :1857', 'http://localhost^a@b.example', 'http://localhost^[REDACTED]', K),
 # build brief item 0 (:69-79), answers as the drafter read them (head readings from items A/C)
 ('item0 A#25', 'https://x.example.com/u/alice@example.org/profile', 'https://x.example.com/u/[REDACTED]/profile', 'https://x.example.com/u/[REDACTED]/profile'),
 ('item0 A#25', 'see x=://a,https://bob@host.example.com/r', 'see x=://[REDACTED]/r', 'see x=://[REDACTED]/r'),
 ('item0 A#16', '://alice@example.org', '://[REDACTED]', '://[REDACTED]'), ('item0 A#16', '://alice@example.org/r', '://[REDACTED]/r', '://[REDACTED]/r'),
 ('item0 A#16', 'see ://alice@example.org', 'see ://[REDACTED]', 'see ://[REDACTED]'),
 ('item0 A#17', 'go-://alice@example.org', K, K), ('item0 A#17', 'go+://alice@example.org', K, K), ('item0 A#17', 'go.://alice@example.org', K, K),
 ('item0 A#23', 'GIT@host.example:x/y', '[REDACTED]:x/y', '[REDACTED]:x/y'), ('item0 A#23', 'Git@host.example:x/y', '[REDACTED]:x/y', '[REDACTED]:x/y'),
 ('item0 A#23', 'alice@host.example:x/y', '[REDACTED]:x/y', '[REDACTED]:x/y'),
 ('item0 A#24', '.git@host.example:x/y', K, K), ('item0 A#24', '..git@host.example:x/y', K, K),
 ('item0 B W-3', 'https://bob:p,w!@host.example.com/r', 'https://[REDACTED]@host.example.com/r', 'https://[REDACTED]@host.example.com/r'),
 ('item0 B W-3', 'https://bob:p,.@host.example.com/r', 'https://[REDACTED]@host.example.com/r', 'https://[REDACTED]@host.example.com/r'),
 ('item0 C rfc', '{"msg":"see http://localhost\\nalice@example.org"}', '{"msg":"see http://localhost\\[REDACTED]"}', K),
 ('item0 C rfc', '{"msg":"see http://localhost\\talice@example.org"}', '{"msg":"see http://localhost\\[REDACTED]"}', K),
 ('item0 C rfc', 'http://localhost\x00alice@example.org', 'http://localhost\x00[REDACTED]', K),
 ('item0 C rfc', 'http://localhost\x01alice@example.org', 'http://localhost\x01[REDACTED]', K),
 ('item0 C rfc', 'http://localhost\x7falice@example.org', 'http://localhost\x7f[REDACTED]', K),
 ('item0 C rfc', 'http://localhost^alice@example.org', 'http://localhost^[REDACTED]', K),
 ('item0 C rfc', 'http://localhost\\alice@example.org', 'http://localhost\\[REDACTED]', K),
 ('item0 C rfc', '{"msg":"see http://localhost:3000\\nalice@example.org"}', '{"msg":"see http://[REDACTED]"}', '{"msg":"see http://[REDACTED]@example.org"}'),
 ('item0 C dot', 'https://x.example.com=alice@example.org', 'https://x.example.com=[REDACTED]', K),
 ('item0 C dot', 'https://x.example.com+alice@example.org', 'https://[REDACTED]', K),
 ('item0 C dot', 'https://x.example.com~alice@example.org', 'https://x.example.com~[REDACTED]', K),
 ('item0 C dot', 'https://x.example.com\u200balice@example.org', 'https://[REDACTED]', 'https://x.example.comalice@example.org'),
 ('item0 C dot', 'https://x.example.com:8443=alice@example.org', 'https://[REDACTED]', 'https://[REDACTED]@example.org'),
 ('item0 C still', 'http://intranet\u200balice@example.org', 'http://intranetalice@example.org', 'http://intranetalice@example.org'),
 ('item0 C still', 'http://localhost=first.last@example.org', 'http://localhost=[REDACTED]', K),
 ('item0 C new', 'https://bob:pass.word@host.example.com/r', 'https://[REDACTED]/r', 'https://[REDACTED]@host.example.com/r'),
 ('item0 C new', 'https://bob:p^ss1@host.example.com/r', 'https://[REDACTED]/r', 'https://[REDACTED]@host.example.com/r'),
]
sys.path.insert(0, '/private/tmp/claude-501/qae4/h')
if sys.argv[1] == 'make':
    with open(sys.argv[2] + '.hex', 'w') as h, open(sys.argv[2] + '.meta.jsonl', 'w') as m:
        for src, t, hw, bw in D:
            h.write(t.encode().hex() + '\n'); m.write(json.dumps({'sec': 'D', 'tpl': src, 'planted': []}) + '\n')
    print(len(D), 'rows')
else:
    from qa4_lib import rec
    pb = [rec(l) for l in open(sys.argv[3])]; ph = [rec(l) for l in open(sys.argv[4])]
    bad = 0
    for (src, t, hw, bw), b, h in zip(D, pb, ph):
        hwant = t if hw == K else hw; bwant = None if bw is None else (t if bw == K else bw)
        okh = h['preview'] == hwant; okb = bwant is None or b['preview'] == bwant
        bad += (not okh) + (not okb)
        print(f"{'OK ' if okh and okb else 'DIFF'} | {src} | {t!r} | base {b['preview']!r}{'' if okb else ' (words: ' + repr(bwant) + ')'} | head {h['preview']!r}{'' if okh else ' (words: ' + repr(hwant) + ')'}")
    print('rows', len(D), 'differences', bad)
