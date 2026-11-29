# targeted inputs for the `git` user comparison and the words (NEW, mine). usage: cg_corpus.py <out prefix>
import sys, itertools
OUT = sys.argv[1]; T = []
users = set(['git', 'git.', 'git..', 'git...', '.git.', '..git..', 'g.it', 'gi.t', 'g.i.t', '.g.i.t.', 'gitlab', 'github', 'gitx', 'git-',
             'git_', 'git1', 'legit', 'xgit', 'agit', 'mygit', 'gix', 'gia', 'gin', 'gi', 'gitgit', '.gitlab', 'gitlab.', 'Git', 'GIT',
             'git%', 'git+', '-git', '_git', 'git-.', 'gi', 'g', 'it', 'gt', 'git.git', 'git.x', 'x.git'])
A = 'abcdefghijklmnopqrstuvwxyz0123456789._%+-'
for c in A: users |= {'git' + c, c + 'git', 'gi' + c, 'g' + c + 't', c + 'it'}
for c, d in itertools.product('._-+%x1', repeat=2): users |= {'git' + c + d, c + 'git' + d, c + d + 'git'}
for d in ('host.example', 'host.example.com', 'git.example.org'):
    for after in ('x/y', 'team/repo', 'org/sub/repo', 'a/b.txt'):
        for u in sorted(users):
            t = u + '@' + d + ':' + after
            for pre in ('', 'deploy ', 'git clone ', 'a,', '"', 'see: '):
                T.append(pre + t)
open(OUT + '.hex', 'w').write('\n'.join(x.encode().hex() for x in T) + '\n')
print('inputs', len(T), 'users', len(users))
