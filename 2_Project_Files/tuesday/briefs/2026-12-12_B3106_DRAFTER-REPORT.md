STARTABLE: YES once Tuesday fills S1 to S8. A4 (items 517 to 521) is written only if pull request 318 has landed by the seat's Step 1. It is open at drafting.

# DRAFTER REPORT B3106 (lane A of commission B3106): kit B3106A, seat R459, OXPd_2 records

Drafted from 00:37:40 to 00:47:59 AEDT 2026-12-12. Clocks are from `date`.
- Kit: `2026-12-12_B3106A_SEAT-R459_oxpd-records-gate-minors-and-c375.md` (46234 B, 272 lines).
- Sidecar: `.measured` (31 of 31 claims measured). `stamp_check.py <kit>` gave rc 0 in launch mode, with a read list of 70345 B.
- The Stamp slots S1 to S8 and the READ-WHOLE line are left as `____`.

## BLUF
- **Main.** By GET, main = `74582840463ab2d1197bf8cdf640ea820601e184` (#317). The only open pull request is 318 (X483, head `13d84e50`).
- **Landing shas.** Each is printed from `gh api -X GET repos/datasecau/OXPd_2/pulls/<n>`, field `merge_commit_sha`:

  | PR | merge_commit_sha | merged_at |
  |---|---|---|
  | 311 | d75190c1e7227afe111e1ea7c033b2b7e3a359ed | |
  | 312 | 4d170877da41d66be265dd9cec59d6dc1908be72 | |
  | 313 | 3192d24621bd9a7d5d2374b55628522080c082fb | |
  | 314 | 13932b520497dafbbefa115b69cb82ba9267233d | 2026-12-11T12:39:47Z |
  | 315 | d484f3beb07440cea0ec1a1463b8bb605ee74c21 | |
  | 316 | bad333382db4957f644b741a04159d15bdd18e3a | |
  | 317 | 74582840463ab2d1197bf8cdf640ea820601e184 | 2026-12-11T13:29:53Z |

  PR 318: `merged=false`. Its field shows 15e8d7fc..., which is GitHub's test merge, not a landing.
- **CLARIFICATIONS.** One new entry, **C-396**: the product owner's tap a, "Build it HP's way", made 2026-12-11 at 19:43.
  - It quotes C-375's NOT-built clause verbatim (CLARIFICATIONS line 4358) and supersedes it.
  - Only his label is quoted. The board row carries no note.
- **BACKLOG.** One write:
  - New items **508 to 516**, from the gates of pull requests 311, 312, 315, 316 and 317.
  - Items **517 to 521**, from the gate of pull request 318, only if 318 has landed at Step 1 (Q-1 a). Otherwise A4 is HELD.
  - **No tick**: item 2 found nothing to tick.
  - Expected after: 4199 lines (A4 held) or 4239 (A4 in). Ticked stays 279.
- Simulated on scratch copies with a byte copy of `r456_prove.py`: BACKLOG with A3 only PASS, with A3 and A4 PASS, CLARIFICATIONS PASS. CHANGED `-`, no ALLOW.

## Item 1: each gate's verdict line, printed, and what was filed
The verdict lines (`grep '^VERDICT B3'`, the last line of each file):
- X480: `VERDICT B3092A: GO`, `VERDICT B3092B: GO`.
- X477: `VERDICT B3086A: GO`, `VERDICT B3086B: GO`.
- X484: `VERDICT B3101A: GO`, `VERDICT B3101B: GO`.
- X485: `VERDICT B3102A: GO`, `VERDICT B3102B: GO`.
- X486: `VERDICT B3103A: GO`, `VERDICT B3103B: GO`.
- X483: `VERDICT B3104A: GO`, `VERDICT B3104B: GO`.

Each item below was confirmed by reading its finding in the verdict, and the cited lines by raw GET. A3 was read at 74582840 and A4 at 13d84e50.

| Commission item | Source finding (confirmed) | BACKLOG |
|---|---|---|
| X480 `Oxpd1Security.cs:7-8` | X480-A Minor M1 | 508 |
| X480 `Oxpd1RegisterCardReaderVerbTests.cs:15-16` | X480-A Minor M2 | 509 |
| X477 Minors not in BACKLOG (all three; X477-B: "Minor: none") | X477-A M1 (Identity README:31-32) | 510 |
| | X477-A M2 (`ICardBlobCodec.cs:4` and `:15`) | 511 |
| | X477-A M3 (the store paragraph under the maker's heading) | 512 |
| X484 test comments call 127.0.0.1 synthetic | X484-A Minor 1 (two files, one finding, one fix) | 513 |
| X485 'three names' -> four, PPT:5 | X485-A Minor M1 | 514 |
| X485 BG18 hex only at the first char | X485-B Minor M1 | 515 |
| X486 I6: no late-completion cell; ReserveId check redundant | X486-B Info I6 (an Info, not a Minor; filed as Info I6) | 516 |
| X483 allWarningsAsErrors flag ignored | X483-A F4 = X483-B M3 (one finding, both readers) | 517 |
| X483 cancelled start() stuck in Working vs iOS failed | X483-A F8 = X483-B M2 | 518 |
| X483 public token/badge id fields printable by reflection | X483-B M1 | 519 |
| X483 stale init-script comment | X483-B Info I4 (a file outside the repository) | 520 |
| X483 implicit plugin portal / no Gradle CI or Kotlin CodeQL | X483-B I2, X483-A section 4 and F6 | 521 |

**Dropped as unconfirmed: none.** Every item the commission names was found at its source.

**Not filed, and why:**
- Wiring-lane findings, which kit B3105A owns:
  - X486-A M1 (two credential sets).
  - X484-B M1 (the shared 64-entry cap).
  - X486-B I2 to I4, and X484-B I2 and I5 (TryGet wait, DI).
- X486-A M2: a process note about main moving.
- X483-A F3 ("mirrors the server's four levels" ahead of main): moot. Pull request 316 landed as bad33338 before 318's records.
- **One for Tuesday to route** (see Q-B): X485-B M2, "FOR RECORDS for the route/wiring lane: an unknown channel must never be classed as NfcRead". It is neither in this commission's list nor plainly in B3105A's (credentials, caps, TryGet, host name).

## Item 2: ticks
- **None.** BACKLOG grep counts for `pull request 311` through `318` are 0 each, and BACKLOG has 0 lines with kit ids `x47[7-9]|x48[0-6]|b30(6[89]|7x|8x|9[0-7])`.
- Controls: `pull request 304` 9, `pull request 303` 5, `x41[0-9]` 2.
- No STATUS or verdict of these lanes names a BACKLOG item. Three STATUS files say "no BACKLOG entry" or "none to BACKLOG".
- Possible later ticks, by subject only (not judged): card-path lines naming the card report or the accessories callback (9 lines, items such as 196, 207, 255, 258, 265).
  - Item 258 is the decoder-scope requirement "before the host wires the card decoder".
  - These are wider "after its landing" items, and the wiring lane is the one that settles them.
- Item 462 (the 330 s vs 180 s device timeout) may be affected by C-394's device change, not by a pull request. That is outside this commission.

## Item 3: the C-entry
- **Number.** C-396. C-395 is the last entry, at line 4482.
- **Source.** `bash tools/kam_rulings_today.sh 2026-12-11` (rc 0), line 34:
  - Printed: `19:43 [live] | Decision datasec-oxpd-card-tap-callback-correction-1211: a — Build it HP's way`.
  - No `| note:` field. The 20:40 row of another card shows that form, so its absence means no note.
- **Card print.** `decision_queue.sh show datasec-oxpd-card-tap-callback-correction-1211` gave: `status: ruled`, `choice='a' ruled_ts=2026-12-11T19:43:50.617570+11:00`, option a label `Build it HP's way`.
- **The line it supersedes.** C-375's reading paragraph, CLARIFICATIONS line 4358. Its clause is quoted verbatim in C-396: "the planned path, where the server opens the reader on the printer and receives the card through the accessories callback, is NOT built".
  - `C-375` appears once in CLARIFICATIONS (its heading), so nothing has superseded it before.
  - The phrase follows the file's precedent "What it supersedes, ..." (line 4078).
- **Coordinator's reading.** It cites pull requests 314 and 317 by their GET titles and merge times. It claims no measurement at the printer.
- **Weekday text kept out.** The option's detail ("Sunday's test checks it") is not quoted, so the weekday rule needs no ALLOW.

## Facts measured
- **Records:** equal to R458's after-hashes.
  - CLARIFICATIONS 6cf72eb692f865f0, 4486 lines.
  - BACKLOG 2b94754e677f79de, 4127 lines, highest item 507 (lines 4103-4110), 279 ticked.
  - RUNBOOK 5d122ca793533ead.
  - `r456_prove.py` d930ee38674759b7, `r449_records.py` 60e550f23b789615.
- **Probes:** 75, all OK (drafter's proof.py).
  - 73 are listed in the kit's PROBES section. The A1 label's two probes are proved by the seat against S1.
  - Every `"..."` span in A1, A3 and A4 is covered by a probe.
  - Three probes are line-only (`127.0.0.1` twice in its file; `session.ReserveId is null` twice). Each is cited by line and holds its span there.
- **Scan:** r449 FORBID, plus the name pattern, plus the widened id pattern `b3[01]nn|r4[5-9]n|x4nn`.
  - Results: 0 hits on A1, A3 and A4. Controls fired: `_by_Kam_`, `X483`, `B3106A`, `R459`, `on Sunday at`.
  - All bytes are ASCII 32-126 plus LF: A1 1421 B, A3 12711 B, A4 8309 B.
  - The planted URL and id cases were checked by keeping `https://127.0.0.1:7627/x` and `B3073A` out of the texts. Both would hit the scan.
- **Hosted checks and code scanning:** the CodeQL default setup languages are `["actions","csharp","python","swift"]`. `ci.yml` at main has 0 lines matching gradle/kotlin/java/android, and 17 matching dotnet.
- **Panes** at 00:45:30: %0, %1519, %1520 only.

## D-decisions (drafter's)
- **D1. Kit shape.** One item per finding. X484's one Minor covers two files with one fix, so it is one item. Where both X483 readers raised the same finding, it is one item (517, 518).
- **D2. Pull request 318 is open,** so its five items are a separate frozen block, A4. A4 is written only after 318 lands, and is proved at `{M318}`, the seat's GET of the merge sha.
  - This keeps "no record cites an unlanded branch", which R458 named as a foreseeable breach.
  - The kit gives both expected line counts.
- **D3. Item 520 is about a file outside the repository:** Tuesday's staged Gradle home's init script.
  - The record names neither its path (it holds `x483`) nor any kit id. It cites the comment's text, which the seat proves at `<INIT>` (read only).
- **D4. No placeholders in A1.** The time is the minute the rulings tool prints. Q-5 b allows the seconds from S1.
- **D5. Step 2's STOP** uses R458's ANSWER-1 wording (live or open-pane lanes only), to avoid the wording fault that held R458.

## Q for Tuesday (each with a default in the kit)
- **Q-A (kit Q-1).** If 318 is still open: hold A4 (a), or wait for 318 (b).
- **Q-B (not in the kit).** X485-B M2, the unknown evidence channel never classed as NfcRead. Route it to B3105A's wiring kit or to a later records pass.
- **Q-C (kit Q-5).** C-396's time: the minute 19:43 (a), or the row's seconds from S1 (b).

## UNMEASURED
- The seat's Step 1 state: main, 318's merge, and whether the A4 lines move in a squash. The seat re-proves every one at `{M318}` and STOPs on a miss.
- No test, build or render by the drafter. Every gate figure in the texts is RELAYED.

## Outside the fences (disclosure)
- The kit was written by a python `os.replace` (`assemble.py` in the scratchpad), so the frozen blocks are byte-identical to what was scanned and proved. The sidecar and this report were written with the Write tool. `stamp_check.py --init` wrote the sidecar skeleton.
- Read only toward OXPd_2: `gh api -X GET` (pulls, commits, contents raw, code-scanning default-setup), cat/sed/grep of the records, the R458 STATUS and ANSWER-1, the lane STATUS files, and `ls` of `.tools`. Scratch copies went to my scratchpad only. No write under `!CODING`, and no git verb there.
- `kam_rulings_today.sh 2026-12-11` was run once, as the commission names. `decision_queue.sh show` was run once, on the one id. Neither output is copied whole into any project file: the 12-11 rulings print holds personal details from other rows.

DRAFT B3106: DONE
