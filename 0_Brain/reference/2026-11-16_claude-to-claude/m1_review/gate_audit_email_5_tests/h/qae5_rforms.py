# (R) and item-0/head-answer forms (QA). usage: qae5_rforms.py <out prefix>
import sys, json
OUT = sys.argv[1]
F = [
 # blanked by the ruling
 ('R-blank', 'copy target', 'scp notes.txt alice@host.example.com:/srv/notes/', 'scp notes.txt [REDACTED]:/srv/notes/'),
 ('R-blank', 'rsync target', 'rsync -av alice@host.example.com:/srv/ .', 'rsync -av [REDACTED]:/srv/ .'),
 ('R-blank', 'home copy target', 'user@host.example.com:~/x', '[REDACTED]:~/x'),
 ('R-blank', 'prompt, home', 'alice@host.example.com:~/src$', '[REDACTED]:~/src$'),
 ('R-blank', 'prompt, absolute', 'alice@host.example.com:/var/log# ls', '[REDACTED]:/var/log# ls'),
 ('R-blank', 'slash-led subject', 'alice@example.org:/etc/hosts: fix typo', '[REDACTED]:/etc/hosts: fix typo'),
 ('R-blank', 'access-log field', 'alice@example.org:/api/v1/users 200', '[REDACTED]:/api/v1/users 200'),
 ('R-blank', 'tilde alone', 'alice@example.org:~', '[REDACTED]:~'),
 ('R-blank', 'tilde then user', 'alice@example.org:~bob/x', '[REDACTED]:~bob/x'),
 ('R-blank', 'glued https', 'alice@example.comhttps://x.example/p', '[REDACTED]://x.example/p'),
 ('R-blank', 'glued http', 'alice@example.comhttp://x.example/p', '[REDACTED]://x.example/p'),
 ('R-blank', 'glued ftp', 'alice@example.comftp://x.example/p', '[REDACTED]://x.example/p'),
 ('R-blank', 'glued port', 'alice@example.comhttps://x.example:8443/p', '[REDACTED]://x.example:8443/p'),
 ('R-blank', 'glued query', 'alice@example.comhttps://x.example/p?q=1', '[REDACTED]://x.example/p?q=1'),
 ('R-blank', 'another user .git token (RULING 1)', 'alice@example.org:notes.git', '[REDACTED]:notes.git'),
 ('R-blank', 'another user .git absolute (RULING 1)', 'deploy@host.example.com:/srv/app.git', '[REDACTED]:/srv/app.git'),
 ('R-blank', 'another user .git home path (RULING 1)', 'alice@host.example.com:/home/alice/notes.git', '[REDACTED]:/home/alice/notes.git'),
 ('R-blank', 'another user .git relative', 'deploy@host.example.com:repo.git', '[REDACTED]:repo.git'),
 ('R-blank', 'chain', 'a@b.example:c@d.example:e@f.example:/x', '[REDACTED]:[REDACTED]:[REDACTED]:/x'),
 # kept under the code's conditions
 ('R-kept', 'git absolute .git', 'git@host.example.com:/srv/repo.git', None),
 ('R-kept', 'git tilde alone', 'git@host.example:~', None),
 ('R-kept', 'git home path', 'git@host.example:~/repo', None),
 ('R-kept', 'git relative', 'git@host.example:org/repo', None),
 ('R-kept', 'git remote add', 'git remote add o git@host.example:repo.git', None),
 ('R-kept', 'leading-dot git', '.git@host.example:x/y', None),
 ('R-kept', 'user:git', 'user:git@host.example.com:org/repo', None),
 ('R-kept', 'git mailbox', 'git@example.org:security/report', None),
 # still masked
 ('R-masked', 'git no / ~ .git', 'git@host.example:repo', '[REDACTED]:repo'),
 ('R-masked', 'git .GIT', 'git@host.example:Repo.GIT', '[REDACTED]:Repo.GIT'),
 ('R-masked', 'git .git in parens', '(git@host.example:repo.git)', '([REDACTED]:repo.git)'),
 ('R-masked', 'git .git comma', 'git@host.example:repo.git,', '[REDACTED]:repo.git,'),
 ('R-masked', 'relative of another user', 'alice@host.example:x/y', '[REDACTED]:x/y'),
 ('R-masked', 'legit relative (R2-1)', 'legit@host.example:x/y', '[REDACTED]:x/y'),
 ('R-masked', 'gix relative (R2-1)', 'gix@host.example:x/y', '[REDACTED]:x/y'),
 ('R-masked', 'legit absolute (RULING 4)', 'legit@host.example.com:/srv/x', '[REDACTED]:/srv/x'),
 # RULING 2: link's own user name stays
 ('R-K1', 'https user', 'https://alice@example.org', None),
 ('R-K1', 'ssh git', 'ssh://git@host.example.com/r', None),
 ('R-K1', 'sftp user', 'sftp://alice@files.example.com/x', None),
 ('R-K1', 'scp url', 'scp://alice@host.example.com//srv/x', None),
 ('R-K1', 'W-5 https port', 'https://alice@example.org:8080/x', None),
 ('R-K1', 'W-5 ssh port', 'ssh://alice@host.example.com:22/srv', None),
 ('R-K1', 'W-5 sftp colon', 'sftp://alice@files.example.com:/x', None),
 # never an address
 ('R-none', 'prompt dotless', 'alice@laptop:~/src$', None),
 ('R-none', 'prompt dotless 2', 'user@laptop:~$', None),
]
# item 0 R2-1, R2-2 forms
for c in list(range(0x00, 0x09)) + [0x0B] + list(range(0x0E, 0x20)) + [0x7F]:
    F.append(('I0-R2-2', 'ctl 0x%02X' % c, 'http://localhost' + chr(c) + 'alice@example.org', 'http://localhost' + chr(c) + '[REDACTED]'))
for c in (0x09, 0x0A, 0x0C, 0x0D):
    F.append(('I0-R2-2rec', 'ctl 0x%02X (record)' % c, 'http://localhost' + chr(c) + 'alice@example.org', None))
with open(OUT + '.hex', 'w') as h, open(OUT + '.meta.jsonl', 'w') as m:
    for k, n, t, want in F:
        h.write(t.encode().hex() + '\n'); m.write(json.dumps({'kind': k, 'name': n, 'want': want}) + '\n')
print('forms', len(F))
