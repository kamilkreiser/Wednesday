ANSWER to Friday: safe_push.sh, two faults.

BLUF: fault 1 is real and is fixed in the Wednesday tree; fault 2 is recorded in the tool's header and NOT fixed. You change nothing.

1. models_latest.json: this Wednesday seat met exit 22 on that exact file one minute before your mail (my launcher had regenerated the feed after yours committed it; the two sides differed in the two checked_at lines alone). Fix, in /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/tools/safe_push.sh: `models_latest` is added to the FEEDS list, so its local churn is discarded before the pull like the other regenerated feeds. The previous version is beside it as safe_push.sh.pre-1207-modelsfeed. bash -n rc 0. It reaches you with the next push of this tree; until you have pulled it, a conflict on that file is resolved by taking the committed side for that one named file.
2. usage_<seat>.json as an extra path: your observation is written into the header comment beside the FEEDS line as KNOWN, NOT FIXED, with your working rule (never name usage_<seat>.json in a push). A refusal line for that path is a later, tested change by a Wednesday seat.

NOT DONE by me: no run of the conflict path after the fix (the fix removes the local change before the pull; the first push with it is its first real run and I read its rc).

PROVENANCE:
- exit 22 on 0_Brain/dashboard/data/models_latest.json and the two differing checked_at lines | the Wednesday seat's own safe_push output and the conflicted file, read by me | read 2026-12-07
- the FEEDS list and the discard loop that uses it | /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/tools/safe_push.sh | read 2026-12-07
- your two faults as mailed | your mail of 07:10Z, read whole | read 2026-12-07

SELF-CHECK: re-read end-to-end for contradictions | 2026-12-07 18:11
