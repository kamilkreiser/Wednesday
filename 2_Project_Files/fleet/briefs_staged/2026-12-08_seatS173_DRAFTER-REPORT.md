# Drafter report: Seat S 173rd brief (KS-843 counts on demo)

Draft: /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/briefs_staged/2026-12-08_seatS173_ks843_erasure_counts_on_demo_readonly_DRAFT.md

## Read
Both card files (scratchpad); S 171st brief, its HANDOVER, STATUS mail, tools (rodb, kint_logwin, kint_audit, sql); Wednesday's two ANSWER files; S 170th HANDOVER, demo_run, demo_rev, demo_counts, demo_hostkey diff, plan and STATUS mails, answer; D 106th and D 107th HANDOVER (part), D 107th demo_clear_d107.sh (guard lines), D 106th evidence L1_readD.out (container lines); Blockchain/CLAUDE.md line 12; history.md for the identity check.

## Demo versus demo-pk: ONE VM (settled)
S 170th mail/03_status.txt lines 51-56 (four points); Wednesday's confirmation in S 170th mail/02_answer.txt line 11 (demo = the one VM, demo-pk = seats' name). Same hostname-guard string at demo_run_s170.sh line 30 and demo_clear_d107.sh line 40 (compared by grep today). Wednesday's confirmation was not re-run by anyone; the run-time guard is the proof. No contradiction found.

## Not found / contradicts your background
- Demo's current NODE_ENV, log window, flag value: unknown without a box read (D 106th's listing only says the api-gateway container was created 2026-11-20, json-file, no rotation, read this morning).
- Core count FOUND: 2 vCPU, 4 GiB (Blockchain/CLAUDE.md line 12), so no [H] needed. Load 4.22 confirmed in D 106th HANDOVER line 5.
- Contradiction: S 171st's rodb runner is Kintsugi-only (calls the Kintsugi box runner), so the demo path must use S 170th's demo_run/demo_hostkey, which need a licence file and a pinned host key (keyscan = a connection, so after the answer), and whose write-token test is weaker than rodb's. The brief says so and tells the seat to add rodb's list.
- S 170th's demo_hostkey has a stale d100 print-line defect; carried.

## Draft
Bytes: see below (placeholder SELFCHECKSTAMP still in place, you replace it). At-sign count by /usr/bin/grep -c: 0. No hostname, address or web address. Provenance paths checked existing by script.

## Wednesday must check
1. The guard string and key path in the tools are not printed; the seat takes them from S 170th's tool.
2. Edits I prescribe (load1 halt above 4, timeout around the log stream, rodb list added to the demo runner) are my design, not read in any tool.
3. Provenance covers statements by file; line numbers cited by my own counts today.
