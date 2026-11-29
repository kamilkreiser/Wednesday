# DRAFTER-REPORT: Seat C 48th, launcher extranet two lines (drafter, 2026-11-29)

## C. Commission facts measured wrong, overstated or unsupported
C1. "LINE NUMBERS HAVE MOVED ... the card was written against the launcher BEFORE Seat C 47th's edit" is WRONG. The queue entry's numbers (574; 509 to 512) match TODAY's 744-line file exactly. In the 708-line backup `Launch_Claude.command.pre-1129-briefcd` the same places are lines 538 and 477 to 480. Nothing needs translating. Source: `decision_queue.sh show secuura-launcher-extranet-lines-against-0905-rule-1129`; `/usr/bin/grep -n` on both files.
C2. The queue entry says line 574 "ends its extranet step with" `mark seen afterwards`: the phrase is MID-line, followed by "If the portal isn't configured ... never block." The brief's Edit 1 anchors on `confirmation below; mark seen afterwards. If the portal`. Occurs once in each file.
C3. The ruling's range 509 to 512 cuts one sentence in two. The sentence runs 510 to 514 (paragraph 509 to 515); the faulty words are on 511 and 512. The brief confines the edit to those and asks Wednesday (Q1) about line 510 (`On ANY push/deploy`, against the rules file's "batched at session wrap, not per-push") and 513 to 514. Seat C 47th wrote 509 to 514; mine is 509 to 515 for the paragraph including the pointer line.
C4. Seat S 136th's "SCOPE RULES 7" quote is the same place as Place 2, not a further repeat. The drafter found NO third place in the prompt text (section 4 of the brief lists every grep hit and why it is not a repeat).
C5. "The lines that say to notify Stuart and Peter" (plural) is one sentence, one instruction.
C6. The commission says the session hook is untouched by option a. Confirmed; but the hook's line 45 still says to POST the seen call before a seat's first call, so the launcher fix alone does not stop that prompt reaching seats. Hook line 13 comments on it; registered at line 31 of the settings file under BCH/.claude. Listed for Kam (brief section 4 item 8 and Q3).
C7. Ordinal: 'seat c 48th' reads 0 in history.md (confirmed); control 'seat c 47th' reads 1 (not "2" as was true for 46th this morning). No seatC-48th folder exists.
C8. The commission says S 135th has "six findings a to f" and K 95th "seven items a to g": confirmed. D 89th's section has two bullets (the second, about the harness injecting another tree's rules file when a seat reads inside a worktree, has no launcher line). S 136th's section is one sentence (Place 2) plus a note that S 135th's six were hit again. C 47th's "Found not touched" has five items (not six).
C9. Nothing in the commission was found unsupported about the card's text: option a's label and detail are as the brief quotes; ruled_ts 2026-11-29T19:41:42.755274+11:00; no delivered mark.

## The two places, today (file 744 lines, 43327 bytes, -rwx------, 29 Nov 17:33, sha256 038e68c7bfc20655f6b5954bcda7a5ac59e756299e35fc6225d9054500e07c4f; equals S 136th's measure)
- Place 1, line 574 (FIRST ACTIONS step 7): `... fold my open tasks + replies-to-me + new documents into the confirmation below; mark seen afterwards. If the portal isn't configured ...`
- Place 2, lines 511 to 512 (SCOPE RULES 7; sentence 510 to 514): `notify Stuart AND Peter — an extranet to-do per` / `person plus a Linear comment @-mentioning them — that significant ...`

## Other repeats (grep -n -i for seen, to-do, extranet, notify, Stuart, Peter, api/seen)
- 574 and 511 to 512: the two places, INSIDE option a.
- 510 (`On ANY push/deploy`): same sentence, inside the ruling's line range but not its words (batching): NEIGHBOUR, question Q1; not edited unless the STAMP says so. 513 to 515: tail of the same sentence, unchanged.
- 580, 606 (plan and confirm-back reads of extranet tasks), 574's own GET summary: reads, no seen call or to-do creation. OUTSIDE.
- 431 to 434 (coupled pair deploy key), 572 (Linear read of Stuart or Peter), 556 (Linear state Todo), 195 to 208 and 285 to 336 (shell code): not repeats.
- Outside the launcher, for the FOR KAM list: hook line 45 and 13, vault extranet skill line 17 (line 110 already forbids the seen call), workspace rules file Agent Mail section.

## What I read
WHOLE: the card (`show`); Seat C 47th's brief (185 lines) and its DRAFTER-REPORT head (to the brief section); C47 HANDOVER.md, DECLARED.md and mail/ready.txt; launcher lines 393 to 426, 493 to 516, 566 to 610; PROJ lines 176 to 200; the four HANDOVER sections FOR THE LAUNCHER'S NEXT EDIT (S 135th, K 95th, D 89th, S 136th) to their end or first 45 lines (S 135th's and S 136th's sections were read through their last launcher table/sentence; the trailing round-result text was skimmed); history.md counts.
IN PART: harness_c47.py lines 1 to 70 (header, constants, render function start) only; edits_c47.py, apply_c47.py, live_hashes_c47.py, am_c47.py NOT opened; plan_question.txt and the two C47 answers NOT opened; launcher lines outside the ranges above NOT read this session (grep only); the vault extranet skill lines 108 to 112 and a grep; the hook lines 13 and 45; settings file lines 28 to 34; D 89th and S 136th DECLARED.md by grep only.

## What I could not establish
1. Whether a whole-sentence rewrite of line 510 is intended by "as the rules file says" (batching): put to Wednesday as Q1.
2. Whether the proposed Edit 1 and Edit 2 wording renders exactly as typed: not rendered (read and draft only); the seat's harness proves it.
3. The exact line numbers after the edit: the new text keeps the two-line shape in Edit 2 and adds none in Edit 1 as drafted, so lines are expected to stay 744; the seat reports the real numbers.
4. What C47's harness does beyond line 70 (assertions i to viii and plant anchors) was taken from its READY, not re-read in code.
5. D 89th's FOR THE LAUNCHER bullet 2 (reading inside another seat's worktree injects its rules file) has no launcher line that I could tie to it; the brief tells the seat to write `no launcher line` rather than guess.

## Brief figures and gate checks
`wc -lc` of the brief: 132 lines, 28407 bytes (SELF-CHECK 20:46 pasted from `date`). Checked: PROVENANCE: and RULED lines exact and each alone on its line; provenance rows end `read 2026-11-29` (16 rows match the pattern); word-boundary grep of local, reversible, contained, low-risk reads 0 (the settings file is named without its local suffix on purpose); no line has both the word card and a quoted phrase; no typed clock; STAMP heading and `STAMP: (empty)` last. The write scope is stated in its own paragraph (one file everyone launched afterwards reads). Not run: any send, any git write, any launcher change.

## Should anything stop the launch?
No blocker found. Two things for Wednesday before the STAMP: Q1 (width of the edit) and Q3 (the hook's line 45 still prompts the seen call whatever the launcher says; it is outside the ruling). If the launcher's sha256 is not 038e68c7... at launch time, the seat stops (brief section 3).
