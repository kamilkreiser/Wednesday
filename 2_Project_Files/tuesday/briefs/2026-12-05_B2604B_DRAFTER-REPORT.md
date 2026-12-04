STARTABLE: yes — PR 297 is merged (d9800db3 = main), both hosted builds read 6986/454 green, RD-1014 is To Do with no 297 note, no RD ticket covers feedback-admin.js 72-74 or the href scheme, and every text (shas baked in, the key fill-in tried 5 ways) reads 0 hits in both NexusAI scanners.

# B2604B DRAFTER REPORT (lane B, seat R405, NexusAI records)

- **Kit:** `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-05_B2604B_SEAT-R405_nexusai-rd1014-pr297-records-and-feedback-admin-ticket.md`, **40735 bytes** (`wc -c`). It has 10 four-underscore lines (9 slots plus the READ-WHOLE last line) and the last line `READ-WHOLE-BY-TUESDAY: ____`.
- **Sidecar:** the `.measured` file beside the kit. 50 claims, 50 measured; `stamp_check.py <kit>` exits 0.
- **Seat reading total: about 79 kB** (`wc -c`):
  - kit 40.7 kB
  - B2597 VERDICT 12.5 kB
  - R403's `.tools/b2591a/lib.py` 9.6 kB and `post.py` 12.5 kB, read as shapes
  - B2591B STATUS lines 433-443, about 3 kB

  Kit B2589B (45 kB) is named as the form, and the seat is told not to read it whole. The work is 1 create and 1 comment, the same size as R402. No split is needed.
- **Scratch:** `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s392/d2604b/`.

## BLUF
There are two writes, in this order:
1. **NEW.** One RD Bug for `static/js/feedback-admin.js`. It covers two things:
   - `render()` lines 72-74 write clarity_status, status and priority raw into the class and the text. This is gate B2597 F1.
   - The detail link's href, line 92 (line 91 at base b3305881), takes any scheme, so `javascript:` gets through. This is the build STATUS's C-1.
2. **C297 on RD-1014.** It records PR 297's partial landing. It names the NEW key.

RD-1014 is not moved. There is no link, and no other key is written.

**What C297 says PR 297 does and does not finish** (read from RD-1014's scope summary and the merged diff):
- **Does:**
  - The two host-name `data-arg` rows (8025, 8058) now go through `escapeAttrValue`.
  - All 5 `openPrinterDetailModal` data-arg rows in index.js now go through escapeAttrValue. A grep counts 5 at d9800db3, and the escapeHtml form counts 2 at base and 0 at d9800db3.
  - The feedback href is one attribute.
- **Does not:** the ticket stays open.
  - The diff touches no first-run-setup.js or settings.js line. Note 41591 left those two files open, and the chat functions too.
  - The feedback list fields and the href scheme are filed as the NEW key.

## Facts re-measured (drafter, 02:38:13 to 02:42:18 AEDT; the reads are listed in the kit's CHAIN and BLUF)
- **PR 297:** merged 12:54:21Z, merge commit d9800db37d3c, parents b3305881 and 877ae78c, which equals main (compare identical). 2 commits, 4 files, +178 -6.
- **Check-runs:**
  - Head: 8 runs, all success, CodeQL among them.
  - Merge commit: 6 success, and Deploy demo build and deploy skipped.
- **Build logs:** jobs 145033024103 and 145060298439 each read 6986/6986 tests, 454 suites, 454 Z PASS lines and 0 Z FAIL lines. Without `--allow-escape-sequences` each log saved 99 bytes; that trap is written into the kit.
- **Evidence:** 39 pointers, 39 PASS. The planted control reads DIFF.
- **RD-1014:** To Do, Medium, 6 comments (41437 to 41724). It holds nothing that names 297 or d9800db3; the control marker ATTRHOST was found (count 1).
- **Board search:** 28 rows. No duplicate. The highest key is RD-1080.
- **Panes:** no NexusAI pane is open.
- **Scanners:** scanlib1114 copy (8b505e226be3ec38) and scan1947 (3707dc37c4795fbf, selftest 67 ok).
  - Every form reads 0 hits in both scanners, in both underscore forms.
  - T1-P1 also reads 0 hits when filled with RD-1081, RD-1082, RD-1090, RD-1099 and RD-1100.
  - Controls fired, including `merge commit b3305881` (hit in scan1947). No sha is filled in at run time; this follows the ledger row s385 of 12-04.

## Q-questions (each with my default)
- **Q-1 Order NEW before C297.** C297 names the new key; if NEW was not created or found, C297 holds. **Default: NEW first.**
- **Q-2 Priority.** F1 is Minor and runs admin to admin. On the scheme side, any signed-in user can store the page address, but the strict CSP default leaves out unsafe-inline (DERIVED; nginx sends a second policy that has it). **Default: Low.** The alternative is Medium, as RD-1014 is.
- **Q-3 One ticket for both points**, as the commission says. **Default: one.**
- **Q-4 Link from the new key to RD-1014.** **Default: none**, to keep the closed list. Both texts name each other.
- **Q-5 Move RD-1014.** **Default: none.** The ticket is not finished, so it stays To Do.
- **Q-6 Line numbering.** The commission's ":91" is the base numbering; at the merge commit the line is 92. **Default:** the texts use 92 and say "line 91 before pull request 297".
- **Q-7 "CodeQL passed"** rests on the head's CodeQL check-run. The merge commit has the three Analyze runs as success and no run named CodeQL. **Default: keep the sentence.**
- **Q-8 Gate Info F2-F6 not posted** (out of the commission's scope). **Default: not posted.** A later records pass can carry them.

## Inputs per step
| step | inputs | from |
|---|---|---|
| 0 | kit; scanlib1114 source (session-tools/b1375); scan1947 (.tools/b2529c) | BASE |
| 1 | GitHub raw files, logs and check-runs; RD-1014 with its comments; `pointers.tsv` (drafter) | BASE |
| 2 | `terms.txt`, `search.out` (drafter) | BASE |
| 3 | Step-0 kit copy; scanner copies | Step 0 |
| 4 | payloads | Step 3 |
| 4 | the created key | NEW, earlier in Step 4 |
| 4 | the C297 check reads | Step 1 |
| 5 | snapshots | Step 4 |

## UNMEASURED
- The probe in T2-P4 is RELAYED from the VERDICT; I did not re-run it.
- Whether a `javascript:` href runs under the shipped policies. No browser was used.
- Whether any stored feedback item holds such a value.
- What values `triageItem` returns.
- Jira createmeta. The field set follows RD-1080 and B2433.
- The seat's selftest helper is not written; the seat writes it.

## Outside the fences
None. I wrote only the kit, its sidecar, this report and the scratch files under s392/d2604b. I made no Jira, GitHub or project write, read no card, sent no mail and ran no test.

LAST READ: Sat  5 Dec 2026 02:45:50 AEDT
