# Drafter report, Seat U 38th brief (2026-12-08)

BRIEF: 2026-12-08_seatU38_ks1148_restore_local_secrets_on_the_runner_DRAFT.md. 13,934 bytes (wc -c, cap 14,000). At-sign count 0 (control: a test string with one at-sign counts 1). PROVENANCE lines 10, all in the exact form (a form-matching count gave 10 of 10). One RULED BY KAM line, one MODEL-TBD, no SELF-CHECK.

## Gaps and contradictions between the sources
- U 37th's brief called the clone "clean" only at its start. The HANDOVER's final state does not say clean. The brief makes U 38th prove clean at b13df8c34903 read-only, else clone fresh. I ran no git there, so I did not check.
- Your task text says U 37th's record folder holds a `mail/` folder. It does not: mail files (mail_01 to mail_05, answer_*.txt) sit in the record root.
- READY says "6 ln lines" and the block has 6 (lines 173, 176, 179, 279, 281, 283). All six are in "(G166) ... append" cells, none in a failing cell.
- U 37th's HANDOVER gives a second possibility (GNU ln without -n writing a link INSIDE the real node_modules). Brief B5 asks the seat to look.
- The grant row, KS-1977 text and the PR body were not read by me (see below).

## MY READ (HYPOTHESES to test, not a cause). Files: s-u37-a, read only
- Suite 50-53: exits 0 with SKIP if dotenv is missing in Blockchain/Dev, or docker compose is missing. With no node_modules on develop's run the suite would never have run its cells. This fits "not FAILED on develop".
- Suite 95 (in new_clone, 87-99): `ln -s "$DEV_DIR/node_modules" "$dev/node_modules"`, no -n. An existing link to a directory makes GNU ln put the link inside it ("node_modules/node_modules"). What makes the second call for the same dir is NOT found; form_cell (245-257) calls new_clone once per cell.
- Suite 109 (run): `env -i HOME=... PATH="$PATH" ... bash <script>`. Failing cells pass PATH="$ND" or path_without docker (379, 384, 649).
- Suite 373-378 path_without drops EVERY PATH dir that holds docker. If docker is /usr/bin/docker on the runner (and /bin links to /usr/bin), bash is gone from the cell's PATH and env exits 127 before the script starts. That matches 127 with .env unchanged and the message cells "no". The Mac keeps docker in /Users/kamil/.docker/bin (HANDOVER), so it passes.
- Script exit 3 sites: `cannot` (118) and `refuse` (117); the docker check is line 261 (message "docker is not on PATH"), compose check 262. Lines 257 and 259 call `head` and `tr` first: on a PATH without /usr/bin they would fail, so the message could differ even once bash is found.
- If this holds, the fault is in the fixture (a cut PATH that removes bash), not in a user-facing script path. Unproven. KS-1977 not read.

## U 37th's HANDOVER
It HAD the new section at my last read: sha256 79f1544eed5a168a5b1df3d659313d1e71c3f1931a6555e9f5592cb3234aaa08, 9,844 bytes (it was 9,610 bytes at an earlier read in this task, so it is still changing; the brief tells the seat to read it whole).

## Tools keyed to U 37th (would refuse another seat)
- send.py line 49: body must start "Seat U 37th" and subject contain "(Seat U 37th)".
- await_answer.py lines 1 and 24: filters on "(Seat U 37th)".
- c65_push.py lines 7, 8, 9, 10: record folder, clone s-u37-a, branch, a fixed HEAD (b13df8c...). A second commit needs all four re-keyed; it asserts HEAD equals the old sha and a clean tree.
- inbox.py: no seat name found by search (control: the other three matched).
Brief tells the seat to make its own re-keyed copies.

## Not read
Job logs (whole), pr_body.md, live PR, KS-1977, EXPIRING-GRANTS.md line 11 (quoted from the U 37th brief), decision card, .githooks/pre-push, the rest of the suite beyond the cited lines, run-shell-suites.sh, whether s-u37-a is clean (no git run).

## Model recommendation
Opus: cause-finding across a 850-line shell suite and a security-sensitive script, with a push through a 15-minute hook, is the same row as U 37th (C3). Sonnet is enough for the mail and PR-body steps only.
