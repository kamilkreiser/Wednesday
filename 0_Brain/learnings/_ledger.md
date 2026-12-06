# Correction ledger — frequency-weighted reinforcement

Design per Kam (2026-08-03, voice): *"similar to when people learn, frequency is
used for reinforcement — if a mistake happens once, that could be isolated; if it
happens more than once, an increased weight is given."*

## The weight scale

Weight = number of occurrences. Each recurrence escalates the response:

| w | Meaning | Required response |
|---|---|---|
| 1 | **Isolated** — could be noise | Log it. Write a lesson file only if it would change future behaviour (importance filter). |
| 2 | **Reinforced** — a pattern, not noise | Lesson file mandatory. If one existed and didn't fire, diagnose *why* (wrong file? too abstract? bad retrieval handle?) and fix the lesson, not just the mistake. |
| ≥3 | **Regression** — the system is failing to learn | Treat like a failing test (no-skip rule). Automatic promotion candidate: move the rule into `identity/` or into *enforcement* (launcher check, hook, CLAUDE.md line). Raise it with Kam at the next briefing. |

Rules:
- Same *underlying* mistake in a new costume still increments the weight — match
  on root cause, not surface form.
- Weights never decay automatically. They are only retired at weekly
  consolidation, with the reasoning written in the audit note.
- Positive reinforcement counts too: when Kam explicitly praises a behaviour,
  log it as `praise` — repetition there tells us what to *keep* doing.

## Ledger (newest at top)

| 2026-12-06 | 🟡 **SMALL FAULTS OF THE EVENING SEATS OF SUN 6 DEC (16:49 to the 18:59 rotation, then the seat that merged PR 2306), ALL CAUGHT BEFORE HARM. Carried from the 18:57 handover block, the instances not re-read by the recording seat: 'GO sent' written before the refusal was read; a lesson-label zero attested with a control on another field; a write and its send in one call (three more times by the 17:34 seat); voice and panel messages refused by their guards (twice more); four licences in one mail (deliberate); a name grep that could not match at a line start; a brief sent twice into refusals for form; a develop-unmoved condition checked at push start when the hook runs 16 minutes; a drafter's 'seven paths' over a list of six that passed a whole read at boot and was caught at the READY; two approximate clocks typed into a handover block that the tool accepted. The recording seat's own: the K 102nd brief's first send refused because the stamped SELF-CHECK line was in date's long form, not the send gate's form; a panel message refused for counts with no source; a find over the whole tree that ran past two minutes; a process listing printed whole (50 KB); the lesson-label zero again first given with the label's existence as its control, then re-run over every state and the archive.** Rule (re-applied): the SELF-CHECK line is pasted from date '+%Y-%m-%d %H:%M' in the send's own preparing call; a message to Kam carries no count unless its source is in hand; a search is bounded to the folder that can hold the answer; a listing is filtered before it is printed; the control of a zero is a query on the SAME field that returns a row. | the send gate, the panel and voice guards, own re-reads, the seats | +1 (rituals-wrap-and-notes family) | [[2026-08-14_i-read-representations-they-read-sources]] | each corrected before harm; listed in the 2026-12-06 note and the 18:57 handover block (STATE-wednesday-archive.md) |
| 2026-12-06 | 🟡 **SMALL FAULTS OF THE SEAT THAT RESUMED ON 6 DEC, ALL CAUGHT BEFORE HARM: (1) typed clocks four more times: 'between 13:0x' in a coordination mail draft to Tuesday (fixed before the send), '~18:2x' in the K 99th drafter commission (corrected by message before its output), a minute-x clock in a local chat absence reason (logged locally only), and a typed SELF-CHECK time in the S 156th brief (replaced from date before the send); (2) the GO to Seat K 99th quoted gate 433's line 1 with the head shortened to 12 hex to keep the gate's 40-hex count, so the quote was not verbatim; (3) an ANSWER to Seat C 58th told it to judge 55 percent 'by your own count' in the same mail that called that count the wrong instrument (corrected by a second mail a minute later); (4) a tap and its note line in one command (refused by the receipt guard).** Rule (re-applied): a clock is pasted from date in the composing call or left out; a quote is verbatim or labelled as shortened; an instruction that names an instrument is re-read against the mail's own premise before the send. | own re-reads, the drafter, the note and receipt guards | +1 (rituals-wrap-and-notes family) | [[2026-08-14_i-read-representations-they-read-sources]] | each corrected before harm; listed in the 2026-12-06 note |























































































**Rows dated 2026-11-25 and earlier live in [[_ledger_archive]]** (11-24..11-25 moved 2026-11-29 13:12 by the Sun 29 Nov successor seat after the stoppage (the 27 and 28 Nov wraps did not run), 14 row(s), conservation asserted; 11-23 moved 2026-11-26 05:30 by the 17:29 (11-24) rotation's successor at the 05:30 shift-change wrap, 11 row(s), conservation asserted; 11-22 moved 2026-11-25 05:30 by the 17:29 (11-24) rotation's successor at the 05:30 shift-change wrap, 6 row(s), conservation asserted; 11-19..11-20 moved 2026-11-23 05:30 by the 02:0x rotation's successor seat at the 05:30 shift-change wrap, 15 row(s), conservation asserted (1911 == 1911); 11-17 moved 2026-11-20 05:3x by the 04:5x rotation-successor seat at the 05:30 shift-change wrap, 14 row(s), conservation asserted; 11-15 moved 2026-11-18 05:31 by the 14:52 (11-17) successor seat at the 05:30 shift-change wrap, 12 row(s), conservation asserted; 11-13 moved 2026-11-16 03:4x by the 00:5x seat before its rotation, 12 row(s), conservation asserted; 11-10 moved 2026-11-13 05:3x by the 03:1x rotation-successor seat at the 05:30 shift-change wrap, 10 row(s), conservation asserted; 11-07..11-09 moved 2026-11-12 06:0x by the 04:1x (11-12) seat at the shift-change wrap, 35 row(s), conservation asserted (1800 == 1800); 11-06 moved 2026-11-10 05:3x by the 22:20 (11-09) seat at the 05:30 shift-change wrap, 19 row(s), conservation asserted; 11-05 moved 2026-11-09 05:3x by the 03:5x seat at the 05:30 shift-change wrap, 22 row(s), conservation asserted; 11-04 moved 2026-11-07 05:3x by the 04:0x seat at the 05:30 shift-change wrap, 17 row(s), conservation asserted; 11-03 moved 2026-11-06 05:3x by the 20:00 (11-05) seat at the 05:30 shift-change wrap, 19 row(s), conservation asserted; 11-01..11-02 moved 2026-11-05 05:3x by the 22:0x (11-04) seat at the 05:30 shift-change wrap, 38 row(s), conservation asserted (1697 == 1697); 10-29..10-31 moved 2026-11-03 05:3x by the 03:2x successor seat at the 05:30 shift-change wrap, 34 row(s), conservation asserted (1662 == 1662); 10-27..10-28 moved 2026-11-01 05:3x by the 00:0x rotation seat at the 05:30 shift-change wrap, 27 row(s), conservation asserted (1625 == 1625); 10-24..10-26 moved 2026-10-30 05:3x by the 03:2x successor seat at the 05:30 shift-change wrap, 14 row(s), conservation asserted (1601 == 1600 + 1 new); 10-21..10-23 moved 2026-10-27 05:3x by the 22:2x seat at the 05:30 shift-change wrap, 14 row(s), conservation asserted (1561 == 1561); 10-20 moved 2026-10-23 05:3x by the 22 Oct morning seat at the 05:30 shift-change wrap, 18 row(s), conservation asserted (1538 == 1538); 10-19 moved 2026-10-22 05:3x by the overnight Sonnet seat at the 05:30 shift-change wrap, 27 row(s), conservation asserted; 10-18 moved 2026-10-21 05:3x by the 15:01 seat at the 05:30 shift-change wrap, 9 row(s), conservation asserted; 10-16 moved 2026-10-20 05:1x by the overnight seat at the 05:30 shift-change wrap, 3 row(s), conservation asserted; 2026-10-12..2026-10-15 moved 2026-10-19 05:3x by the overnight seat at the 05:30 shift-change wrap, 50 row(s), conservation asserted; 10-10 moved 2026-10-14 05:3x by the overnight seat at the 05:30 shift-change wrap, 15 row(s), conservation asserted; 10-05..10-09 moved 2026-10-13 05:3x by the overnight seat at the 05:30 shift-change wrap, 87 row(s), conservation asserted; 10-04 moved 2026-10-08 05:3x by the overnight seat at the 05:30 shift-change wrap, 12 row(s), conservation asserted; 10-03 moved 2026-10-07 05:3x by the night seat c1dbe0b9 at the 05:30 shift-change wrap, 1 row(s), conservation asserted; 10-02 moved 2026-10-05 05:3x by seat 8e88f5e9 at the shift-change wrap, 1 row(s), conservation asserted; 10-01 moved 2026-10-04 05:30 by seat 73252fd5 at its 05:30 wrap, 8 rows, conservation asserted; 09-30 moved 2026-10-03 05:30 by the morning seat 73252fd5 at its 05:30 wrap, 9 rows, conservation asserted; 09-29 moved 2026-10-02 05:30 by seat 79817561 at its 05:30 wrap, 11 rows, conservation asserted; 09-28 moved 2026-10-01 05:30 by the evening seat cb6b682a at its 05:30 wrap, 6 rows, conservation asserted; 09-27 moved 2026-09-30 19:14 by the day seat cab52cfa at its rotation, 6 rows, conservation asserted; 09-26 moved 2026-09-30 00:05 by the overnight seat at boot, 10 rows, conservation asserted; 09-25 moved 2026-09-29 05:3x by the overnight seat at its wrap, 15 rows, conservation asserted; 09-24 moved 2026-09-28 05:3x by the overnight seat at its wrap, 2 rows, conservation asserted; 09-23 moved 2026-09-27 05:3x by the 09-26 evening seat at its wrap, 19 rows, conservation asserted; 09-22 moved 2026-09-26 at the 05:30 shift-change wrap, 28 rows, conservation asserted; 09-21 moved 2026-09-24 05:3x by the 00:00 seat at its wrap, 22 rows, conservation asserted; 09-19 moved 2026-09-22 07:22 by the 03:45 seat at its rotation handover, 15 rows, conservation asserted; 09-18 moved 2026-09-22 03:3x by the 00:05 seat at its rotation handover, 20 rows, conservation asserted (1192 == 1192); 09-17 moved 2026-09-21 00:50 by the 23:4x seat at its 70% checkpoint, 37 rows, conservation asserted; 09-16 moved 2026-09-20 03:5x by the 03:3x Sunday seat at its 50% checkpoint, 55 rows, conservation asserted (1104 = 1104); 09-15 moved 2026-09-18 10:0x; 09-14 moved 2026-09-17 05:10 by the 05:03 seat at boot, 28 rows, conservation asserted; 09-13 moved 2026-09-16 00:49 by the 00:1x seat at its checkpoint, 24 rows, conservation asserted; 09-12 moved 2026-09-15 11:08 by the 05:3x seat at its wrap, 12 rows, conservation asserted; (09-10 moved 2026-09-13 22:1x by the 17:48 seat, 76 rows, conservation asserted; 09-09 moved 2026-09-12 10:4x at the 09:15-rotation seat's 70% checkpoint under rule 3c, 112 rows, conservation asserted; 09-08 moved 2026-09-11 05:3x; 09-07 moved 2026-09-10 05:3x at the overnight wrap under CLAUDE.md rule 3c, 71 rows, conservation asserted; 09-06 moved 2026-09-09 12:5x; 09-04 moved 09-06 08:0x; 09-03 moved 09-06 00:06; 09-02 moved 09-05 08:1x; 09-01+08-31 moved 09-04; ≤08-29 moved 08-31 and 09-02.)

**Fleet-insight and agent-credit rows dated ≤ 2026-09-05 live in [[_ledger_fleet_insights]]** (moved 2026-09-05 under WED-145 Phase 0; conserved, never deleted).

| Date | What happened (root cause) | Type | w | Lesson | Status |
|---|---|---|---|---|---|
