STARTABLE: A (B2832A, NexusAI N228) YES; B (B2832B, MPS M195) YES. Both after Tuesday's stamp (slots `____`). Drafter B2832, 2026-12-08 about 21:3x to 21:55 AEDT.

## BLUF
Two blank-slot Sonnet records kits, `stamp_check.py` exit 0 on both (A 23 claims measured, B 16). Frozen texts sit in the s487 state dir, scanned clean with the seats' own scanners. The sweep premise for RD-1079 was wrong and is corrected below.

## Kits
| | A | B |
|---|---|---|
| Path | `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-08_B2832A_SEAT-N228_nexusai-records-rd1084-1080-1079.md` | `.../2026-12-08_B2832B_SEAT-M195_mpscalc-records-434-440.md` |
| Bytes | 9879 (+ `.measured`) | 10013 (+ `.measured`) |
| Texts (frozen) | `fleet/state/s487/d2832/texts_n3.txt` 5334 B, 19 lines, sha256 `f850ac5e...` | `texts_m2.txt` 6540 B, 32 lines, sha256 `9956c7fb...` |
| Read list | kit + texts + scanner 6267 + NexusAI CLAUDE.md 36904 + two verdicts 21142 = about 79.5 KB (ranges for the C section tails extra, under 100 KB) | kit + texts + scanner 3308 + CLAUDE.md 8103 + V4 tests 35079 + C-79/C-209/C-213/C-220 ranges about 16 KB = about 63 KB |
| Seat grep | `SEAT-N`: highest N225 on disk; N226 is B2831A's file; N227 left to B2831B; mine N228 | `SEAT-M`: highest M194 (B2821D); mine M195 |
| Model | Sonnet, `fleet/specs/model-routing.md` row C7 line 97, `claude-sonnet-5-5` (`models_latest.json` line 23) | same |
| Gate tier | G2 records (no code byte); Tuesday opens and lands the history branch by merge commit | G2 records; root repo has no remote, one ff-only commit |
| Last line | `READY B2832A-N228: ...` | `READY B2832B-M195: ...`; both match status_watch.sh line 56 marker `"READY B"[0-9]*` (yes) |

## Premises re-measured at main (by GET)
- NexusAI main `2370e3b4` (PR 305), 0 open PRs. MPS main `7b6240b5`, 0 open PRs, 12 of 12 checks success.
- **Corrected:** the sweep's "RD-1084 landed 19:34" is UTC; PR 305 merged 2026-12-08 06:34:26 AEDT.
- **Corrected:** RD-1079 did not land as PR 298 (a history PR). It landed as PR 292, recorded in section 126 and by its own comment 41746 (2026-12-05), which says the ticket stays To Do because entries written without a birth time are still open. Kit A reads it and writes nothing unless slot MOVE-1079 reads MOVE (default STAY).
- RD-1080 (PR 299) and RD-1084 (PR 305) are To Do with 0 comments: premise holds. CLARIFICATIONS last entry C-367 / section 128 (new: 129, C-368, C-369); MPS highest C-221 (new C-222, C-223).
- MPS 434 to 438: To Do-equivalent Backlog, landing notes say acceptance "not read line by line"; the wire names are in openapi at main; 25 cells exist in `QuoteApiTests.V4Contract.cs` (DERIVED from names, bodies not read by the drafter). 440 keeps its Q4_26 clause NOT MEASURED (confidential book): kit B never writes it. 442 untouched.

## Partition (by program, with control)
- A writes only CLARIFICATIONS.md (outside the repo), a HISTORY.md branch, three Jira keys. Checked against the N226 kit (`grep -c` of CLARIFICATIONS.md or HISTORY.md: 2 lines, both read or forbid) and the X367 kit (1 line, forbid); control: the same grep over A's own kit reads above 0. The OXPd and MPS kits own nothing under the NexusAI tree.
- B writes four root records files and Jira MPSCALC; M194 (B2821D) owns one new test file under `2_Project_Files`: disjoint. B2830B/C and B2829 own OXPd paths. B2831B was not yet on disk at my end (not checked).

## Questions with defaults (none needs Kam)
- A: Q-1 move RD-1080 and RD-1084 to Testing (default MOVE both); Q-2 RD-1079 (default STAY, no ticket); Q-3 created_by label finding recorded only (default no ticket); transport for the history push is one-command `GIT_SSH_COMMAND` because the repo's `core.sshCommand` names the absent `/Volumes/Laptop-DEV` path (I read `ls-remote` fail; not run with the key).
- B: Q-1 434 to 438 default IF-ALL-MET per the seat's table (otherwise STAY); Q-2 443 default STAY: the contract's unitCost words (openapi line 2130) still read "Core tier price" while the ruling c says "closed as decided", so closing needs new contract words (C-198, the product owner's); Q-3 440 read-only.
- The two 06:55 rulings are folded in as C-222 (258 tierOverride, comment only) and C-223 (443 no unit cost, comment only).

## Never run / UNMEASURED
No Jira write, no git write, no helper or test run, no one-command transport (key never used), the root-repo identity print, the seat-side scanner runs on filled text (the drafter scanned only the frozen frames: 19 and 32 labels, 0 hits; both scanners' selftests ran: 67 ok 0 FAIL, ALL CONTROLS FIRE). Clause results for 434 to 438 are predictions from test names. B2831B (second NexusAI kit) may take N227; if B2831 picks N228, renumber mine. Jira reads were GETs only with each project's own key, never printed.

## Outside the fences
None. Scratch and texts under `fleet/state/s487/d2832/` (also holds the Jira and GitHub reads, card prints for the two rulings).
