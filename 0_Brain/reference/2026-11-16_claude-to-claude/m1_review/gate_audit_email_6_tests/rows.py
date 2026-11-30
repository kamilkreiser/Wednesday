"""P7 rows: (sentence, label, input, expectation of MY reading of the code BEFORE the run).
expectation: 'kept' (preview == input, no span), 'masked' (a span, preview != input),
or an exact preview string prefixed '='. Written before the first probe run."""
K, M = "kept", "masked"
ROWS = []
def add(s, label, text, want):
    ROWS.append((s, label, text, want))

# ---- S-1  ae2_email.rs:227
add("S-1", "own sample: path", "git@host.example:org/repo", K)
add("S-1", "own sample: .git", "git remote add o git@host.example:repo.git", K)
add("S-1", "absolute path", "git@host.example:/abs/x", K)
add("S-1", "home path", "git@host.example:~/repo", K)
add("S-1", "leading dot user", ".git@host.example:org/repo", K)
add("S-1", "label then git", "user:git@host.example:org/repo", K)
add("S-1", "quoted .git", "\"git@host.example:repo.git\"", K)
add("S-1", "path inside parentheses", "(git@host.example:org/repo)", K)
add("S-1", "DR: .git then )", "(git@host.example:repo.git)", "=([REDACTED]:repo.git)")
add("S-1", "DR: .git then ,", "git@host.example:repo.git,", "=[REDACTED]:repo.git,")
add("S-1", "DR: .git then ;", "git@host.example:repo.git;", M)
add("S-1", "DR: .git then .", "git@host.example:repo.git.", M)
add("S-1", "DR: .git then 0x0B", "git@host.example:repo.git\x0b", M)
add("S-1", "token ends at a quote before /", "git@host.example:x\"/y", M)
add("S-1", "token ends at a space before /", "git@host.example:x y/z", M)
add("S-1", "other rule: curl -u", "curl -u git@host.example:org/repo", M)
add("S-1", "edge: host trailing dot", "git@host.example.:org/repo", M)
add("S-1", "edge: digit after host", "git@host.example1:org/repo", M)
add("S-1", "edge: underscore after host", "git@host.example_a:org/repo", M)
add("S-1", "dotless host", "git@laptop:org/repo", K)
add("S-1", "upper-case GIT", "GIT@host.example:org/repo", M)
add("S-1", "other user", "alice@host.example:org/repo", M)

# ---- S-2  AE3-2d
add("S-2", "git mailbox, path", "git@example.org:security/report", K)
add("S-2", "git mailbox, notes", "git@example.org:release/notes", K)

# ---- S-3  the AE3-2o samples are added by the runner from the test file itself

# ---- S-4  ae3_email.rs:551-552
add("S-4", "own sample", "git@host.example:~", K)
add("S-4", "DR: leading dot", ".git@host.example:~", K)
add("S-4", "DR: label then git", "user:git@host.example:~", K)
add("S-4", "git, in parentheses", "(git@host.example:~)", K)
add("S-4", "git after a command", "scp notes.txt git@example.org:~", K)
add("S-4", "other user", "alice@host.example:~", "=[REDACTED]:~")
add("S-4", "user ending git", "legit@host.example:~", M)
add("S-4", "dot-git user", "x.git@host.example:~", M)
add("S-4", "upper-case", "Git@host.example:~", M)
add("S-4", "user-info, other user", "ssh://alice@host.example.com:~", K)
add("S-4", "user-info, git", "ssh://git@host.example.com:~", K)
add("S-4", "DR: dotless host, not an address", "alice@laptop:~", K)
add("S-4", "numeric host, not an address", "alice@192.0.2.1:~", K)
add("S-4", "edge: host trailing dot", "git@host.example.:~", M)

# ---- S-5 has no probe row (CHECK-RULING 3: cited)

# ---- S-6  ae5_email.rs:81
add("S-6", "other user :/", "alice@host.example.com:/srv/x", "=[REDACTED]:/srv/x")
add("S-6", "other user :~", "alice@host.example.com:~", "=[REDACTED]:~")
add("S-6", "git :/", "git@host.example.com:/srv/x", K)
add("S-6", "git :~", "git@host.example.com:~", K)
add("S-6", "DR: link user-info :~", "ssh://alice@host.example.com:~", K)
add("S-6", "link user-info :/", "ssh://alice@host.example.com:/srv/x", K)
add("S-6", "link user-info scp://, one slash", "scp://alice@host.example.com:/srv/x", K)
add("S-6", "link user-info https :/", "https://alice@example.org:/x", K)
add("S-6", "link user-info sftp :/", "sftp://alice@files.example.com:/x", K)
add("S-6", "link user-info joined by = (dotless)", "http://localhost=alice@example.org:/x", K)
add("S-6", ":// that opens nothing", "see ://alice@host.example.com:/x", M)
add("S-6", "dotless prompt, not an address", "alice@laptop:~/src$", K)
add("S-6", "dotless :/, not an address", "alice@laptop:/srv/x", K)
add("S-6", "numeric host, not an address", "alice@192.0.2.1:/srv/x", K)

# ---- S-8  M0 :456 second sentence
add("S-8", "git path", "git@host.example:org/repo", K)
add("S-8", "git bare name", "git@host.example:repo", M)
add("S-8", "other user path", "alice@host.example:org/repo", M)
add("S-8", "other user .git", "alice@example.org:notes.git", M)
add("S-8", "token past a comma", "git@host.example:x,y/z", K)
add("S-8", "token past a )", "git@host.example:x)/y", K)
add("S-8", "token past 0x0B", "git@host.example:x\x0b/y", K)
add("S-8", "token ends at space", "git@host.example:x y/z", M)
add("S-8", "token ends at tab", "git@host.example:x\ty/z", M)
add("S-8", "token ends at <", "git@host.example:x</y", M)
add("S-8", "token ends at non-ASCII", "git@host.example:xé/y", M)
add("S-8", "DR: numeric host", "alice@192.0.2.1:/srv/x", K)
add("S-8", "bracketed numeric host", "alice@[192.0.2.1]:/srv/x", K)
add("S-8", "non-ASCII domain (a listed miss)", "alice@bücher.example:/x", K)
add("S-8", "quoted local part (a listed miss)", "\"john doe\"@example.com:/x", K)
add("S-8", "user-info, other user", "ssh://alice@host.example.com:/x", K)
add("S-8", "glued, other user", "alice@b.examplehttps://x.example/p", "=[REDACTED]://x.example/p")
add("S-8", "glued, digit before scheme", "alice@b.example1https://x.example/p", M)
add("S-8", "glued, http2", "alice@b.examplehttp2://x.example/p", M)
add("S-8", "glued, svn+ssh", "alice@b.examplesvn+ssh://x.example/p", M)
add("S-8", "glued, git+ssh", "alice@b.examplegit+ssh://x.example/p", M)
add("S-8", "glued, .h2", "alice@b.example.h2://x.example/p", M)
add("S-8", "glued, dot", "alice@b.example.https://x.example/p", M)
add("S-8", "glued, hyphen", "alice@b.example-https://x.example/p", M)
add("S-8", "glued, user GIT", "GIT@b.examplehttps://x.example/p", M)
add("S-8", "glued, user legit", "legit@b.examplehttps://x.example/p", M)
add("S-8", "glued, numeric host", "alice@192.0.2.1https://x.example/p", K)
add("S-8", "glued, dotless host", "alice@localhosthttps://x.example/p", K)
add("S-8", "glued inside a user-info part", "http://localhost=alice@example.comhttps://x.example/p", K)

# ---- S-11  M0 :458
add("S-11", "own example", "git@example.org:fix the build", "=[REDACTED]:fix the build")
add("S-11", "bare name", "git@host.example:repo", M)
add("S-11", "upper .GIT", "git@host.example:Repo.GIT", M)
add("S-11", "nothing after the colon", "git@host.example:", M)
add("S-11", "the quoted form", "git@host.example.com:org/repo", K)
add("S-11", "starts ~", "git@host.example:~x", K)
add("S-11", "ends .git", "git@host.example:repo.git", K)
add("S-11", "~ not first", "git@host.example:a~", M)
add("S-11", "user-info exception", "ssh://git@host.example.com:repo", K)
add("S-11", "user-info exception, port", "ssh://git@host.example.com:22", K)
add("S-11", "dotless, not an address", "git@laptop:repo", K)

# ---- S-12 / S-15 / S-16  the user git glued to a following link
G = [
  ("own example", "b.examplehttps", K),
  ("RULING 4: 1https", "b.example1https", M),
  ("RULING 4: http2", "b.examplehttp2", M),
  ("RULING 4: svn+ssh", "b.examplesvn+ssh", M),
  ("git+ssh", "b.examplegit+ssh", M),
  (".h2", "b.example.h2", M),
  (".https", "b.example.https", K),
  ("http", "b.examplehttp", K),
  ("upper HTTPS", "b.exampleHTTPS", K),
  ("ssh", "b.examplessh", K),
  ("s3", "b.examples3", M),
  ("h2", "b.exampleh2", M),
  ("ipfs+x", "b.example+https", M),
  ("hyphen before", "b.example-https", M),
  ("scheme with hyphen", "b.examplechrome-extension", M),
  ("scheme with dot", "b.examplecom.apple", K),
  ("dot then digit then letters", "b.examplea1.bb", K),
  ("digit and one-letter label", "b.examplea1.b", M),
  ("scheme ending in dot", "b.examplehttps.", M),
  ("digit earlier in host", "b3.examplehttps", K),
  ("longer host", "host.example.comhttps", K),
  ("scheme as the last label", "bexample.https", K),
]
for label, run, want in G:
    add("S-12", "git glued: " + label, "git@" + run + "://x.example/p", want)
for label, run, _ in G[:6]:
    add("S-12", "other user glued: " + label, "alice@" + run + "://x.example/p", M)
add("S-12", "git glued: leading dot", ".git@b.examplehttps://x.example/p", K)
add("S-12", "dot-git user glued (another user)", "x.git@b.examplehttps://x.example/p", M)
add("S-12", "git glued, in text", "see git@b.examplehttps://x.example/p now", K)
add("S-12", "git glued, in parentheses", "(git@b.examplehttps://x.example/p)", K)
add("S-12", "git glued, link with password", "git@b.examplehttps://u:pw@x.example/", "=git@b.examplehttps://[REDACTED]@x.example/")
add("S-12", "git glued to file:///", "git@b.examplefile:///etc/hosts", K)
add("S-12", "git glued, dotless host (not an address)", "git@localhosthttps://x.example/p", K)
add("S-12", "git glued, inside user-info", "http://localhost=git@example.comhttps://x.example/p", K)
add("S-12", "alice glued, inside user-info", "http://localhost=alice@example.comhttps://x.example/p", K)
add("S-12", "mailto: is not a scheme:// link", "git@b.examplemailto:someone", M)

# ---- S-13  BACKLOG :1864
add("S-13", "quoted example", "scp notes.txt alice@host.example.com:/srv/notes/", "=scp notes.txt [REDACTED]:/srv/notes/")
add("S-13", "home path", "scp notes.txt alice@host.example.com:~/x", M)
add("S-13", "relative path", "scp notes.txt alice@host.example.com:x/y", M)
add("S-13", "bare file name", "scp notes.txt alice@host.example.com:file.txt", M)
add("S-13", "own counter: dotless", "alice@laptop:/srv/x", K)
add("S-13", "own counter: dotless, in a command", "scp notes.txt alice@laptop:/srv/x", K)
add("S-13", "numeric host", "scp notes.txt alice@192.0.2.1:/srv/x", K)
add("S-13", "user-info", "scp://alice@host.example.com//srv/x", K)
add("S-13", "own example", "git@example.org:fix the build", "=[REDACTED]:fix the build")
add("S-13", "git bare file", "git@host.example:file.txt", M)
add("S-13", "git .git then )", "(git@host.example:repo.git)", M)
add("S-13", "git with / (not claimed)", "git@host.example:/srv/x", K)
add("S-13", "git ~ (not claimed)", "git@host.example:~x", K)
add("S-13", "git .git end (not claimed)", "git@host.example:x.git", K)
add("S-13", "git dotless (not an address)", "git@laptop:repo", K)

# ---- examples quoted by older lines the new lines point at
add("S-15", "quoted example of :1859", "a@b.examplehttps://x.example/p", "=[REDACTED]://x.example/p")
