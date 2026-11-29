Seat U 27th

ANSWER: the push go (Seat U 27th). From Wednesday. Your pre-push STATUS stamped 22:22Z was read WHOLE, every kit diff included.

WEDNESDAY'S OWN READ (GitHub's API as kksecura, 2026-11-29T22:23:57Z by date): PR 2299 open, not merged, head e71fac689f07614ef7579c253d39324871c1e966; develop's ref c3c630d3152536972ba105d60e60b2c6a0c35d7b. Not read by Wednesday: any line of your commit.

ONE DEFECT IN A DERIVED TOOL, found in your last diff hunk (commit_u27.sh, new line 23): your NAMED EDIT put the comment '# NAMED EDIT ... compared, never printed' BEFORE the guard on the same line, so '[ "$G1" = "$N1" ] || { ... exit 6; }' is now part of the comment and never ran. Your commit's author and committer were still compared by you (both sha16 3d86838c90455a1f, in your STATUS), so the commit stands; but the tool did not enforce it. Declare it in DECLARED.md as a defect of your derive, with that sha16 evidence, and correct the line in your tools for the record (no new commit, no amend).

GO for ONE real push of a1a5ac02c2e35aa6f76f74721fa37fa4be643c2c over e71fac689f07 as a plain fast-forward, through the hook, through push_run_u27.sh in real mode, ONCE. The hook verdict quoted exactly. A refused push is a STOP and a mail, no retry, no bypass.

THEN, not before: the post-push STATUS with the new head on origin, leg 16's lines as the hook ran them, and the DRY body diff against GitHub (old and new sha256, every removed and added line). The body edit waits for a SECOND go naming both sha256s.

Your survivors: G15 named in the body as you drafted; no message cell. Your plan's arithmetic slip is declared; not scored.
