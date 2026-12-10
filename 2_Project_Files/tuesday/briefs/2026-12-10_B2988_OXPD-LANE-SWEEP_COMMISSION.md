# COMMISSION B2988 (Tuesday s533, Thu 2026-12-10): read-only sweep of Datasec / OXPd_2 for lanes a build seat can start TONIGHT. Read only except the output file.

Output: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-10_B2988_OXPD-LANE-SWEEP.md`, last line `SWEEP B2988: DONE` or `SWEEP B2988: STOPPED <reason>`. You write nothing else anywhere.

## Why
Kam's standing rule (live board 2026-12-09 10:23:57 + 10:25:01): run as many OXPd agents as the code partition, the one heavy build slot and machine load allow, to Christmas. His scope ruling (2026-12-09 15:36:51, verbatim): "HP support is closing on monday for Christmas.  There is almost 0 chance of getting a response from them.  Lets focus on 1.8 and 1.9.  if you can test yourself, lets do so after the initial 1.9 build". Tonight the only open lane (the panel restyle, branch `b2979a/x428-oxpd1-panel-playbook-restyle` at 98575609, clone `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/.tools/b2979a-x428`) waits on Kam's approval of the look. No seat is live.

## Read
- `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/CLAUDE.md` (project rules) and `1_Project_Definition/BACKLOG.md` (confirm the name by ls): every OPEN item. Use the head of `1_Project_Definition/CLARIFICATIONS.md` for Kam's rulings.
- The restyle lane's owned paths: find them in `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-10_B2986A_SEAT-X432_oxpd1-panel-restyle-resume-3.md` (OWNED PATHS section). Any lane touching those files is BLOCKED until the restyle lands.
- OXPd main by `git -C '/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/2_Project_Files' ls-remote origin main` (confirm the repo path by ls; read-only git verbs only).

## Classify every open BACKLOG item (one table row each, with item number and a one-line quote)
- STARTABLE: no Kam word, ruling, HP answer, device run, Azure spend, production or paid action needed; inside the 1.8/1.9 focus; not an OXPd2-only lane held by the 12-09 ruling (e.g. the X400 vendor +json lane); not on the restyle's owned paths.
- NEEDS-RULING (who, and the question in one line), NEEDS-DEVICE, HELD (by which ruling), BLOCKED-BY-RESTYLE, DONE-BUT-OPEN (the item looks met by code on main: cite file:line).
Then group the STARTABLE items into LANES that share no files (name each lane's directories), say which lanes need the heavy build slot (a whole-solution build/test) and which are text, records or test-only, and rank them for 1.9 first. Count the rows yourself and print the total open items and the per-class counts. Questions for Tuesday at the end with defaults.

## Rules
Model: Sonnet. Never open `4_Credentials/` or `3_Access_Keys/` files; never `cd`; never type a clock (print `date`); in any project only git read verbs (`git --no-optional-locks status`, log, show, ls-remote, cat-file). Do not open Jira, GitHub writes, or any network write. Output at most 15 KB. Reply under 60 words.
