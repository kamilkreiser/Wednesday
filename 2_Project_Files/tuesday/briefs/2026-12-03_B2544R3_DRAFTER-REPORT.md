STARTABLE: YES WITH the seven open slots stamped, the three MEASURED slots re-read, main 95448d0c's check-runs read 7 of 7 success at the stamp (5 of 7 done at 17:06:27), and seat X225 still unlanded (Q19); if X225 lands first, a v3.3 is needed

# B2544 lane R: OXPd records kit R396 v3.2 (supersedes v1, v2, v3 and v3.1), drafter report

Read-only drafter, Opus, for Tuesday s371. This version answers the coordinator's message that the v3.1 Q17 had fired. The first v3.2 `date` printed `Thu  3 Dec 2026 17:02:18 AEDT`, and the last re-read was at 17:06:27.

- **Kit:** `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-03_B2544R3_SEAT-R396_oxpd2-records-v3-2.md`
  - 864 lines, 0 bytes above 126, sha256 `f87f34a8...`.
  - Sidecar: 134 of 134 measured; `stamp_check` exits 0.
  - `grep -c -E '_{4}'` prints 8.
- **Earlier versions unchanged:** v3 (`a85e1e63...`) and v3.1 (`5d0be6d4...`). None of v1, v2, v3 or v3.1 is to be launched.

## Landings carried: pull requests 141 to 157 (17 squash commits, main `b7608eca` to `95448d0c`)

**New in v3.2: pull request 157 (X219) as C-L157**
- I read the merge back myself by GET:
  - squash `95448d0c` landed at 17:01:48 AEDT;
  - one parent, `85c61008`; committer GitHub;
  - tree `b4df9f84`, which is also the tree of the tested merge `01c7226c` (parents `85c61008` and `e5b8d5da`). The head's own tree is `e332f945`;
  - 12 files, +295 −25;
  - the head's CodeQL reads "No new alerts".
- **Gate:** B2549 GO WITH FINDINGS @ e5b8d5d.
- **Ticks:** 268 and 271 are ticked, each by its own Why deferred line (owed items are now ticked in six places in all).
  - 268: the cancellation check before the refresh, with cells C05 and F14.
  - 271: NotHeld with cell QC10, the throwing store pinned by cells QC11 and named in the README as rule C7, and the password's lifetime named in the README's Limits.
- **277 is not ticked.** It gets a note instead: the find's visibility right after a lost answer needs a tenant and is not measured.
- **New owed item 306 (N12):** the gate's F1 and F2, its F4, and the Transport cell from ANSWER-1, which records that mutant as unexercised and not equivalent.

**Main at the last read:** main is still `95448d0c`, with 0 open PRs. Its push run 47046937585 was in progress: at 17:06:27, 5 of 7 check-runs had completed success. The kit names this, and its P-G bounded re-read stops the seat on anything that is not success.

**Also recorded, as you asked:**
- X225 (Server docs, stamped 16:46, live, not landed) appears in RECORDED THROUGH, HOLDS, PARTITION and FOR TUESDAY, and in Q19.
- MPS and NexusAI are named as NOT in this kit.

## Checks (drafter's, at v3.2)
- **Scanner:** 347 record lines and 21 Jira lines, 0 problems; all 10 controls fired.
- **Quotes:** 23 of 23 EQUAL to the board; the control read DIFF.
- **Coordinator quotes:** 3 of 3 found.
- **Card literals:** 22 of 22 found.
- **REG-OLD:** equal to the register.
- **PRIOR WORK (a):** 0 hits over 57 texts; the control fired.
- **PRIOR WORK (b):** each new literal reads 0 (`95448d0c`, `pull request 157`, the 141-to-157 marker). Each control reads 1 or more.
- **Counts:** 24 C-entries (C-227 to C-250 expected), 6 ticks, 6 notes, 12 items (295 to 306), 6 comments. The frozen table is stable on re-parse.

## Questions
- **Q17 (answered):** recorded in the kit as above.
- **Q19, new:** default is that if X225 lands before the stamp, it is a re-draft that adds the landing and narrows owed items N1 and N3.
- **Jira:** no comment on OXPD2-76 (the ticket for owed item 277) in this pass. A note could be added on request.

## Disclosure
- **Sidecar:** lines whose literal is unchanged were carried from the v3 and v3.1 sidecars. Literals new in v3.2 were measured fresh.
- **`compare` read:** the 17-commit figure is derived from the GET of `compare 8221dd32...85c61008` plus `commits/95448d0c` with one parent. I did not issue a fresh `compare 8221dd32...95448d0c`.
- **Writes:** only the kit, its sidecar and this report, plus my own scratch. No project or git write, no Jira/GitHub write, no card change, no mail, no board post.

DONE B2544R: /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-03_B2544R3_SEAT-R396_oxpd2-records-v3-2.md
