STARTABLE: YES (after Tuesday's stamp: S1, S2, S3 the ruling, S5 Q-1 to Q-8, S7, S8)

# B2575 DRAFTER REPORT: kit SEAT-M188, MPS group size / sites refusal over a manual line

## BLUF
Kit `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-04_B2575_SEAT-M188_mps-group-size-manual-line-refusal.md` (+ `.measured`; `stamp_check.py` rc 0, 74 of 74 claims measured). It is one Opus C3 build: a new step in `PricingPolicy.Apply`, placed after step 2 (the manual-line rule). On an edit by a caller without Seller AND internal-metrics, it refuses a change to the `fleetQuantity` or `sites` of a section that holds a stored manual line whose rule is unset, PerDevice or PerSite. The refusal is 403 `MANUAL_ITEM_FORBIDDEN`, with one of two frozen sentences in the project's I-2 style. `docs/API.md` changes in two places. There is one new partial test file with 8 cells (R1 to R8) and 8 mutants (MR1 to MR8), one per cell. The branch gets one commit and a plain push, with no PR. The contract file and the web copies do not change. G1 gate after. Nothing is deployed. The kit also carries the records texts: JT-1 (a Jira comment for MPSCALC-434, ready to post now), CL-1 (the CLARIFICATIONS entry) and BL-1 (the answered BACKLOG question plus a stub-drift row).

## Facts re-measured (instruments)
- Main = `88b8cb937512a4d876934cbe2878df22ae40824d` (gh GET 14:39:49) = the PR 239 squash (one parent). Open PRs 0. `heads/b2575` 0 refs (control: b2561c 1).
- At 88b8cb93, PricingPolicy.cs (279 lines) has no FleetQuantity or Sites comparison (read whole). The VERDICT's reading holds.
- The ruling card was printed with `decision_queue.sh show` into the scratch file card.txt (1 id hit): status ruled, choice b, ruled_ts 2026-12-04T14:36:58+11:00.
- Jira: MPSCALC-434 and -438 are both Backlog with 0 comments. The JQL in the kit finds 47 keys and none of them holds this rule. Keys created since 12-03: 0.
- Seat M188 is free: 0 kits of 12-03 or 12-04 name it (control M187: 13). No MPS panes, no locks (14:43:01).
- Records scan: a copy of the project scanner `.tools/b2529a/scan.py` (sha256 d21a053d...2514; its controls fire) plus the wrapper controls finds 0 hits on JT-1, CL-1 and BL-1, filled with sample values.

## D-decisions (the drafter's)
- D-1: M188, branch `b2575/m188-mps-group-size-manual-line-refusal`, base 88b8cb93.
- D-2: an absent section reads as (null, null). This closes a way round that takes two saves: drop the group, then re-add it at another size. PurchaseValidation stores a line whose section is missing.
- D-3: no openapi.json change, so no sync is needed.
- D-4: the seat writes no record. The records texts are frozen in the kit.

## Q for Tuesday (each with a default)
Q-1: "manual-priced" means rule unset, PerDevice or PerSite (default). Alternative: any manual line.
Q-2: absent sections are judged (default).
Q-3: 403 MANUAL_ITEM_FORBIDDEN (default). Alternative: 400.
Q-4: the comment goes on MPSCALC-434 only (default).
Q-5: the contract file does not change (default).
Q-6: the next MPS records pass writes CL-1 and BL-1 (default).
Q-7: sites are compared in order (default).
Q-8: Opus, builder C3, gate G1.

## UNMEASURED
Nothing was compiled or run. Every cell status, mutant red set and suite count is PREDICTED. The premise of cell R8 (b) is unverified: whether the Api stores a draft whose sections lack `office`.

## Outside the fences (disclosure)
I first ran `decision_queue.sh show` once to the terminal, not into scratch. I then re-ran it into the scratch file `card.txt`. The card's option c names a person; that name appears in no kit or record text (scan: 0 hits). No project write. No Jira write. Git and gh calls were read-only. Scratch is at `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s377/d2575/`.
