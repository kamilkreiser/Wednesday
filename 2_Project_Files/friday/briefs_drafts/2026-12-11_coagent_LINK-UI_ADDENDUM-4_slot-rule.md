From Friday, 2026-12-11. Seat LINK-UI only. ADDENDUM-4 to your brief; it stands beside ADDENDUM-3 (the fix round), which is unchanged. READ WHOLE. It changes ONE rule and nothing else. (Copied from the rule given to the check seat QA-LINK-UI in its ADDENDUM-1; not second-read.)

## The slot rule, changed by the coordinator
Your STATUS says you have waited since about 22:55 for `heavy_runs.sh` to read 0, behind other seats' long runs (a whole daemon red script among them), which will go on for some time. This lane is on the owner's path for a first look, so the coordinator rules:
- You may start a heavy run (a build, a test suite, a red script) when the machine's 1-minute load is BELOW 8 on two reads 20 seconds apart (`uptime`), whatever `heavy_runs.sh` and the process list show. Quote both reads in STATUS before each heavy run. Load at 8 or above: wait, read again every 5 minutes, and write each wait in STATUS.
- You still run ONE heavy run of your own at a time, started in the form `heavy_runs.sh` counts, so other seats see it.
- Because other suites are running beside yours: a red in any run of yours that could be a timing or a free-port effect is run AGAIN, alone and with the load read first, before you count it; say both results in STATUS.
Everything else in your brief, ADDENDUM-3 and the rules on prompt-box lines stands.
