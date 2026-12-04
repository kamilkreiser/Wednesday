STARTABLE: yes — owed 330 is open (BACKLOG :2528 `- [ ]`; live 05 still holds the re-tensed sentence, 1 hit), one frozen row closes it, proved on copies (8 of 8 CHECK PASS, 3 of 3 controls FIRED), no lock, disjoint (pairs 155 overlapping 0)
Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-05_B2620C_SEAT-X263_oxpd2-readiness-05-owed-330.md`, 26786 bytes; sidecar `.measured` 59 of 59 measured, `stamp_check.py` rc=0.
Seat reading total about 61 KB (kit 26.8; project CLAUDE.md 12.2; BACKLOG 330 about 2; 05 excerpts 5.0; gate verdict excerpts 4.1; tools 11.1).
BLUF: ONE line of `1_Project_Definition/Design/05_readiness-to-build.md` changes by ONE frozen row. Default row R puts back the old words of the 2026-11-21 sentence at line 245 ("is still not established (C-39)."), so line 312's "each earlier sentence keeps its words" is literally true (310 of 310 earlier lines are prefixes of their new lines). Alternative row T (frozen and proved) instead makes line 312 name the changed tense.
Seat X263, lane `.tools/b2620c-x263`, pane `Datasec/OXPd2-X263`, opus (project CLAUDE.md:7), ONE G2 gate, lock none, no git, no gh, no Jira.
Item re-measured at the stamp-relevant state: 330 OPEN (BACKLOG `^330\. - \[ \]` 1, control 329 1); P1 re-tensed sentence in live 05 = 1; P2 old words = 0 (control in .pre-1205.md = 1); live 05 sha256 49eee915... (= X256's predicted and placed bytes).
Source: sweep B2619 line 115 (OXD, owed 330); the gate's finding m1 (B2607 VERDICT.md:123) offers the same two closes.
BASE: OXPd main GET 589f8a12871e5c27be3de77cfe63af3d2067d8e4 (08:03:35, = RELAYED). It only dates the read: the lane touches no repository file.
X260: LIVE in the code repository. Its 11 paths do not intersect this lane, so its landing is not a stop for this lane (and the kit names it as no bar in REFUSE).
OWNS intersection (`fleet/state/s401/d2620c/disjoint2620c.py`, saved `disjoint.txt`): lane C's 5 globs × 31 others (lanes A, B, F, G with their lane folders, D NexusAI, E MPS, X260's 11 paths, BACKLOG, CLARIFICATIONS, both history paths) = pairs 155, overlapping 0; X260 paths counted 11; controls Design/**, build/x.py, CLARIFICATIONS all FIRED.
Proved by the drafter on copies: apply R and T; check R (`keeps-words 310 of 310`) and T (`309 of 310`, named exception); diff vs .pre-1205 = `220c220 245c245 290c290 310a311,312` for both; predicted sha256 R a4466175..., T c7676865...; project scanner copy `scan_record` [] on both rows and both changed lines (controls S-NAME, S-COORDPATH fired).
Part B prototype (PDF reprint by X256's own pdf05_x256.py copy, in my scratch): pandoc rc 0, Chrome rc 0 (pids ended), 19 pages, fonts HP Forma DJR Office Regular/Bold + Menlo; colours #0D293C #475569 #FFFFFF only, rgb( 0; `pdf330_x263.py` PASS; control on the live PDF FAIL 2 (FIRED).
NOT run by the drafter: the PLACE steps (temp + os.replace onto the live file); any write in the project; B-LOOK by eye.
Q-C1 (close): row R, restore the old words (default; RECOMMEND R: it follows the document's own dated-update convention and needs no new sentence). Alternative T.
Q-C2 (PDF): default `A only`, because the commission's owned list names the `.md` only. RECOMMEND `A and B`: without it the 03:26 PDF keeps the re-tensed sentence while the `.md` does not; cost one pandoc + one Chrome run, proved.
Q-C3 (gate): ONE G2 gate (default; recommend it). Alternative: no gate, records pass reads A-CHK.

## More questions
- Q-C4 (window): WORK DONE Step 0 + 30 (A) / + 45 (A and B); HARD STOP Step 0 + 90 (default; recommend).
- Q-C5 (names): X263, b2620c-x263, pane Datasec/OXPd2-X263 (default; `ls briefs | grep -c -i X263` 0 before writing, control X260 3).
- Q-C6 (no new dated note in 05 for the restore): none (default; recommend: 05's 2026-12-05 details paragraph already describes the result).

## Chain inputs (each made earlier or at BASE)
Step 1 `<src>` tools, TTF, scanner (BASE) -> Step 2 before-copy (BASE 05) -> Step 3 apply/check/place (Steps 1-2) -> Step 4 PDF (Step 3's work .md; Step 1 style/TTF; Step 2 before PDF) -> Step 5 manifest (Steps 3-4).

## Files the drafter wrote
- The kit and its `.measured` sidecar; this report.
- Scratch `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s401/d2620c/`: `seat-tools/` (edits_x263.json 5680305c..., fix330_x263.py 97291a06..., pdf330_x263.py c8e0207a..., byte copies pdf05_x256.py 96b2e5e4... and style05_x256.html c25c9841...), `in/` (copies of live 05 .md/.pdf and .pre-1205.md), `proto/`, `logs/`, `scan_copy.py`, `disjoint2620c.py`, `disjoint.txt`.

## UNMEASURED
- Whether any pane writes 05 at launch time: at drafting `tmux list-panes -a` showed no OXPd pane, only `%0 tuesday`. Stamp S3 re-reads it.
- The B-LOOK by eye on the prototype PDF: not done.
- The scanner returned [] on line 245 even though it holds the older `B1817`. The pattern did not flag it, so the scanner reads that shape as clean: a fact about the scanner, not a check of mine.

## Outside the fences
- Nothing written in any project folder, no Jira/GitHub write (one `gh api -X GET`), no mail, no board post, no build, no /tmp.
- Chrome and pandoc ran twice each, in my scratch only, each ended by pid.
- No decision card read.

## Ledger rows applied
- 12-04 s373: every PRIOR-WORK count carries its exact command and control.
- 12-04 s385: fill-in shas are scanner-safe; the scanner was run on the frozen texts.

LAST READ: Sat  5 Dec 2026 08:09:47 AEDT
