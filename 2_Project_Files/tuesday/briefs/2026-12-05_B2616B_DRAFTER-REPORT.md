STARTABLE: yes — kit B2616B (seat R410, MPS root records) is measured at MPS code main 604358bc and root main b9102fcb; it writes records files only (no Jira); every text passed the MPS project's own scanner copy; stamp_check exits 0; every slot is Tuesday's to stamp. Slot APPENDS (the uncommitted appends) is Q-1.

# B2616B DRAFTER REPORT: seat R410, MPS root records (lane MR3), commission B2616 lane B

Read-only drafter (Opus). Clocks are from `date`: first 06:16:22, last before this report 06:34:37 AEDT, Sat 2026-12-05. Scratch is `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s398/d2616b/`. It holds:
- `jr.py` (a `cat` copy of the R407 drafter's Jira reader) and `mps/` (12 keys read whole with every comment);
- `gh/` (pull requests 236 to 242) and `raw/` (three code files and the web lock at 604358bc);
- `rootdiff.patch` (the root working-tree diff, 1508248 bytes);
- `pointers.tsv`, `pointers_planted.tsv`, `evid.py`, `evid.out`, `evid_planted.out` (the pointer check);
- `texts_src.txt`, `build.py`, `build.out`, `build_kit.out`, `scan.py` (the texts, their hashes, the scans and the prototype), and `proto/` (`cat` copies of the four root files and the prototype result);
- `kit_head.md` and `kit_tail.md` (the kit's two halves; the kit was put together from them and the texts by program, so the texts in the kit are byte-equal to `texts_src.txt`; `build_kit.out` is the same check run on the kit itself, identical to `build.out`).

**Kit:** `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-05_B2616B_SEAT-R410_mps-root-records-prs-237-241-and-jira-1204-1205.md`, **76500 bytes**, 276 lines. Its sidecar `.measured` is 9646 bytes with 85 claims, all 85 measured. `stamp_check.py` gives rc 0. Four-underscore lines: 9 (8 slots plus the last line).

**Reading total for the seat:** about 125 kB. That is the kit (76.5 kB), CLARIFICATIONS C-207 to C-210 plus two lines (about 22 kB), the BACKLOG tail (about 6 kB), the JIRA.md and history heads (about 4 kB), five verdict Findings sections (about 14 kB) and status-record lines (about 3 kB). That fits one Opus window, so no split is needed.

## Differences from the relayed scope (my read at the source wins)
1. **MPS #237 also landed and is on no root record.** It is not in the relayed list (R407 Q-5 names #238 to #241).
   - Squash `c8f27f9e`, merged 2026-12-03T02:37:15Z. It moved cross-spawn to 7.1.2, and Dependabot alert 13 reads `fixed` (02:55:26Z).
   - Review B2538: GO WITH FINDINGS @ 827ca2e.
   - `MPS #237` and `c8f27f9e` read 0 in all four root files.
   - The kit records it as C-211, which also answers row [B2529A-OWED-2] (Q-2).
2. **"The 12-04 Jira writes" are B2561E's MPSCALC writes, not R407's.** The commission's parenthetical names only R407's (41733 to 41739, and the 121 move, which are 12-05). The 12-04 writes are:
   - MPSCALC-440 41700 and MPSCALC-121 41701 (the landing of #238);
   - MPSCALC-427 41702, then Done;
   - MPSCALC-233 41703, then Done.

   Each of the 12-04 comments on a moved key says "the project's records entry for this move is owed to a later records pass". The kit records all of them: C-212, C-216, C-217 and the JIRA.md section. B2561E's PCOMP-8 write is Composer's and was recorded by R408's C-165.
3. **The uncommitted appends are much larger than B2529A's.** BACKLOG.md, JIRA.md and history.md were last COMMITTED on 2026-10-16 (`0cd5eab`).
   - Since then, every MPS records pass has appended to them and committed only CLARIFICATIONS. That is the form written in kit B164 ("append only, and commit nothing") and kept by default R-R17-7 of kit B406 and by every later records kit.
   - The working tree holds 6761 added lines and 0 removed: BACKLOG `5001 0`, JIRA.md `915 0`, history `845 0`.
   - A pattern scan of those lines for key and token shapes reads 0 for each pattern, and the controls fire.
4. **The product owner's 2026-12-04 group-size ruling is on no root record.** It is on Jira only, as comment 41734 (JT-1). The kit adds C-214, which quotes the posted words.
   - By program, comment 41734 equals the JT-1 block of the stamped B2575 kit: sha256 `e7ff0d230777b496` for both, and a mutant compares unequal.
5. **Two owed items of #238's review went into BACKLOG rows.** They are the Included-line question and the re-import before the next hosted release (B2546M notes F-2 and F-3), together with MPSCALC-440's Q4_26 clause, which is NOT MEASURED. They are rows OWED-1 and OWED-2. B2561E's FOR TUESDAY item 1 also named them as owed.
6. **The B2565 F-1 roll-forward row and the B2579 F-1 row are as relayed.** They are OWED-3 and OWED-4.
   - At code main, `scripts/deploy-package.py:662` holds the floor `0217044e...` and `:669` lists only the care-pack and staging names.
   - `PricingPolicy.cs:304` and `:308` hold the two checks.
   - B2579's Info F-2 (the fee devices, `PurchaseCalculator.cs:771`) is added to OWED-4 as a possible question.

## What the kit writes (records files only; no Jira write of any kind)
- **Seven entries, C-211 to C-217.** Numbers are frozen. REFUSE 4 holds if root main is not b9102fcb, and Step 1 stops if `### C-211` exists.
  - C-211: #237. C-212: #238. C-213: #239. C-214: the 12-04 ruling, as posted. C-215: #240. C-216: #241 and the move of MPSCALC-121. C-217: the Jira writes of 12-04 and 12-05, and why 427 and 233 moved.
  - All go in ONE commit on `records/b2616b`, landed `--ff-only` under `.tools/.git-lock`. That is the MPS form, kit B2529A's.
- **Appends:**
  - six BACKLOG rows, [B2616B-OWED-1] to [-6];
  - one JIRA.md section;
  - one history entry, whose only fill is `<<HHMM>>`.
- **Slot APPENDS:** `CARRY` (the default; commit none) or `COMMIT` (one path-limited commit of the three files after the appends; the predicted numstat is `5037 0`, `923 0`, `852 0`).

## Facts re-measured (instrument; control)
- **GitHub (`gh api -X GET` under the MPS `GH_CONFIG_DIR`):**
  - main is `604358bc`, with one parent `3a029558`. Open PRs: 0. `pulls/99999` and `pulls/242` give 404.
  - PRs 237 to 241: merged, squash shas, single parents, squash tree equal to head tree for each, files and +/- counts, and check runs 9/9 on each head and 8/8 on each squash.
  - Alert 13 is fixed and alert 14 gives 404 (the control). The open Dependabot and code-scanning lists are 0 and 0.
  - The lock at 604358bc holds one cross-spawn, 7.1.2 (control: three minimatch versions).
- **Jira (`jr.py`, every comment paged):** the 12 keys' statuses and comment ids are as THE CHAIN says.
  - Census: Done 273, not Done 168. `updated >= 2026-12-05` gives 6, with the control `>= 2026-12-04` giving 9. `created >= 2026-12-03` gives 0. MPSCALC-99999 gives 404.
  - `text ~ "cross-spawn"` gives MPSCALC-421 only. Its line 15 names alert 13 in passing.
- **Root repo (git read verbs only):**
  - main = HEAD = b9102fcb. No remote, no MERGE_HEAD, no index.lock, no .git-lock, 0 staged.
  - Status is exactly the three ` M` lines. The four file hashes and line and byte counts, newest heading C-210 at line 3839, and C-211 at 0 are in THE CHAIN.
- **Pointers:** `evid.py` gives `ROWS 37 PASS 37 DIFF 0`. The planted control (E16 moved to 305) gives `ROWS 37 PASS 36 DIFF 1`. A last-character mutant check runs on each row.
- **Scanner:**
  - It is a `cat` copy of `<MPS>/.tools/b2529a/scan.py` (sha256 `d21a053d...2514`, equal to the source and to `.tools/b2606b/scan.py`). This is the project's own scanner, run as the seat will run it.
  - Its 14 controls fire. 10 texts with the closing line exempted, as written and with underscores read as spaces: 0 hits.
  - My wrapper (marked in the kit as the drafter's, not the project's): 8 of 8 controls fire and the quiet control stays quiet.
- **Prototype on `cat` copies of the four root files:**
  - CLARIFICATIONS: +68 / -0 lines, and the old file is a byte prefix of the new. Each of C-211 to C-217 appears once and C-218 appears 0 times. The one-byte mutant control fires.
  - BACKLOG: +36. JIRA.md: +8. History: +7 inserted after line 2 (the head is kept, and the new file minus the insertion equals the old). 0 added bytes are above 126.

## Chain-step inputs (DRAFTER_RULES MEASURED LITERALS 4)
| step | inputs | made by |
|---|---|---|
| 0 | the stamped kit and its sidecar, the scanner source, the four root files, refs, status | at base |
| 1 | GitHub and Jira GETs; the three raw code files (fetched in this step); `pointers.tsv` and `evid.py` (copied from the drafter's scratch); the verdicts; the B2575 kit copy | at base and step 1 |
| 2 | the Step-0 kit copy (texts), the scanner copy (step 0), the before-copies (step 0) | steps 0 and 1 |
| 3 | the before-copies, the pane list | step 0 |
| 4 | the filled entries (step 2), the worktree (made in this step) | steps 2 and 4 |
| 5 | the commit (step 4), `refs-before.txt` (step 0) | step 4 |
| 6 | the filled appends (step 2), the before-copies (step 0), the slot APPENDS (the stamp) | steps 0, 2 and 5 |

## STOP-severity checks run on real output
- The text hashes, extraction and the 10-label parse were re-run on the KIT file itself and are identical to the source run.
- The scan gives 0 hits in both forms. The prototype's numstat, prefix, heading and ASCII checks pass, and their controls fire.
- The pointer check gives 37 PASS, and its planted control gives DIFF 1.
- The JT-1 equality was checked by program.
- **Not run on a real output:** the APPENDS `COMMIT` path. No commit can be made by a drafter. Its numstat is PREDICTED by arithmetic, with HEAD line counts 1529, 58 and 808. The kit says so.

## D-decisions (mine)
- **D-1 Records files only.** The lane names no Jira write, so the kit's Jira reader refuses every method but GET.
- **D-2 One entry per landing**, in the C-207/C-208 form, plus a ruling entry (C-214) and a Jira-writes entry (C-217). The project form allows B-numbers in records files (`Recorded by B2529A SEAT-R393`). My texts avoid other passes' B-numbers anyway and name them by date; only my own closing line and row ids carry B2616B.
- **D-3 Frozen numbers and date.** C-211 to C-217 and 2026-12-05 are frozen, and the only run-time fill is `<<HHMM>>`. This avoids the B2589B fill-in trap. REFUSE 1 stops if `date +%F` is not 2026-12-05. REFUSE 4 stops if root main or any of the four files' hashes moved.
- **D-4 C-216 says nothing follows 604358bc on code main.** REFUSE 5 stops if code main moved.
- **D-5 Form.** I used B2606C's (R408) records-file part for structure, and kit B2529A's MPS mechanics (worktree, ff-only land under `.tools/.git-lock`, appends in the root working tree), because the project's own form differs from Composer's (Composer commits all four files and merges `--no-ff`).

## Q-questions for Tuesday (each with a default)
- **Q-1 Slot APPENDS:** `CARRY` (the default) or `COMMIT`. **I propose COMMIT.**
  - About 1.5 MB of diff (6761 lines, seven weeks of BACKLOG rows, JIRA.md sections and history entries) exists only as working-tree bytes, in a repository with no remote. A bad write, or a checkout of one of those files, would lose it, and git could not restore it.
  - The reason for "commit nothing" (several seats appending at once, kit B164 on 2026-10-17) does not hold under REFUSE 6's one-writer rule.
  - The commit changes no content: deletions are checked at 0, the key and token scan is clean, and it is path-limited to the three files.
  - The cost: it changes a form that later MPS records kits assume (they expect the three ` M` lines), so the next MPS records kit must be drafted against a clean status.
  - `COMMIT` needs RECORDS `WRITE` and REC-MERGE `FF`. Never discard is binding in both variants.
- **Q-2 #237 in the kit (C-211):** default keep. It is the same class as the relayed items and is unrecorded. Dropping it means redrafting, because the numbers are frozen.
- **Q-3 C-214 quotes the ruling as posted (comment 41734 = the stamped B2575 JT-1), not from the card.** Default: keep.
  - If you want the card itself, re-print it with `decision_queue.sh show <the card id in B2575's Stamp S3>` at the stamp and note it in STAMP. I did not read any card.
- **Q-4 RECORDS and REC-MERGE:** default HOLD and HOLD. I propose **WRITE** and **FF**: every text is frozen and scanned, and THE TEXTS are byte-equal to the scanned source.
- **Q-5 Gate tier:** none (default; records only, row G3). Read THE TEXTS whole at the stamp; they carry seven entries and quote the product owner in C-214.
- **Q-6 Hard stop:** the stamp clock plus 90 minutes (default).

## UNMEASURED
- The APPENDS `COMMIT` result (PREDICTED only).
- What the hosted web logs of #241 show (263 passed, 17 skipped, 1756 unit tests). These figures are RELAYED from R407's STATUS line 28; I did not read the logs.
- The roll-forward behaviour of an older package over a V4 quote. It is RELAYED from B2565 (the build's local file-store measurement and the review's reading of the script). I only measured the two script lines.
- Whether an MPS pane opens between drafting and the stamp (REFUSE 6 re-reads it).
- The census figures of the 12-04 pass (270 to 272), RELAYED from its STATUS line 16.

## Outside the fences
None.
- I ran only GitHub GETs and Jira GETs under MPS's own credentials, read in-process and never printed, plus git read verbs with `--no-optional-locks` in the MPS root. I wrote nothing in any project, read no card or board, sent no HTTP request to any app host, and ran no az, ssh or docker.
- I wrote only this report, the kit, its sidecar and scratch files under `fleet/state/s398/d2616b/`. Nothing went to `/tmp`.
- Two Bash calls were refused by Tuesday's hooks before they ran (one held a `cd`; one named `git symbolic-ref`). Neither ran, and both were re-issued with read-only forms.

LAST READ: 06:34:37
