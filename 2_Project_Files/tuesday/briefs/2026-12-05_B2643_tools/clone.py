#!/usr/bin/env python3
"""A fresh clone of the origin with the project's own deploy key (kit B1813; the form of the first seat's ONE program).

usage: python3 -I clone.py <new clone folder> seat|draft

seat : copies the three LOCAL values (core.sshCommand, user.name, user.email) of the project's checkout into the clone
       and compares them in-process (never printed); the push URL stays the origin's.
draft: sets the push URL to invalid://no-push and copies NO identity (a clone that can push nothing).
Both: GIT_SSH_COMMAND is set in this ONE process only; every branch of the origin is fetched; the key path is masked.
"""
import os, subprocess, sys

P = '/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2'
checkout = P + '/2_Project_Files'
clone, mode = sys.argv[1], sys.argv[2]
assert mode in ('seat', 'draft')
keys = ['core.sshCommand', 'user.name', 'user.email']
vals = {}
for k in keys:
    r = subprocess.run(['git', '-C', checkout, '--no-optional-locks', 'config', '--local', '--get', k], capture_output=True, text=True)
    if r.returncode != 0 or not r.stdout.strip():
        sys.exit('missing ' + k)
    vals[k] = r.stdout.rstrip('\n')
if os.path.exists(clone):
    sys.exit('clone folder exists')
env = dict(os.environ, GIT_SSH_COMMAND=vals['core.sshCommand'])
r = subprocess.run(['git', 'clone', 'git@github.com:datasecau/OXPd_2.git', clone], capture_output=True, text=True, env=env)
print('clone rc', r.returncode)
print((r.stdout + r.stderr).replace(P + '/3_Access_Keys', '<keys>').strip()[-400:])
if r.returncode != 0:
    sys.exit(1)
if mode == 'draft':
    subprocess.run(['git', '-C', clone, 'remote', 'set-url', '--push', 'origin', 'invalid://no-push'], check=True)
else:
    for k in keys:
        subprocess.run(['git', '-C', clone, 'config', '--local', k, vals[k]], check=True)
    for k in keys:
        got = subprocess.run(['git', '-C', clone, 'config', '--local', '--get', k], capture_output=True, text=True).stdout.rstrip('\n')
        print(k, "equals the checkout's:", got == vals[k])
    print('address ends @datasec.com.au:', vals['user.email'].endswith('@datasec.com.au'))
print('push URL:', subprocess.run(['git', '-C', clone, 'remote', 'get-url', '--push', 'origin'], capture_output=True, text=True).stdout.strip())
for line in subprocess.run(['git', '-C', clone, 'for-each-ref', '--format=%(refname) %(objectname)', 'refs/remotes/origin'], capture_output=True, text=True).stdout.splitlines():
    print('REF', line)
print('HEAD', subprocess.run(['git', '-C', clone, 'rev-parse', 'HEAD'], capture_output=True, text=True).stdout.strip())
