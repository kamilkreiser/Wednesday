STARTABLE: YES WITH the seven open slots stamped, the three MEASURED slots re-read, and two re-checks at the stamp: pull request 157 still unmerged (Q17) and both C-OPEN cards still open (Q16); if either changed, a v3.2 is needed

# B2544 lane R: OXPd records kit R396 v3.1 (supersedes v1 B2523B, v2 B2526 and v3 B2544R1), drafter report

The drafter was read-only, on Opus, for Tuesday s371. It acted on Tuesday's YES to Q15 in v3. The first v3.1 `date` printed `Thu  3 Dec 2026 16:37:19 AEDT`. Main and PR 157 were re-read by GET between 16:45:30 and 16:45:32.

**Kit:**
- Path: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-03_B2544R2_SEAT-R396_oxpd2-records-v3-1.md`
- Size: 822 lines, 0 bytes above 126, sha256 `5d0be6d4...`.
- Sidecar: 131 of 131 measured; `stamp_check` rc 0.
- Slot lines: `grep -c -E '_{4}'` prints 8.

**v3 is unchanged.** `2026-12-03_B2544R1_...v3.md` still has sha256 `a85e1e63...`. It must never be launched, and nor must v1 or v2.

## Landings carried
The kit carries PRs 141 to 156: 16 squash commits, main `b7608eca` to `85c61008`.

**New in v3.1:**
- **PR 155 (X221)** is C-L155: merge `67fecf50`, 16:13:28 AEDT, tree `496ff134` equal to its head `f4f6291d`.
  - Gate: B2546-X221 GO WITH FINDINGS @ f4f6291.
  - Its M1 to M3 and I1 and I2 become the new owed item N2.
  - C-REL and J-73 now point at PR 155, and J-73 says the floor is 149.
  - Push run 47041005186, from the job logs: 4639 tests on both legs, `Ran 149 tests`, floor 149, `RULES: clean (1081 files)`.
- **PR 156 (X220)** is C-L156: merge `85c61008`, 16:36:25 AEDT, onto `67fecf50`.
  - Gate: B2546-X220 GO WITH FINDINGS @ 3a8f77a.
  - Its I1, with F7 and F8 now owed, becomes N3, re-drafted against README lines 6-7, 17, 43-44 and 84 at `85c61008`.
  - C-L149 now says F1 to F5 were corrected by PR 156.
  - 85c61008's push run 47043819229 was in progress at 16:37 and read 7 of 7 success at 16:44:15. Its job logs read 4639 on both legs, 149/149 and 1081.
- **PR 157 (X219)** was still open (not merged) at 16:45:30, so it is NOT carried (Q17).

**Other additions you asked for:**
- **C-OPEN** records both cards as open, with no ruling:
  - `datasec-oxpd-m577-window-fri-1203`: the card's title names a weekday, which the project's name scanner refuses, so the entry describes it by date instead.
  - `datasec-oxpd-lab-credential-issuer-1203`: its title is quoted.
- X222 and X229 are recorded as drafted and not stamped (each kit shows 9 unfilled slot lines). X222 goes in N11 and X229 in C-OPEN.
- MPS is named as NOT in this kit, under RECORDED THROUGH and HOLDS.

## New since v3: his OXPd words of 15:43 to 15:59
These were not in your message; I found them on the board.
- He wrote OXPd words at 15:43:15, 15:45:17, 15:56:27, 15:58:25 and 15:59:23 (source: `kam_msgs.sh 40` at 16:39:28; `kam_rulings_today.sh` shows `TAPPED-BUT-OPEN: none`).
- His 15:59:23 words grant authority to spin up any resource for OXPd development and testing in an emulated client environment.
- They are recorded in a new entry, **C-PACE**, quoted. Your four replies (15:44 to 16:00) are relayed and named as yours, including your 16:00:02 reading of that authority's reach (Q18).
- His 15:42:21 row is named as not this project's.

## Checks
- **Scanner:** 330 record lines and 21 Jira lines, 0 problems; all 10 controls fired.
- **Quotes:** his 23 quoted lines read EQUAL to the board (control DIFF); the coordinator's quotes 3 of 3; card literals 22 of 22.
- **PRIOR WORK (a):** 52 texts checked, 0 hits (control fired). The (b) literals read 0 and their controls read 1 or more, including the markers for 141 to 156 and 141 to 154 in `history.md`.
- **Numbers:** 23 C-entries, C-227 to C-249 expected; 4 ticks; 5 notes; 11 items, 295 to 305; 6 comments.

## Questions
- **Q16 (open cards):** default is one entry recording both as open. A ruling before the stamp means a re-draft.
- **Q17 (PR 157):** default is that if it merges before the stamp, the kit is re-drafted to add C-L157 and to read owed items 268, 271 and 277 for ticks.
- **Q18 (C-PACE):** default is one entry, quoting his five rows, with your reading of the authority named as yours.

## Never run, and disclosures
- **Never run on a real output:** the PART 1 to 3 proofs and the seat's helper, as in v3.
- **Carried sidecar lines:** sidecar lines whose literal was already in v3 are copied from v3's sidecar, so some kit-count lines are v3-time counts. New literals were measured fresh.
- **Hook refusal:** one call was refused for a stray `cd` and was re-issued without it.
- **Writes:** none outside the scratch, except the kit, its sidecar and this report.

DONE B2544R: /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-03_B2544R2_SEAT-R396_oxpd2-records-v3-1.md
