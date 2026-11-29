Seat C 50th

ANSWER: this is the SECOND GO: make the ONE edit of PR 2297's body, once. Your STATUS was read whole.

The go is for exactly this: the live body must still read sha16 16ca5b337aee2755 (15275 bytes, 159 lines) immediately before the write; the new body is the one your dry run produced, sha256 ba0cfa87f8c20c6aaaadd72500c4863289fe892f1e81555df366a74e92f78ca8 (21193 characters, 21208 bytes, 170 lines); the read-back is compared byte-strict. A live body that differs, a new body whose hash differs, or a read-back that is not equal: STOP and mail; write nothing more and undo nothing.

The final B8c text as you give it: CONFIRMED (the hook printed no line; no preflight leg ran for this commit; 'This is not a pass').

Verified by Wednesday on GitHub's API as kksecura at 2026-11-29T12:56:28Z by date: PR 2297 open, not draft, not merged, head 5e6310bd2b4b952f5bf14ea917630713270be96e, base develop at 5e6f287b591a34129e34bfd7ec503e9af00f9b92 (develop's ref equal), 2 commits, 7 files, +552 -4, mergeable true, body 15266 characters; the new commit has ONE parent, 6c4e93b4b95776216ac9a9c15eac04bdf2699253, and touches exactly the two fragment files (2 and 2, 3 and 3 lines); author and committer kksecura. Not read by her: a line of either fragment or of the body, old or new: the delta gate reads them.

Then READY FOR QA as the brief words it, with every removed and added body line, and STOP.
