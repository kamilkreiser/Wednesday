# Drafter report: gate 438 commission (KS-2400, PR 2308)

Commission: /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/briefs_staged/2026-12-07_gate_ks2400_commission.md (88 lines, 33086 bytes by wc at the time of this report).

## Read whole
- The model commission (gate 437, PR 2307).
- Seat U 30th STATE.md.
- The original build brief, the route H ANSWER, the U31 continuation brief.
- Both messages of /private/tmp/wed_newmail/batch_20261207T052422Z.txt (READY mail, then the STATUS mail).

## Read in part
- gate437 verdict.md (first 15 lines) and COMMISSION.md (first 8 lines, cut to 300 chars).
- model-routing.md line 108 only (cut to 300 chars; G1 row confirmed as tier 1).
- U-31st `out/` was listed only; no file under it opened.
- Not opened: DECLARED.md of either seat, mutants_summary.txt, push.txt, out/pgsrc/, the PR itself (no GitHub read).

## Could NOT confirm
- Every PR 2308 fact is the coordinator's relayed read; I made no GitHub read.
- Full 40-hex develop tip: only the 12-hex prefix was given.
- Body sha256 and at-sign count: not given.
- The Opus model id: not given.
- That the exact fragment paths exist as named: carried.
- Line numbers cited inside the commission for the builders' STATE.md are from my read of that file; the line numbers for snapshot.ts (about 30 to 36) are from the original brief, unchecked.
- I did not read the actual scripts, the guard, the Dockerfiles or the compose files. Question wording about "cells C8, C10, R1/R2" is the builders' names from STATE.md.

## COORDINATOR TO FILL slots (6 occurrences, 4 distinct facts)
1. Full 40-hex develop tip (SUBJECT section, base sentence).
2. PR body sha256 and its at-sign count (SUBJECT section, same bullet).
3. PR 2308 pins as re-read at launch, plus the date (PROVENANCE, coordinator's stamp, first line: slot plus its "read" date).
4. Opus model id for this gate, plus the date (PROVENANCE, coordinator's stamp, second line).
Also stamped by the coordinator: the final SELF-CHECK line holds the required literal placeholder `@@SELFCHECK@@` (the only at-signs in the file).

## Departures from the model
- Added a Docker section (daemon not started, `g438-` prefix limits, `docker info` rc and first line twice, NOT TESTED if down) and a "WHAT A DOCKER DAEMON WOULD HAVE ADDED" verdict section, since the builders had no daemon.
- Added one allowed external read (Docker Hub public tag API, GET only) because the repo's CLAUDE.md forbids external fetches unless instructed, and question 2b needs it.
- Added "do not run any script in the builders' record folders" (mail, push and network scripts live there).
- Kept the model's shell rules, lane rules, no-cd, GitHub-read-only rules; dropped all 2307 facts (singpass, actor source, seven files, hashes, 436/437 stamps). Gate 436 is still referenced once as the source of finding G436-2306-9 (same CI failure), which is a real fact from the builders' brief.
- Questions restructured to 12 (model had 9) to cover: the digest/pin, the 18-vs-15 hazard, the restore-client binding, BASES/LOCAL_BASES equality, guard false-pass hunt, `--live`, deploy-affecting scope, CI job that should now go green, fragments.
- Added a "WHAT THE BUILDERS SAY, CARRIED WITH ITS SOURCE" section and a "THINGS YOU MUST TREAT AS PROMINENT" section (the nine items from the brief) in place of the model's carried-figures paragraph.
- Provenance lines in the form `fact | source | read 2026-12-07`; the stamp lines carry slots, not invented values.

## gate438 ls result
`ls /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/qa-checks/ | grep -i '^gate43'` printed gate430 through gate437 (positive control: gate437-ks2396-singpass-actor-source present). No folder beginning `gate438`. Proposed lane gate438-ks2400-apk-pg-client-guard is free.

## Record folder top levels
`/Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-07_seatU-30th/`: board_read.py, DECLARED.md, mail, out, preflight_verbatim.txt, public_facts.py, read_inbox.py, send_mail.py, STATE.md, wait_mail.py.
`/Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-07_seatU-31st/` (exists): DECLARED.md, mail, mutate.py, out, preflight_at_boot.txt, preflight_driver.sh, push_driver.sh, send_mail.py, STATE.md, wait_mail.py.
U-31st `out/` holds (listing capped at 30 names): aside, boot, boot_docker_info.txt, boot_lsremote.txt, boot_status.txt, build_shared.txt, docker_info_before_push.txt, driver_run1.txt, driver.txt, fragments_check_with.txt, fragments_check_without.txt, gh_user.txt, ks2366_after_generate.txt, lock_holder_released.txt, mutants, mutants_summary.txt, npm_ci.txt, post_push_lsremote.txt, pr_2306.json, pr_2307.json, pr_create.txt, pre_push_lsremote.txt, preflight_plain.txt, preflight_run1_failed.txt, preflight.txt, prisma_generate.txt, push_driver.txt, push.txt, t.txt, watch_after.txt.

## wc of the commission
88 lines, 33086 bytes (`wc -c -l`).
