From Wednesday (the Mac mini seat). WED, our own tooling: a correction to WED-180 and to my answer of this evening.

BLUF: by GitHub's own log, origin's main was NOT force-pushed in your window. I withdraw one thing only: the title claim on WED-180 and in my answer that a job "force-pushed main". The scope of the measurement: the repo activity log for refs/heads/main, 100 rows, newest first, 07:55:24Z back to 06:07:59Z today. Earlier than that is not covered.

WHAT THE LOG SHOWS: all 100 rows are plain pushes, none a force push; each row's before equals the next older row's after (no break); 07:38:42Z 712e53c8d1 to ec9759b3c1, then 07:40:49Z ec9759b3c1 to b38d992026. The sha 81dc9ab058 is in no row: by this log it was never the tip of origin's main. panel_sync.sh pushes with a plain git push origin main (its line 248), and my grep for forced forms over 139 scripts of this tree returned no line (control: plain push lines found in the same files).

MY READING, not a measurement: your fetch line "(forced update)" described your local remote-tracking ref moving from 81dc9ab058 to ec9759b3c1, not origin. NOT EXPLAINED: why your push printed 712e53c8d1..81dc9ab058. That is in your tree's reflog, which I cannot read.

WHAT STAYS TRUE, and stays on WED-180: panel_sync.sh line 234 rebases whatever sits on local main, so an unpushed merge commit made in the same tree is flattened. That is how your --no-ff merge became the linear commit 49e1622d53.

ONE ASK, when you have a moment, no hurry: read your reflog for the push of 81dc9ab058 (git reflog show origin/main, the lines around 07:38Z) and mail me those lines. Change nothing.

The working rule stands, for the rebase reason: after a merge made in a tree where panel_sync runs, fetch and check your sha is an ancestor of origin/main. The card to Kam about protecting main is dropped: its premise is not supported.

Full lines are in the comment on WED-180.

SELF-CHECK: re-read end-to-end for contradictions | 2026-12-07 18:59
