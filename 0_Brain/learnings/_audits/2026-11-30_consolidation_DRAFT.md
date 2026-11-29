---
date: 2026-11-30
type: audit-draft
status: DRAFT (measurement drafter; no lesson edited, nothing moved, nothing deleted)
window: 2026-11-16 .. 2026-11-29 (previous audit 2026-11-16_consolidation.md; 14 days, two Sundays: 11-22 and 11-29)
scope: Wednesday's seat (Secuura + general). `_ledger_laptop_datasec.md`, `daily_tuesday/`, `daily_friday/` and every Datasec project were NOT opened. Disclosed exceptions: (1) `git log --name-status` over `0_Brain/learnings/` lists Datasec ledger backup file NAMES; names only. (2) Two hook scripts under `2_Project_Files/tuesday/hooks/` (`pretooluse_clock_guard.sh`, `pretooluse_note_alone.sh`) sit inside Wednesday's tree and are wired into its `.claude/settings.local.json`; I read only their headers and seat-gate lines.
---

# Consolidation measurements, window 2026-11-16 .. 2026-11-29 (DRAFT)

Scratch (parse scripts, ks.json, w.json): `/private/tmp/claude-501/-Volumes-DevMASTER-WEDNESDAY/21227e36-72c9-4ac9-98e3-cbd5860f58ac/scratchpad/c/`.
Every number names its instrument and frame. "Row" = a line starting `| 2026-MM-DD` in `_ledger.md` + `_ledger_archive.md`, date from the row's first cell. Python ran with `-I`. Greps are `/usr/bin/grep`. No clock time is typed here: where a source holds one I name the source instead. Words marked **(inferred)** are my reading, not a measurement.

## 0. Frame decisions (read first)

- **Window** is 11-16 .. 11-29 inclusive (14 days). The last audit's window ended 11-15, so no row is counted twice. Rows dated 11-30 exist (3 in `_ledger.md`; control: the same date grep returns 3) and are excluded.
- **Parse:** `_ledger.md` + `_ledger_archive.md` hold 2,007 pipe-led lines. **1,969 are dated rows (first cell `2026-..`); 38 are header, separator or legend lines; 0 data rows could not be dated.** Window rows: **114** (29 in `_ledger.md`, 85 in the archive). Rows dated 11-30: excluded.
- **Weight cell** is the 4th cell. The `+1` prefix with the cumulative weight in prose is still the dominant form, so every w>=3 figure in 1.4 is a FLOOR (same limit as the last three drafts).

## 1. Ledger

### 1.1 Rows per day (instrument: `led.py`, both files, date from cell 1)

| date | rows | bytes | | date | rows | bytes |
|---|---|---|---|---|---|---|
| 11-16 | 22 | 24,294 | | 11-23 | 11 | 11,658 |
| 11-17 | 14 | 15,649 | | 11-24 | 10 | 11,088 |
| 11-18 | **0** | 0 | | 11-25 | 4 | 4,588 |
| 11-19 | 4 | 4,898 | | 11-26 | 3 | 3,833 |
| 11-20 | 11 | 13,479 | | 11-27 | 10 | 16,216 |
| 11-21 (Sat) | **0** | 0 | | 11-28 (Sat) | **0** | 0 |
| 11-22 (Sun) | 6 | 10,475 | | 11-29 (Sun) | 19 | 29,922 |

**114 rows, 146,100 B, 14 days = 8.1 rows/day, 10.4 KB/day.** Last window: 360 rows, 401,685 B, 12.9 rows/day, 14.3 KB/day: **-37% rows/day, -27% KB/day**. Mean row 1,282 B (was 1,116: fewer, longer rows). Largest row 2,605 B. **Bytes per week: 68,795 (11-16..11-22, 57 rows) then 77,305 (11-23..11-29, 57 rows)**; last window's weeks were 57.6, 91.7, 131.6, 120.8 KB.
**Zero-day controls:** `/usr/bin/grep -c -i "^| 2026-11-18"` (and `-11-21`, `-11-28`) over both files = 0; the same instrument returns 14 for 11-17. `daily/2026-11-18.md` exists (8,253 B), so 11-18 is a quiet session; 11-21 and 11-28 are Saturdays.
`_ledger.md` is **59,956 B** now (24,928 B on 11-16), 8.0% of the 748,182 B by-tier digest (was 3.6%); it still holds 29 window rows and 3 of 11-30. `_ledger_archive.md` is 2,918,285 B (+120,972 B).

### 1.2 Families (first `[[link]]` in the row; 108 of 114 rows have one; 38 distinct families)

| rows | family | span |
|---|---|---|
| 25 | 2026-08-14_i-read-representations-they-read-sources | 11-16..11-29 |
| 9 (+2 on a variant stem) | 2026-09-18_a-premise-under-a-question-to-kam-is-load-bearing-verify-it | 11-16..11-29 |
| 9 | 2026-10-31_never-invoke-a-write-command-to-read-what-it-would-say | 11-16..11-25 |
| 6 | 2026-08-17_check-the-refusal-before-the-kill (the chained-after-a-refusable-step family) | 11-19..11-29 |
| 6 | (no link) | 11-23..11-27 |
| 6 | 2026-11-01_a-note-is-its-own-message | 11-20..11-25 |
| 5 / 5 | 2026-09-10_i-endorse-things-i-have-not-read / 2026-08-07_a-check-that-cannot-fail | |
| 4 | 2026-09-18_use-the-fleets-own-tool-before-rebuilding-its-behaviour | 11-20..11-23 |

**Top 5 = 55 of 114 (48%); top 10 = 78 (68%)** (last window 37% and 52%). **Heaviest three linked families: representations 25, premise-to-Kam 9 (11 with the variant), invoke-to-read 9.** The **typed-clock family has no lesson of its own**: its rows link `read-the-clock-at-boot` (2), representations (5) or nothing (6 no-link rows, inferred from the listing). A first-link count therefore splits it across three buckets.

### 1.3 The six families, measured (keyword predicate over the first 420 characters of each row's "what happened" cell; a keyword count matches words, not facts; my read of the 114-row listing is beside it)

| family | keyword rows (days) | read of the listing |
|---|---|---|
| (a) commission facts carried unread, measured wrong by a drafter | 23 (8 days) | about 11 rows; the notes' own tally is below |
| (b) acts chained after a step that can refuse | 17 (10 days) | about 12 rows; 4 on 11-29 in one evening |
| (c) typed x-digit clocks and time words | 16 (9 days; none on 11-18, 11-21, 11-22, 11-25, 11-28) | about 17 rows; the spoken-time costume ("this morning", "about eleven") is 3 |
| (d) a sentence to Kam written ahead of its source | 24 (9 days) | about 16 rows (inferred) |
| (e) counts typed from the feel of a text | 11 (5 days) | about 5 rows (inferred): a line count typed 523 where wc says 522; "four findings" where the READY lists three |
| (f) a ruling against a stated default, cost unexamined | 22 (loose: "ruling" is common) | about 5 rows (inferred); the lesson is dated 11-30, no row carries it as a family yet |

**(a) in the notes' own words** (python regex `(measured|corrected) <number word> (commission )?(points|facts)` over `daily/2026-11-16 .. 11-30`; each hit's line names a distinct brief file, so hits are distinct instances):

| day | instances | facts measured wrong, overstated or stale, per instance | sum |
|---|---|---|---|
| 11-16 .. 11-26 | 0 by this phrase | (earlier wording only: 11-16 "W 1st..30th and X 1st..9th exist", 2 facts) | |
| 11-27 | 5 | 6, 6, 10, 10, 12 | 44 |
| 11-29 | 16 | 7, 9, 5, 10, 10, 13, 13, 11, 9, 10, 9, 10, 12, 14, 16, 14 | 172 |
| **window** | **21** | mean **10.3** | **216** |
| 11-30 (outside window) | 5 | 14, 12, 12, 13, 13 | 64 |

The phrase appears only from 11-27, when the drafter pattern (a drafter writes the brief and a DRAFTER-REPORT, Wednesday stamps) became routine; before it the same facts surfaced as "seat-caught at plan". **So the count measures the drafter finding them, not how often they were carried before.** The ledger's 11-29 row says "the fifth such commission of the day across two seats"; the notes show 16 instances that day, because the row counted one seat's commissions.

**Where each rule sits, and the smallest in-path mechanism (proposals, one line each, nothing built):**

| family | where the rule sits today | smallest in-path mechanism |
|---|---|---|
| (a) | Prose, plus a compensating process (the drafter). `fleet/send_brief.sh` has a PROVENANCE-line gate (lines 248-259 region) that checks a line EXISTS with a read date, not that a quoted fact matches a source. | `send_brief.sh` refuses a commission whose fact lines (counts, "KS-n is", line numbers) lack a `[read <path>]` tag on the same line. |
| (b) | Prose only on this seat. `receiptguard.py` (line 34-35) catches only a send plus receipt word in one command. `tuesday/hooks/pretooluse_note_alone.sh` exits 0 unless `WED_AGENT=tuesday` (lines 44-45). | A PreToolUse hook refusing one Bash call that holds a refusable tool (`safe_push.sh`, `send_brief.sh`, `brief_and_launch.sh`, `fleet_ack.sh`, a pull) followed by `;`, `&&` or a second effect tool; reuse the note-alone transcript logic with its seat gate widened. |
| (c) | **In a tool's path for notes and handover blocks:** `tools/note_entry.sh` lines 55-68 (rc 3, override `NOTE_ALLOW_XCLOCK`), advisory line 154; `wake/handover_core.py` lines 50-52 and 332. **Prose for** mail drafts, briefs, Linear descriptions, panel messages. The Edit/Write clock guard `tuesday/hooks/pretooluse_clock_guard.sh` runs only when the tree folder is TUESDAY (lines 16-23). | Widen that folder test to Wednesday; add the same regex to `send_brief.sh` and `chat_reply.sh`; a `chat_reply.sh` advisory on "this morning / this afternoon / about <hour>". |
| (d) | Partly: `tools/chat_reply.sh` lines 147-152, an absence-claim check that is a REFUSAL since 11-25 (rc 6, override `CHAT_ALLOW_ABSENCE`). It misses "filed", "sent", "can close" and states read from a label. | Extend its pattern list with receipt words and refuse unless the message names a receipt path or rc, as `receiptguard.py` does for notes. |
| (e) | Tracker counts only: `fleet/board_count.sh`. Prose for line, row and finding counts. | Advisory on `\d+ (lines|rows|tickets|bytes|findings)` with no tool name within 40 characters (weak; inferred). |
| (f) | Prose only (lesson 11-30). | A `send_brief.sh --kind answer` advisory: a RULED body whose quoted QUESTION holds "default" must also hold "protected" or "gives up". |

### 1.4 Families at w>=3 or REGRESSION, enforcement, and whether it fired

Detection: weight cell with a number >=3, `w=N` N>=3, or REGRESSION: **14 rows, 10 families** (a floor: 108 of 114 rows start `+1`/`1`, weights in prose).

| family (rows) | enforcement (path:line) | fired in the window |
|---|---|---|
| invoke-to-read / discarded stderr (12; w>=7 by 11-20; REGRESSION 11-16, 11-17, 11-19) | `fleet/hooks/pretooluse_cockpit_verb.sh` + `pretooluse_cockpit_verb_check.py` (cases lines 69-89 incl. `--help`); commits f426599e0f (11-19, no verb / all output discarded), 6611687aa5 (11-20, command-position fix); wired in `.claude/settings.local.json` (count 1) | **YES.** Ledger 11-17: "pretooluse_cockpit_verb.sh REFUSED the whole call; nothing ran"; daily 11-23 line 183: "REFUSED it, nothing typed". **Not covered:** `note_entry --dry-run` (11-16), `wake_ack.sh %0` (11-17), `bash x.py 2>/dev/null` and a doubled-path `pane_close.sh` (11-20, self-caught). |
| typed x-clock (rows 11-19..11-29; +3 on 11-24, 11-26) | `tools/note_entry.sh` 55-68 (11-23, e4fba34060, selftest `tools/note_entry_xclock_selftest.sh`); `wake/handover_core.py` 50-52 | **YES for notes and handover:** ledger 11-24 "note_entry REFUSED rc 3", 11-29 rows 3 and 9; daily 11-23 lines 183 and 265, 11-24 line 36, 11-29 lines 58 and 161. **NO for mail, briefs, Linear:** ledger 11-26 "an x-clock in WED-169's Linear description (landed: the ticket carries it)". |
| note-alone (+3 on 11-25) | Wednesday: `receiptguard.py` (same-command form only); the real hook is gated to Tuesday | **No refusal quoted for this seat**; all 6 rows are "self-caught on reading the call back" |
| chain after a refusable step (+3 on 11-27) | none: `grep -l -E 'safe_push\|send_brief' fleet/hooks/*.sh fleet/hooks/*.py` finds only `receiptguard.py` | **NO** (6 rows, 4 in one evening on 11-29) |
| unbounded search (a-cap-is-never-neutral, +3 on 11-22) | `fleet/hooks/pretooluse_recursive_scope.sh` wired 11-22 (5499a6c9ca, arms 21/21) | **UNMEASURED**: a notes search for a refusal returns 0 (control: the hook's name occurs once in the notes) |
| recogniser-as-safety-rule (w=4, 11-27) | lesson + rules-index row; a design rule, no tool | n/a |
| refusal-nobody-reads (REGRESSION 11-17) | wake-runner escalation and a doctor delivery test (`doctor.sh.pre-1116-loggedonly` dates it) | no later miss in the window (inferred) |
| shared-tree push hazard (REGRESSION 11-29) | **none**; WED-176 owed; the 11-29 remedy created a second hazard | n/a |
| premise-to-Kam (3 on 11-16) | `chat_reply.sh` 147-152; `decision_queue.sh` prior-rulings refusal | **YES, partly:** daily 11-25 line 66 "the new absence refusal answered with the measurement each time"; ledger 11-20 "caught by decision_queue.sh's prior-rulings refusal" |
| representations (25 rows) | none in path; the drafter is the control | n/a |

**As numbers only:** of 10 families, 3 have a refusal with a quoted firing, 1 has a refusal built and unevidenced, 1 has a tool that does not run on this seat, 5 have none (chain, shared-tree push, representations, recogniser, endorsed-unread). Whether a refusal that fires at zero cost is "working" or "the lesson never lands" is Kam's 09-07 outcome question. Not a verdict.
I ran no hook arms.

## 2. Lessons (instrument: `git --no-optional-locks -C /Volumes/DevMASTER/WEDNESDAY log --since=2026-11-16 --name-status -- 0_Brain/learnings/`; 2,072 lines, 542 commits, read-only)

- **Added: 25 dated lesson files, 24 inside the window** (the 25th is the 11-30 ruling-against-a-default lesson). By commit week: **18 in 11-16..11-22, 6 in 11-23..11-29**, 1 after. 79,359 B now (last window 28 files, 85,101 B). Status: 23 live (one reads "live until Kam's morning review on Tuesday 2026-11-17, then DEAD"), 2 superseded (`2026-11-16_architecture-agents-run-on-the-newest-fable`, `2026-11-19_oxpd-runs-on-the-newest-fable-tuesday-boots-on-fable`).
- **Modified: 32 files have an M record: 24 pre-existing lessons and 8 window-added lessons edited again.** The 24: the 15 Spark headline files plus `2026-10-12_clear-fleet-activity-once-answered-as-a-rule` (all 11-16); 6 on 11-18 (`a-check-that-cannot-fail`, `i-read-representations-they-read-sources`, `a-relayed-ruling-is-delivered-only-when-it-is-in-the-artefact`, `a-weekday-and-a-date-are-two-claims`, `a-premise-under-a-question-to-kam-is-load-bearing-verify-it`, `datasec-github-commits-go-through-codeql`); `2026-09-13_as-many-agents-as-possible-partitioned-by-code` (11-21); `2026-11-06_clear-the-secuura-board-over-one-to-two-weeks` (11-23). **0 deletions, 0 renames.**
- Corpus now **297 dated `20*.md` files, 1,250,759 B** (`ls | grep -c`; `cat | wc -c`); 11-16: 272 / 1,161,062 B. **+25 files, +89,697 B in 14 days.** First-15-lines status: 282 live, 7 "superseded the Spark", 2 expired, 1 retired, 5 other superseded.
- **Kind of the 24 (filenames, inferred):** about 12 grants or routing rulings, about 10 corrections of Wednesday, 2 process notes.

### 2.1 Rules index (instrument: `python3 2_Project_Files/tools/rules_card.py --check`, read-only; plus `grep -c -F` of each added stem in `_rules_index.tsv`)

Last line, verbatim: **`OK: rules index clean (383 rows)`**. All **25 added lessons have at least one line naming their stem** (22 exactly 1; `no-fable-unless-flagged-opus-is-the-default` 2, `audit-records-and-verification-public-read-creator-write` 4, `the-kit-stamp-checklist` 5; higher counts include rows that cite the stem, so "own row" rests on the tool's OK).

### 2.2 Live lessons whose headline states a dead rule (candidates; nothing edited)

1. **Spark: done.** The 15 files the 11-16 audit named carry SUPERSEDED (7) or PARTLY SUPERSEDED (8) status lines (read).
2. **Ornith:** 7 live lessons headline Ornith routing with plain `status: live` (`09-14_ornith-runs-at-night...`, `09-14_at-90pct-weekly-usage...` whose headline sends Wednesday to "the local model (Ornith)", `09-15_ornith-every-issue...`, `09-15_ornith-q4-only-volume-week...`, `09-18_ornith-is-cheap-the-brief-is-the-cost`, `09-18_ornith-works-constantly-standing-rule` ("an idle Ornith is a rule being broken", `expires: none`), `09-22_ornith-is-studio-only-not-datasec`). No lesson retires the tier. Ornith mentions in the daily notes (`grep -o -i ornith | wc -l`): 4, 6, 2, 3, 1, 0, 0 on 11-16, 17, 20, 23, 25, 27, 29 (other days not sampled). **Inferred: dormant since about 11-25; retired or parked is Kam's call.**
3. **Grants past their end still `status: live`:** `2026-09-10_deploy-both-boxes-grant-expires-sunday` (`expires: 2026-09-13`), `2026-09-18_no-claude-agents-local-model-only-until-sunday` (`2026-09-20`), `2026-10-05_october-deploy-both-boxes-when-ready` (`2026-10-31`). `2026-11-16_grant-build-coagent-overnight-until-the-morning-review` says "then DEAD" in its own status line yet reads `live`; EXPIRING-GRANTS holds CoAgent rows marked ENDED or DEAD, but I did not match this lesson's exact row (UNMEASURED). **`2026-11-06_clear-the-secuura-board-over-one-to-two-weeks`: its `expires:` line (line 7) names Friday 2026-11-27; EXPIRING-GRANTS now reads RENEWED 2026-11-27 (card `secuura-board-grant-reask-1127 = a`, "Renew to Fri 4 Dec, old In Progress column first"), outer read Friday 2026-12-04.** The file is one renewal behind. `2026-08-12_hpsm-continuous-readiness-grant` (live, no `expires`) conflicts until 12-10 with `2026-11-19_no-hpsm-work-for-three-weeks-or-until-kam-asks` (`expires: 2026-12-10`) (inferred from headlines).
4. **`NEXT-PICKUP.md`** (326,766 B, last commit 11-29; `CLAUDE.md`: a pack seat "adds nothing to NEXT-PICKUP*.md"): **6 live lessons name it in their text, 0 in a headline** (`09-02_rotate-in-the-70-80-band-conditionally`, `09-09_the-seat-resolver...`, `09-11_before-carding-a-measurement...`, `09-15_ornith-q4-only...`, `09-18_the-boot-spec-outgrew-the-context-window`, `10-16_tuesday-boot-sweeps...`). Predicate: `status: live` and `NEXT-PICKUP` anywhere, case-insensitive; the predicate fires on 6 files, not 0.
5. **Boot read lists superseded 11-29:** `09-08_the-boot-spec-outgrew-its-window` and `09-18_the-boot-spec-outgrew-the-context-window` describe the pre-pack read; their rule (measure the window) survives, their file lists are superseded (inferred; headlines only).

### 2.3 Candidate merges (headlines only; nothing merged)

1. `2026-11-17_a-recogniser-of-safe-shell-commands-cannot-be-finished` ("A list of 'safe' shell commands cannot be finished") and `2026-11-27_a-rule-that-sorts-free-text-into-safe-and-not-is-a-recogniser-whatever-i-call-it` ("sorts free text into 'safe' and 'not' is a recogniser"); also `2026-11-18_a-gate-keyed-on-tool-names-misses-the-next-tool-that-runs-a-command`. The 11-27 row records the first at REGRESSION (w=4).
2. `2026-11-21_no-fable-unless-flagged-opus-is-the-default` (Tuesday) and `2026-11-21_friday-runs-on-opus-fable-only-when-flagged`: "Fable only when flagged, Opus is the default".
3. **Conflict, not merge (inferred):** `2026-11-16_suggest-when-to-switch-to-the-newest-fable` and `2026-11-27_fleet-structure-project-fable-postgres-brain-tiered-briefs-skills` ("Fable for Wednesday and its agents") against the two 11-21 lessons: different seats, one word.
4. `2026-11-27_fleet-structure-project-...` and `2026-11-29_secuura-tickets-first-structure-work-parked` (the second parks the first).
5. `2026-11-18_a-fix-extended-beyond-the-named-paths-is-a-stop-question` and `2026-11-30_a-ruling-against-a-stated-default-names-what-the-default-protected`: both are a ruling that went past what the seat or default covered.
No merge is recommended against Kam's 2026-08-10 ruling.

## 3. STANDING KPI 1 to 4 (Secuura board, KS; Linear read-only)

**Provenance.** `LINEAR_API_KEY` read in-process by python from `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/4_Credentials/.env`, never printed or passed as an argument. Totals via `fleet/board_count.sh linear KS_LINEAR_KEY '<filter>'` (header read first). Titles and dates from a python GraphQL fetch of **2,371 KS issues including archived** (2,215 on 11-16).
**Reconciliation:** board_count (archived excluded): Backlog 610 (a single query refuses "MORE PAGES EXIST", so a `createdAt` partition: <09-01 26 + Sept 117 + Oct 182 + 11-01..11-15 171 + 11-16..11-30 114; the open-ended last partition returned 0 and was refused without a control, no claim from it), In Progress 189, Todo 34, In Review 7, Blocked 3 = **843**. Python live (archivedAt null, type backlog/unstarted/started): 610 + 199 + 34 = **843**, state by state identical. The `zzqqxx` title zero was refused by the script and not re-run with an attestation: no "zero tickets match" claim is made from it.
**"Open"** = state type in {backlog, unstarted, started}, not archived (as on 09-14 and 11-16).

### KPI 1. The split (predicate fixed since 09-14: `\b(guard|gate|harness|preflight|hook|red-proof|red proof|census|lint|ci)s?\b`, case-insensitive, title only)

| set | n | instrument-subject (word) | share | substring form (no bare "ci") |
|---|---|---|---|---|
| **open (all)** | **843** | **206** | **24.4%** | 296 (35.1%) |
| active (In Progress, Todo, In Review, Blocked) | 233 | 70 | 30.0% | 92 (39.5%) |
| backlog | 610 | 136 | 22.3% | 204 (33.4%) |

**Boundary:** the class is **206 to 296** depending on the form (11-16: 204 to 276); 95 open titles hit a term only inside a longer word. The product side (843 - 206 = **637**) is the complement of a title word, not a count of defects; no board field carries that.

### KPI 2. The trend

| date | open | instrument-subject | share | instrument |
|---|---|---|---|---|
| 09-07 | 293 | 88 | 30% | human catalogue (skill baseline) |
| 09-14 | 380 | 98 | 25.8% | 09-14 audit |
| 11-16 | 770 | 204 | 26.5% | the 11-16 draft |
| **11-30** | **843** | **206** | **24.4%** | this draft |

Ratio **-2.1 points** since 11-16; open total **+73** (the last window was +390). By state since 11-16: In Progress 229 to 189 (-40), Backlog 497 to 610 (+113), Todo 35 to 34, In Review 6 to 7, Blocked 3. **Window flows (python, createdAt and completedAt/canceledAt in 11-16..11-29):** **151 created** (21 instrument-titled, 13.9%), **82 closed, all Done, 19 instrument-titled (23.2%)**. Check: 770 + 151 - 82 = 839 against 843 read (4 off: archived tickets that changed state). Last window: 589 created, 440 closed: **closed per day 15.7 then, 5.9 now; created per day 21.0 then, 10.8 now.** Per the skill, a rising ratio with no fall in product defects is the looping signal: the ratio did not rise; whether defects fell is not measurable from titles. Not a verdict.

### KPI 3. The outcome test (instrument-titled tickets closed in the window; did any later catch a real product defect?)

Proxy as on 09-14 and 11-16: later tickets (createdAt on or after the close date) whose title or description holds the closed ticket's identifier as a word. **19 closed; 6 named by at least one later ticket; 0 named by a later ticket whose title is not instrument-worded.** Largest: KS-2264 (2 later), then KS-2138, KS-2125, KS-1971, KS-1497, KS-1209 (1 each). **No evidence line of a later product defect for any of the 19 by this proxy.** Weakness: closures cluster on 11-25 (20 of the 82) and 11-29 (14), so many had 0 to 5 days to be named. **To measure properly: re-run on 12-14 and 12-21.**

### KPI 4. Duplication (my re-implementation; the 11-16 code was not saved, so absolute figures do not compare with 62%)

1. Loose (>=4 shared significant title words, or a shared file path): **477 pairs, 374 of 843 (44.4%) in a pair**; strong (>=6 words or shared path) 60 pairs, 79 tickets.
2. **Near-identical titles (Jaccard >=0.5): 1 pair, 2 tickets of 843** (KS-2063 and KS-2032, 0.6); 11-16: 1 pair, 2 of 770. Control: the code finds that pair.
3. Identical titles among all 2,371 issues: 0 groups; **no positive control from its own instrument, so unvalidated.** Closed as state `Duplicate` in the window: 0.
Strict duplication did not move; the loose figure has no comparable base. Which is the real rate needs a human read of descriptions (not done).

### In Progress readings, closures, follow-ups (regex over `daily/` for "In Progress" plus a number on a line naming board_count; lines read)

| note | In Progress | note | In Progress |
|---|---|---|---|
| 11-16 (line 140) | 229 | 11-27 (lines 105, 117) | 202 (started 212) |
| 11-17 (37) | 220 | 11-29 (26, 35, 61, 88, 125) | 202, 194, 192, 191, 190 |
| 11-24 (74) | 222 | 11-30 note (68) | 189 (seat's own count 188) |
| 11-25 (24) | 221 | **now (my read)** | **189** |

**229 to 189: -40** (221 on 11-25, 202 by 11-27, 190 by the end of 11-29). No readings for 11-18 to 11-23, 11-26, 11-28 (UNMEASURED; the regex fires on the listed days). **Closed per day (Linear, not the notes):** 11-16 13, 11-17 19, 11-19 6, 11-20 7, 11-23 2, 11-24 1, 11-25 20, 11-29 14 (82). **Created per day:** 11-16 21, 11-17 14, 11-19 25, 11-20 17, 11-22 18, 11-23 16, 11-24 23, 11-25 2, 11-29 15 (151). **From the notes alone:** closures by evidence are recorded only on 11-29 ("close and archive pile 1 minus KS-663, 13 tickets", then three more close seats; the phrase appears 5 times that day, 0 on other days); "follow-up tickets" 22 times on 11-29, 4 on 11-26, 3 on 11-19 and 11-20, 1 on 11-23. Follow-ups filed per day: UNMEASURED beyond those mention counts.

## 4. KPI 5: Wednesday's own volume vs rows later cited

| day | ledger rows | ledger bytes | daily note bytes | | day | ledger rows | ledger bytes | daily note bytes |
|---|---|---|---|---|---|---|---|---|
| 11-16 | 22 | 24,294 | 251,224 | | 11-23 | 11 | 11,658 | 267,886 |
| 11-17 | 14 | 15,649 | 112,464 | | 11-24 | 10 | 11,088 | 188,954 |
| 11-18 | 0 | 0 | 8,253 | | 11-25 | 4 | 4,588 | 37,634 |
| 11-19 | 4 | 4,898 | 96,158 | | 11-26 | 3 | 3,833 | 45,076 |
| 11-20 | 11 | 13,479 | 246,913 | | 11-27 | 10 | 16,216 | 212,807 |
| 11-21 | 0 | 0 | 1,187 | | 11-28 | 0 | 0 | 4,208 |
| 11-22 | 6 | 10,475 | 122,177 | | 11-29 | 19 | 29,922 | 292,135 |

`wc -c` on `daily/2026-11-16.md` .. `2026-11-29.md`. **Window: 114 rows, 146,100 B of ledger against 1,887,076 B of daily notes (134,791 B/day); ledger rows are 7.7% of the note bytes.** The note is where the volume sits (11-30 is 118,513 B so far, not summed).

**Retrieval, proxy only (nothing records that a row was read):**
1. **70 of 108 linked rows (65%)** cite a lesson an earlier window row already linked (last window 78%): repetition, not reading.
2. **42 of 108 rows (39%)** link a lesson file added or modified by a window commit (6 lessons). The big families (representations, premise-to-Kam, invoke-to-read, endorsed-unread, check-that-cannot-fail) were each modified once, on 11-18.
3. **Tool changes naming a ledger row or weight in the commit subject** (`git log --since=2026-11-16 -- tools fleet/hooks tuesday/hooks wake fleet/send_brief.sh doctor.sh`, 31 commits; subject filter `ledger|w=|regress|family|lesson`): **8 of 31**. Window-row-linked: `f426599e0f` (11-19, invoke-to-read REGRESSION, ledger 2026-11-19), `e4fba34060` (11-23, x-clock refusal), `0bc2049b47` (11-16, tapped-but-open check, "w=3 regression"); the rest are Tuesday-seat commits (`a2b87b3514`, `f4e30fb204`) and three rules-card commits (11-18). **Of the 114 window rows, 1 is cited by a tool commit by its date, and 2 families by name.**
4. Window family stems named in full in the window notes: **3 of 38**.
5. `_ledger.md` is not read whole by a pack seat (boot entries of 11-29 and 11-30: "the ledger ... NOT read"); the pack carries it reduced (ledger rows 19, 24, 25, 29, 32 on the pack lines).
**As numbers only:** ledger writing fell about 30 to 40% against the last window while the note volume stayed high.

## 5. Boot cost and the wake pack (WED-170, WED-177)

Instrument: the daily notes' BOOT entries (quoted from the notes; no statusline log exists), `wc -c`, `git cat-file -s`. Boots are named by note and line, no clock typed.

### 5.1 Boots on the pack (live from 2026-11-29)

| boot | note, line | pack bytes | tokens (launcher line) | grants / ledger rows | statusline after pack, before notes | after both notes | notes read |
|---|---|---|---|---|---|---|---|
| 1 | 11-29, 53 | 134,028 | ~33,507 of 60,000 | 80 / 19 | **ctx 13%**, 7d 16% | not recorded | 28 Nov + this note |
| 2 | 11-29, 97 | 139,616 | ~34,904 | 81 / 24 | ctx 13%, 7d 28% | not recorded | same, three reads |
| 3 | 11-29, 137 | 142,437 | ~35,610 | 81 / 25 | ctx 13%, 7d 39% | not recorded (five reads, "89,786 tokens by the read tool") | same |
| 4 | 11-30, 33 | 147,065 | ~36,767 | 82 / 29 | ctx 13%, 7d 48% | **ctx 28%** | 30 Nov + 29 Nov (292,135 B), five reads of a folded copy |
| 5 | 11-30, 72 | 152,776 | ~38,194 | 82 / 32 | ctx 13%, 7d 61% | **ctx 30%** | 30 Nov (one read) + 29 Nov (six reads) |

**The pack grew 134,028 to 152,776 B (+14.0%) in five launches**; `0_Brain/wake/WAKE-wednesday.md` is 152,776 B by `wc -c` now. Tokens ~33.5K to ~38.2K of the 60K the launcher line names (56% to 64%). **After the pack and rules files the statusline reads 13% at all five boots; after both daily notes 28% and 30% where recorded: the notes cost 15 to 17 points.** (The 7d gauge in the same lines, 16, 28, 39, 48, 61, is not boot cost alone.)

### 5.2 What the daily notes cost a boot now

- Boots 4 and 5 read the 29 Nov note, **292,135 B** (287,332 B at its last 11-29 commit) plus the day's own note: **7,028 B at its first 11-30 commit, 113,974 B at the last, 118,513 B by wc now**. So **about 0.30 to 0.41 MB of notes against a 152,776 B pack: 1.9 to 2.7 times the bytes**, in five or six read chunks (the read tool's page limit).
- The four biggest days in the window: 11-29 (292,135 B), 11-23 (267,886), 11-16 (251,224), 11-20 (246,913). A boot after a big day reads that day whole.
- Not read at boot: the STATE archive (section 6), the ledger, the rules card, INDEX, TASKS (each boot entry says so).

### 5.3 Boots before the pack, 11-16 to 11-28 (regex: lines holding BOOT and `ctx NN%`; prose; misses days worded differently)

- **11-16 to 11-17, digest boots:** after-load readings 24, 28, 36, 37, 37, 38, 39, 43, 45 (one boot "7% before, 37% after the digest, 45% after the pickup"). One note: "a whole read would put the boot past 50%".
- **11-18 to 11-20:** 13 ("after the digest quarter"), 15, 16, 16, 9, 15, 17; two boots on 11-20 read the digest whole (7 to 37 to 50, and 8 to 40).
- **11-22 to 11-27, index and card boots:** 17, 25, 17, 16, 20, 18, 21 (weekly 24%), 18 (rules card read whole, 420 lines); **but digest-whole boots still recorded 38, 43 (11-23) and 40, 46 (11-24).**
- **By boot kind:** digest-whole boots 37 to 50%; index or card boots 13 to 26%. The pack's 13% sits at the low end. The by-tier digest was **691,468 B on 11-15, 731,743 B on 11-22, 746,863 B on 11-29, 748,182 B now** (`git cat-file -s` at the last commit before each Sunday; +56,714 B, +8.2%; 204 regenerations in the window by `git log`, 489 last window). The bare digest is 754,177 B; `_rules_card_wednesday.md` 114,530 B.
- Not recorded: the daily-note bytes read at each pre-pack boot (the 11-23 boot says "the 11-22 note NOT read (122 KB)"; `wc` gives 122,177 B: consistent).

### 5.4 Numbers laid out for the re-ask (card `wed-wake-daily-notes-on-demand-1129 = c`, "Decide after a week on the pack"; about Sunday 12-06)

1. **Pack:** 134,028 to 152,776 B, ~33.5K to ~38.2K tokens; 13% context after pack and rules files at 5 of 5 boots.
2. **Notes:** ~0.30 to ~0.41 MB at boots 4 and 5; 28 to 30% after them: **+15 to +17 points, 1.9 to 2.7 times the pack's bytes.**
3. **What only the notes carry:** the pack holds persona, voice, people/kam, rules, the one-block handover, the grants register and a reduced ledger. The notes carry the day's BOOT entries, retros, receipts and ruling stamps (the 29 Nov note holds 16 of the window's 21 drafter-measured instances). **Whether any boot acted on a fact only a note held is UNMEASURED.**
4. **What to record to decide it:** from now to 12-06, each BOOT entry gains one line: the statusline after both notes, `wc -c` of each note read, and "a fact taken from a note that STATE did not hold: yes/no, which".
5. **Growth:** the window's note volume is 134,791 B/day; the pack grew 14% in a day, the notes can grow more per day than the pack holds in total.

## 6. Drive hygiene (policy `1_Project_Definition/Policies/2026-10-05_drive-hygiene-policy.md`; template `0_Brain/reference/2026-10-05_dev-drive-survey/SURVEY.md`; read-only: df + du, nothing moved)

- **Weekly survey cadence:** `ls 0_Brain/reference | grep -i survey` finds the 10-05 and 10-19 surveys; **no survey in the window**.
- **df (this draft, 11-30):** `/Volumes/DevMASTER` **3.6 TiB, 2.2 TiB used, 1.5 TiB free, 60%**, 188 M inodes used (11-16 draft: 1.6 TiB used, 46%, 75 M inodes). **+0.6 TiB used and +113 M inodes in 14 days.** The 85% trigger is not met. `/Volumes/DEV-Working` (NAS, SMB) 11 TiB, 112 GiB used, 2% (66 GiB, 1% on 11-16: +46 GiB). `/Volumes/G-DRIVE`: `df` reports "No such file or directory" (not mounted).
- **du -sk (GiB; 400 s cap per path; run in parallel):** `WEDNESDAY/2_Project_Files/tools` **202.06** (of which `tools/omlx` **200.7**); `local-model` **430.93** (`spark-ab` **146.93**, `spark` **260.49** measured this time, `runs` 20.7); `fleet` 15.94; `5_Project_History` 7.54; `0_Brain/learnings` 0.03, `daily` 0.02, `tasks` 0.11, `wake` 0.0; **`0_Brain/reference` TIMEOUT (UNMEASURED, as on 11-16)**; **`!CODING/Secuura/Blockchain/worktrees` TIMEOUT (UNMEASURED; 264.3 on 11-16)**; `deploy-clones` 37.08; `Testing Agent MAIN` 25.19; `SYSTEM` 131.77. **Every measured class is within 0.1 GiB of its 11-16 value**, so none of them explains the +0.6 TiB in df; the two timed-out paths and everything outside my list are where it sits (inferred).
- **STATE archive** `0_Brain/tasks/STATE-wednesday-archive.md`: **417,398 B** (`wc -c`/`stat`; created 2026-11-29 by commit c1b342eec3 at **7,745 B**; 45 commits touch it; `git cat-file -s` at the last commit of each day: **286,994 B at the end of 11-29, 417,398 B in the last 11-30 commit**). Growth: **+279,249 B on 11-29 (a 1.1-day partial first day, 7,745 to 286,994) and +130,404 B so far on 11-30** (the note was last committed in the morning; 11-30 is not over). **About 130 KB to 280 KB per day so far (inferred: one handover block moves in per write; I did not count blocks).** Current `STATE-wednesday.md` is 10,327 B. The archive is tracked and committed at each rotation.
- **`*.pre-*` backup copies** (`find ... -name '*.pre-*'`): **103 under `2_Project_Files/tools`, 1,086 under `2_Project_Files/fleet`**, **40,072 KB (39.1 MB) together** (`xargs du -ck`). Control: `find 2_Project_Files/tools -maxdepth 1 -name '*.sh'` returns 41 non-backup scripts, so the predicate sees both.
- **Stash list length:** `git --no-optional-locks -C /Volumes/DevMASTER/WEDNESDAY stash list | wc -l` = **88**.
- **Proposals, none executed:** (a) the Spark-era classes (`local-model/spark-ab` 146.93, `local-model/spark` 260.49, `tools/omlx/models` about 164 of the 200.7) are unchanged since 11-16, about 570 GiB: offload through `tools/nas_offload.sh` to a dated DEV-Working folder after Kam names any run record to keep. (b) The 88 stashes: a listing with ages and a decision per class by the seat that made them; I drop none. (c) The 1,086 fleet backup copies are 39 MB; their cost is clutter (a 11-29 boot recorded "one tool listing printed every backup copy"); keeping `*.pre-*` out of listings is cheaper than deleting them. (d) The +0.6 TiB growth is not in any class I could measure; find it with `du -d1` one top-level folder at a time.
- **Receipt line per drive (policy):** DevMASTER 2.2/3.6 TiB (60%), moved 0 GB, removed 0 GB (this draft), kept-and-why: not decided; DEV-Working 112 GiB/11 TiB; G-DRIVE not mounted.

## 7. Retro candidates never filed, and the scheduler's close blocks (instrument: python regex over `daily/2026-11-16 .. 2026-11-30`; positive controls named)

- **Template residue:** the line `Candidate new lesson? (only if it changes future behaviour)` is found once in each of the **15 notes 11-16 .. 11-30** (control: 15 of 15 present). It is template residue, as on 11-16.
- **Retro answers matching `candidate lesson|candidate new lesson:|Candidates?:`:** 36 in the window; **30 carry FILED, DISCARD, none, no new, nothing, folded or existing**; 6 do not. Two of the 6 are ticket lists or already FILED (11-20 line 128; 11-22 line 47), so **4 are mechanism candidates left as candidates**:
  - 11-23 line 176, "an x-clock guard on pickup writes": built in part since (`wake/handover_core.py` lines 50-52 guard handover blocks); not filed as a lesson.
  - 11-24 line 181, a Markdown-emphasis hazard check on every board-brief draft; 11-27 line 94, "list this session's child processes older than an hour at each checkpoint"; 11-27 line 124, a brief with a first task Kam waits on tells the seat to end its turn after that result file. **Open for the last three:** no tool or lesson found by name (`ls tools fleet` for emphasis|markdown|children|older_than = 0, control 41 `.sh` files in tools; `ls learnings` for emphasis|child-process|end-its-turn = 0, control 297 lesson files; a text grep over `tools/*.sh` and `fleet/*.sh` = 0 files). 11-27 line 78 (hash the pane without its statusline rows) is ticketed as WED-171, not a lesson.
- **The scheduler's close blocks** (positive control: 11-18 carries "Wrap check: verified", so the scheduler writes passes too):
  - **verified:** 11-18. **No close block in the note:** 11-26 (the note exists, 44,956 B, and has 0 mentions of "scheduler"): UNMEASURED whether the scheduler ran. 11-30 is not closed yet.
  - **WRAP CHECK FAILED, 12 of 14 days:** 11-16 (retro on its template placeholder; 20 uncommitted/untracked files outside dashboard churn), 11-17 (template), 11-19 (4 files), 11-20 (2), 11-21 (no daily note exists for today; 2 files), 11-22 (11), 11-23 (template; 3), 11-24 (template; 1), 11-25 (template; 3), 11-27 (template; 26), 11-28 (template; 11), 11-29 (template; 9).
  - **Two reasons:** the retro block sits on its template placeholder (8 days: 11-16, 17, 23, 24, 25, 27, 28, 29) and uncommitted files outside dashboard churn (11 days, 1 to 26 files). The retro answers do exist, written into the entries (above): the check reads the template block, so the failure is partly a mismatch between where retros are written and where the check looks (inferred from the 11-30 line 33 wording).

## 8. What the 2026-11-16 audit left owed or to validate

| item (section of the audit) | evidence in the window | state |
|---|---|---|
| 1. 15 Spark headlines marked, both digests regenerated | git M records on 11-16 for all 15; `status:` lines read: 7 "superseded, the Spark", 8 "live, PARTLY SUPERSEDED 2026-11-16" | **DONE, verified by status read** |
| 2. No merges; six candidates for Kam | the 24 new lessons added no merge; candidate list in 2.3 above | **open (Kam's call)** |
| 3. Grant `clear-the-secuura-board`: next seat after 11-20 re-asks | Renewed 11-19 (card `...-1119 = a`), renewed again 11-27 (card `...-1127 = a`, to Fri 12-04); lesson file `expires:` line still names 11-27 | **re-ask done twice; lesson file one renewal stale** |
| 4a. Arm `seat_mail_watch.sh` from the launcher with a doctor check | `/usr/bin/grep -c -i seat_mail_watch` = 0 in `Launch_Wednesday.command`, 0 in `doctor.sh`, 0 in `fleet/send_brief.sh`. Control: the same grep returns 10 occurrences across the window daily notes; `Launch_Wednesday.command` matches "doctor" 22 times, so the instrument sees the file. `doctor.sh` matches "consolidation" (line 732), so it sees that file. The tool exists (`tools/seat_mail_watch.sh`). | **STILL OPEN** |
| 4b. PreToolUse advisory on fleet write tools with `--help` or an unknown flag | `fleet/hooks/pretooluse_cockpit_verb_check.py` has `--help` cases (lines 69, 77, 89); commit f426599e0f (11-19) added no-verb and discarded-output refusal; fired (ledger 11-17; daily 11-23 line 183). **Scope: cockpit.sh verbs only**; `send_brief.sh --help`, `decision_queue add` and `note_entry --dry-run` (the 11-16 shapes) are not named in the check's cases. | **PARTLY DONE** |
| 4c. Note-alone hook; decision_queue stub-add guard; `wed_push.sh` | note-alone: exists only as `tuesday/hooks/pretooluse_note_alone.sh`, gated to Tuesday. decision_queue guard: a grep of `tools/decision_queue.sh` for "under 40|40 char|trivially short|too short" = 0 hits (control: QUESTION returns 3). `wed_push.sh`: `ls tools fleet | grep -i wed_push` = nothing (control: `ls tools` shows `newmail.sh`, `seat_mail_watch.sh`). | **STILL OPEN (3 of 3)** |
| 4d. The doctor consolidation WARN must reach a reader; validate at the 11-22 boot: did it print, did the seat act? | **By source, not by log:** `doctor.sh` lines 738-746 warn "weekly consolidation LAPSED" when the newest non-DRAFT audit is more than 8 days old by filename (`WED_CONSOL_MAX_DAYS` default 8). The newest is `2026-11-16_consolidation.md`: **at the 11-22 boot the check read "current" (age 6); the WARN was due at every boot from 11-25 to 11-30.** No doctor output or log exists under `2_Project_Files` (`ls` for `*doctor*` finds `doctor.sh` and `.pre-*` backups only), and no note quotes the WARN. The notes call consolidation OWED on 11-24 (line 193) and act on it on 11-30 (line 75: the measurement drafter is started). | **UNMEASURED whether the WARN printed.** The first act on it was 11-30, five days after it was due. The audit asked for the WARN to reach Kam's panel or morning card; it reached a reader as the handover's OWED line (inferred). |

## 9. Items needing Kam (proposals only; each with its measurement and where it would land; no cards written)

1. **The daily notes are the boot cost now.** Measure 5.1 to 5.4: pack 134,028 to 152,776 B at 13% context against notes of 0.30 to 0.41 MB at 28 to 30% (+15 to +17 points). Lands: the re-ask of card `wed-wake-daily-notes-on-demand-1129` about Sunday 12-06; 5.4 is written for it. In between (inferred, not built): a pack part holding the previous day's OWED and retro lines only.
2. **This seat has no tool refusing its two most repeated faults:** chained acts after a refusable step (17 keyword rows, about 12 read) and a note beside another call (6 rows). The note-alone hook exists and is gated to the Tuesday seat. Measure 1.3, 1.4. Lands: one WED ticket for a PreToolUse hook on this seat plus widening the clock guard's folder test to Wednesday.
3. **Representations: the drafter is the control and it measured 216 wrong or stale commission facts in 21 commissions on 11-27 and 11-29** (mean 10.3; 64 more in 5 on 11-30). Measure 1.3. Lands: Kam's call whether a `[read <path>]` tag check in the send gate (1.3 (a)) is worth building or the drafter stays the control.
4. **Grants past their end still `live`:** three September and October lessons, the CoAgent overnight grant, and the 11-06 board grant's `expires:` line (one renewal behind). Measure 2.2 item 3. Lands: the 11-16 delta (an EXPIRED line above the verbatim original) by Wednesday.
5. **Ornith:** 7 live lessons route to it, no lesson retires it, 0 note mentions on 11-27 and 11-29. Measure 2.2 item 2. Lands: a one-line ruling (retired, parked, live), then a retirement lesson like the 11-15 Spark one.
6. **The scheduler's wrap check failed 12 of 14 days (86%), 8 of them because the retro template block is unfilled although the retro exists in the entries.** Measure 7. Lands: a WED tooling ticket (read the retro where it is written, or fill the template); not a lesson.
7. **DevMASTER used rose 46% to 60% (+0.6 TiB) in 14 days; the measured classes did not move; 570 GiB of Spark-era `local-model` remain; 88 stashes; 1,086 fleet backup copies (39 MB).** Measure 6. Lands: the drive-hygiene receipt; a one-folder-at-a-time `du` to find what grew before anything moves.
8. **`seat_mail_watch.sh` is still armed by hand** (0 references in launcher and doctor). Measure 8 item 4a. Lands: launcher arm plus a doctor check, as the 11-16 audit said.

## UNMEASURED (reason, and what would measure it)

- **Whether `doctor.sh` printed "weekly consolidation LAPSED" at any boot.** No doctor output is stored and no note quotes it. Would measure it: doctor stdout teed to a dated file at launch, or running `doctor.sh` (not run: it writes state). By code it was due from 11-25 on.
- **Whether any ledger row was READ by a seat:** no instrument; section 4 gives proxies. **True weights of the 108 `+1` rows:** in prose; every w figure is a floor.
- **Whether `pretooluse_recursive_scope.sh` fired after 11-22:** the notes show no refusal (control above); the hook's own log, if any, was not checked.
- **Statusline after both notes at pack boots 1 to 3, and the note sizes at each boot;** pre-pack note sizes read. Would measure it: one line per BOOT entry (5.4 item 4).
- **The context window size behind "13%":** the pack line says "of 60000" for the pack ceiling only; I did not derive the window.
- **Product-defect count on the board:** no field carries it. **Real duplicate rate:** loose 44.4% (my re-implementation, not comparable to 62%), strict 2 of 843; no human read of descriptions; the identical-title zero has no control.
- **KPI 3 over a longer horizon** (the 19 tickets are 0 to 14 days old): re-run on 12-14 and 12-21.
- **Follow-up tickets filed per day and closures per day by the seats' own words:** only 11-29 records them in the notes; Linear gives creation and close counts but not which were follow-ups.
- **Which tree grew +0.6 TiB:** `0_Brain/reference` and `Blockchain/worktrees` timed out at 400 s; the rest of the drive was not walked. Would measure it: `du -d1` on one top-level folder at a time.
