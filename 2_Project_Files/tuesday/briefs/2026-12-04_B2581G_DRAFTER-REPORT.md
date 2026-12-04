STARTABLE: YES (kit B2581G re-measured whole at MPS code main 3a029558 = the squash of MPS #240, which LANDED 2026-12-04T04:52:05Z; PART C is now runnable; every slot is Tuesday's; stamp_check exit 0)

# B2581G DRAFTER REPORT: seat R400, MPS + Composer records (sweep lanes MR2 + CR2), second drafter

Re-commissioned drafter (Opus), read-only. Clocks by `date`: first 15:56:32, last before writing this report 16:05:45 AEDT, 2026-12-04. Scratch: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s379/d2581G/` (`kit.orig.md` = the first drafter's kit as found, sha256 `8a24ed93...`; `edit1.py`, `edit2.py` the corrections; `jr.py`, `mps/`, `pcomp/`, `raw/`, `evid.py`, `ext.py`, `build.py`, `scan_report.txt`, `dry/` (32 filled texts), `labelcheck.py`, `side.py`).

Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-04_B2581G_SEAT-R400_mps-composer-records-mr2-cr2.md` (rewritten by temp file + `os.replace`, 87899 bytes). Sidecar beside it: 112 claims, 112 measured, `stamp_check.py` rc 0.

## BLUF
- The first drafter's kit (15:53) was sound in shape and in its frozen texts. Every fact it cites re-read the same, except one: **it said MPS #240 was OPEN. It merged at 15:52:05 AEDT as `3a02955851a938df9e68417285012fee51851c00`**, which is now MPS code main.
- I corrected BLUF (1), (3), (4) and (5), THE POINTERS, REFUSE 4, the PART C gate note and the hand-off items. I added the fills `<<PER-240>>` and the NONE form of `<<PER-434>>`, so ENTRY-C3 and CL-1 do not claim notes that slot V4-NOTES did not post. I re-attributed one ENTRY-C1 sentence ("106 of 114" comes from the landing text, not the verdict) and toned down one ("none on behaviour").
- I added `row B2575-OWED-1` to the exempt list. Without it the MPS scanner reads `bnum` 1 on CL-1. That is measured: the earlier drafter's claim of a clean scan was never run, and its `build.py`/`scan_report.txt` did not exist.
- I filled all 23 `??` labels (char counts and sha256 over the UNFILLED text). The 26 labelled texts check by program, with 0 bad.
- No slot was filled. The `_{4}` count is 14 (control +1 reads 15).

## Facts re-measured (instrument; control)
- **MPS PR 240.** `gh api -X GET pulls/240` (15:56:56):
  - merged true; `merge_commit_sha` 3a029558...; head `3fb8e262cc222e3344df8317f96bfe3f46a04214`; base 88b8cb93; merged_at 04:52:05Z; 3 files, +298 -2.
  - The squash has parent 88b8cb93. Its tree `aaa2fe8f` equals the head's tree.
  - `compare 3a029558...main` reads identical. Open PRs 0. Control: pulls/99999 returns 404.
  - Check runs: head 9/9 success. Squash 7 runs at 15:57 (4 success, 3 null), then 8 runs at 16:05 (7 success, 1 null). `<<CH240>>` is read at the write, and a run that is not success HOLDS PART C.
- **MPS #239 and #238.** Both read by GET, and every number in ENTRY-B1, ENTRY-C1 and COM-V4A/B matches:
  - #239: merged 00:27:02Z, 6 commits, 15 paths +1006 -44, tree 492992e8 = head ade3662c's, 9/9 checks on the head and 8/8 on the squash, parent 56be6107.
  - #238: merged 05:20:40Z, 2 commits, 7 paths +144 -10, tree 5c795ab7 = head 2ed853b2's, 9/9 and 8/8, parent c8f27f9e.
  - PR to squash mapping: #226 ec281cfb, #228 56f508a7, #230 c295071b, #231 1cf29eae, #232 37e43b95, #233 10b7bbdc. Each is an ancestor of 3a029558 (behind 0). Control: an all-zero sha returns 404.
- **Pointers** (`evid.py` over raw files at 3a029558): every P-row is on its named line with a last-character mutant reading 0. That covers P01 :623, P04 :24, P05 :73, P07 :677, P10 :513, P11 :318, P15 :81, P16 :76 (and :80), P21 :304/:308 and P22 :771. Also: the e2e spec has 1 `test(` (:41), and `deploy-package.py` has `ROLLFORWARD_FLOOR` at :662.
- **MPS root.** main = HEAD = b9102fcb. Newest heading C-210 at :3839 of 3844. CLARIFICATIONS is 1491002 bytes, equal to HEAD's. ` M` is shown for history.md, BACKLOG.md and JIRA.md only. No remote, MERGE_HEAD or index.lock, and no `2581` ref.
  - Prior work: `MPS #238`, `56be6107`, `B2561E`, `41700`, `MPS #239`, `88b8cb93`, `MPS #240`, `3a029558` and `B2581G` each read 0 0 0 0 (`grep -c -i -F`). Control `MPS #236` reads 4 1 1 2 by lines and 4 1 1 3 by occurrences; the old kit said "4 1 1 3" without the frame, now stated.
- **Composer.**
  - Root main = HEAD = 364a8981. Newest heading C-164. BACKLOG has 494 lines, row 21 at :25, row 252 at :248, max row 498. JIRA.md has 69 lines. History's newest entry is at :3. `41704`, `B2561E` and `B2581G` read 0 (control C-164 reads 2 3 1 2).
  - **New:** the root shows 4 unrelated ` M` Briefs STATUS files (B26, B298, B344, B426). They are now named in BLUF (5) and REFUSE 4 as not a refuse.
  - Code main is 132e461f (compare identical, 0 open PRs). Both CONTENT_HASH blobs at main equal 58ccf134's (23cd95f5..., 09d597c6...).
- **Jira** (`jr.py`, every comment; the content is byte-identical to the first drafter's dumps):
  - 431 Backlog 1/41444; 297 Backlog 8/41636; 434-439 Backlog 0 each; 440 1/41700; 121 3/41701; 427 Done 2; 233 Done 8; 82 1/41659.
  - PCOMP-8 Done 3/41704; PCOMP-91 Backlog 1/41683, labels unchanged.
  - Controls: MPSCALC-99999 and PCOMP-99999 return 404.
  - Census: MPSCALC 272+169=441 and PCOMP 60+71=131.
  - Markers: all 8 of this kit read 0; controls 238-440 and 238-121 read 1 each.
- **Scanners.** Copies match their sha256 (d21a053d..., 2015cfcf...): ALL CONTROLS FIRE, CONTROLS OK and JIRA CONTROLS OK. All 32 filled texts, including the NONE forms, read 0 hits. All wrapper controls fire. T5 `product owner chose` reads 0 (planted control 1).
- **Sources.** Every source sha256 the kit cites equals what I read: B2546M VERDICT/landing, B2565 VERDICT/landing, B2579 VERDICT and B2575. B2575 JT-1/CL-1/BL-1 are at :121-127, :130-138 and :141-150 with the kit's char counts and sha256.

## Frozen client-board sentences and their sources (Jira texts)
- **COM-431** (B2561E frozen, sha 20cf3dbc):
  - #226 = ec281cfb, an ancestor, by GET.
  - test_infra.py :318 and :513 by evid.
  - "four lines met, the third by the sub-test label only": comment 41444 reads "3. the first failure printed names the key of the defect: MET BY THE SUB-TEST LABEL ONLY".
- **COM-297** (sha 4a398f8f):
  - #230 = c295071b and #232 = 37e43b95, by GET.
  - smoke.spec.ts :76 and b46-home.spec.ts :81 by evid.
  - Landing comments 41507 (2026-11-26) and 41636 (2026-12-02), read whole.
- **JT-1** (B2575 frozen, sha e7ff0d23): the ruling's words and its store time are those of B2575 Stamp S3 (`b, Refuse it for that user`, ruled_ts 2026-12-04T14:36:58). Squash 88b8cb93 by GET.
- **COM-V4A/B:**
  - The #239 numbers are by GET (above).
  - The V4 lines come from landing.txt B2565 (the tickets' bullets).
  - "go with findings, no Blocker and no Major" comes from the B2565 and B2579 verdicts.
  - The #240 sentence matches B2579 section 1 and PricingPolicy.cs :304/:308 at 3a029558.
- **COM-P91** (B2561E frozen, sha fb8dc841):
  - 58ccf134, 5db37614 and the demo date: Composer C-163 :3042.
  - The four engagements read-only, backup, previous build, preflight: C-163 :3046-3049.
  - Migration 0021 applied 2026-10-09: Composer CLARIFICATIONS :1034 (the C-65 heading).
  - No fresh review engagement: comment 41683.
  - Same release files: CONTENT_HASH blobs, above.

## D-decisions (mine)
- D-1: I kept every slot's default (JIRA DRY, PR240 NONE, ...). Only the slot descriptions above the Stamp changed.
- D-2: I left frozen texts untouched apart from the two ENTRY-C1 phrases and ENTRY-C3's per-ticket fill. Their new sha256s are in the labels.
- D-3: I kept the commission's STOP rule for PART C as written.

## Q-questions for Tuesday (each with a default)
- Q-1: Stamp PR240 as `3a02955851a938df9e68417285012fee51851c00 3fb8e262cc222e3344df8317f96bfe3f46a04214`? Default: yes, since GitHub shows it merged. The squash's last check run was still null at 16:05, so the seat holds PART C until it concludes.
- Q-2: V4-NOTES ALL (JT-1 plus 5 landing notes on 434-438)? Default: ALL, if PR240 is stamped.
- Q-3: MOVE-OLD (431, 297) and PCOMP 91? Default: NONE, as at the morning stamp. Nothing new was measured on either.
- Q-4: Does the `held` label on PCOMP-91 still have a holder (C-71 COMP-1 (b))? Default: NONE, so it is not moved.
- Q-5: MPSCALC-82 is outside the list. Default: it stays outside.
- Q-6: Gate tier? Default: G2 (Tier 3 records), following the wave's form.

## UNMEASURED
- Whether the squash's last check run ends in success.
- The Composer `.tools/b2120/scratch/names.json` content: it is loaded by the scanner and not printed.
- CL-1's "Not taken: a ... c ..." option labels: these are Tuesday's card print relayed in B2575, and no card was read here.
- Whether lane F (M189) lands before this seat runs. OWED-3 stays accurate either way.

## Outside the fences
None. GitHub GET and Jira GET only, under each project's own credentials, read in-process. Git read verbs only. No write in any project, no card or board read, no host HTTP, no az, ssh or docker. The kit text carries the tool name `kam_rulings_today.sh` and the repo identity email in instruction lines only; neither is in any text a seat posts or commits.
