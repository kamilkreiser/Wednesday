# DRAFTER-REPORT: Seat K 95th merge brief, PR 2296 (drafted 2026-11-29, 19:30 AEDT / 08:30:25Z by `date`)

Brief: /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/briefs_staged/2026-11-29_seatK_merge_pr2296.md

## (a) Commission facts measured wrong, overstated or unverifiable

- C1 WRONG. "The K 85th to K 88th seats merged in late November" names the wrong newest. The newest K merge brief with a wrap is **K 94th** (brief `briefs_staged/2026-11-26_seatK94_merge_pr2295.md`, wrap mail `2026-11-26_K94_wrap.txt`, record `5_Project_History/2026-11-26_seatK-94th`). K 85th was 2026-11-23 and K 86th to K 88th 2026-11-24 (folder names). K 89th to K 93rd are also newer than K 88th.
- C2 UNVERIFIABLE, and the pointer misleads. The K 94th brief does not quote the KS-2196 rules (it says only "Stuart's rules 1 and 3"). The K 93rd brief line 9 quotes the four, and its own provenance points at a drafter commission (`0_Brain/reference/2026-11-25_drafter-seatK93/commission.md` line 15), a second-hand copy. The true source is Stuart's comment on KS-2196 in Linear; I did not open it (needs the Linear key; I opened no credential). The brief carries the rules marked "NOT read at source" and leaves slot S9 for Wednesday.
- C3 WRONG. "The 29 Nov card's merge half may be [this seat's to deliver]". Card `...second-nogo-fix-or-accept-1129` is already delivered (`delivered_ts 2026-11-29T15:49:01 +11:00`, artefact the W 81st brief) and is not in the undelivered list. The one undelivered row naming KS-2366 is the **27 Nov card** `secuura-ks2366-repair-old-stuck-certifications-1127`, a many-part card the merge does not complete. The brief says so and tells the seat to mark nothing delivered.
- C4 OVERSTATED. "No Blocker by its severity rule": gate 424 line 27 says so, but its G424-3 text (line 151) says "By the letter of the severity rule a forged manifest does restore a blob the row never held, so I name it plainly for Wednesday. I rate it a Note." The verdict leans both ways. I quoted both in the brief and left slot S10 for her reading.
- C5 UNVERIFIABLE (not my reads): PR 2296 live state at 07:10:46Z, the head commit's parent and "5 files" by API, live develop, open-PR overlap, KS-2366's Linear state. No GitHub API or Linear call made. I measured the same figures from the builder's saved JSON `5_Project_History/2026-11-29_seatW-81st/evidence/pr2296_after.json` (head, base, 6 files, +1891 -0, 4 commits, title sha16 804dbb66b6ab545e, body 30925 bytes sha16 610a1b7083839a10): all agree with the commission. Gate 424 lines 8-11 give the same. The head-commit "5 files" and "none under services" is the gate's (line 10-11; line 11's zero count is the whole PR against base, which covers the commit).
- C6 PARTLY WRONG. "How its quoted path reached ssh" is the open guess. My read: U 26th's `sed` text from `.git/config` carries a backslash before each quote (`od -c`), so ssh got a path starting with backslash-quote. The exclamation mark is not the cause: K 94th's `clone_k94.sh` used the same `!CODING` path unquoted and succeeded (`clone_k94.out`). Not reproduced (no ssh run). The key file is present, 419 bytes.
- C7 MINOR. The W 81st HANDOVER opens with a title line; "FOR A MERGE SEAT" is its first `##` section. It does give head, tree (full 40-hex), push kit, body sha16, hook verdict and legs. I read it whole.
- C8 MINOR. Gate 424's header says finished 08:20Z; `verdict.md` and `STATUS.md` carry modification time 19:24 AEDT (08:24Z), four minutes later. I read the verdict whole and its sha16 is 945dbeb5765aa53d at 19:28; I cannot say it was unchanged between 08:20Z and my read.
- C9 CONFLICT in the commission's own rules. The send gate bans the words reversible, local, contained and low-risk, and R6 wants the hook verdict "in its exact words". The hook text contains "local stack not up", the grant limit contains "irreversible", and a finding's mutant name contains "contained" (I replaced that bullet with the BLUF's own text, so "contained" now reads 0). Final counts in the brief: reversible 2 (the `- reversible:` row and "irreversible" in the grant quote), local 1 (the hook's words), contained 0, low-risk 0. A literal-string gate will hit the first two; I kept the quotes exact.
- C10 PREMISE NOT MET (not a fault, a fit). R2 "unless the model brief requires a ticket line", R3 "if built from the PR body" and R5 "unless the method deletes the branch": K 94th's method needs no ticket line (Linear read only), builds the squash body from the tool (`Refs KS-2366`, link, gate line, trailer, never the PR body; subject = PR title), and has no delete-branch option. The brief says so.
- C11 NOT STATED IN THE COMMISSION, found: a pinned squash line for this head does not exist in the tool; STANDARD applies unless Wednesday words one. I proposed one for her word. The six paths and the two space-containing paths were not in the commission; I took them from the W 81st brief lines 72-76. The verdict path is under `2_Project_Files/qa-checks/`, not `0_Brain/reference/` as K 94th's was, which matters to the after_go gate text check.

## (b) Pointers opened, and whether they answer their use

- K 94th brief, HANDOVER, DECLARED, plan QUESTION, ANSWER, GO, verify, wrap-ANSWER, wrap mail: yes (the method, the slips, the verification at source).
- K 94th tools (four sha16, bytes, occurrence counts), `clone_k94.sh`/`.out`: yes. The tool header docstrings still say "Seat K 92nd"; they work (re-key carries).
- Gate 424 verdict, whole (281 lines): yes. W 81st HANDOVER, whole: yes. W 81st brief lines 66-76: yes (six paths).
- Both decision cards by `decision_queue.sh show`: yes. `list ruled --undelivered secuura-`: 205 rows, 1 naming KS-2366, control ks1019 1, needle 0.
- EXPIRING-GRANTS.md lines 13 and 79: yes, quoted exactly.
- `launchers.conf` line 48 and `inbox_routing.conf` line 216 hold `Secuura/Blockchain-K` (secuura-blockchain@agentmail.to|yes): yes. Routing row C5 is at `specs/model-routing.md` line 95; quoted in the brief's provenance.
- U 26th DECLARED.md: yes (the exact command and stderr). Name check: history 'seat k 95th' 0, control 'seat k 94th' 1; scoreboard 0 and 1. Other folders named 95th (`seatB-95th`, `seatR-95th`, `seatB-195th`) are other lanes. The K 94th brief names "K 95th" as its successor, so a count over `briefs_staged` reads 1; the history count is the rule.
- KS-2196 rules at source: NO (see C2).

## (c) Not established

Live PR/develop/head/mergeable/CI; open-PR overlap on the six paths; KS-2366 Linear state; Stuart's rules at their source; whether the live PR body still carries the Test Evidence block (I read the builder's saved body only); whether the merge tool accepts six paths with two spaces (K 94th ran ten with two); the model id (no `models_latest.json` at `fleet/`; it is under `0_Brain/dashboard/data/` per the W 81st stamp, left to slot S1); the cause of U 26th's error by reproduction; whether the merge seat should run the PR's 212-cell suite (I defaulted NOT RUN, flagged as W-item 4). Hygiene counts are from the builder's saved JSON, not the live PR.

## (d) Model brief chosen, and the three things the seat most needs

Chosen: **K 94th** (`2026-11-26_seatK94_merge_pr2295.md`), the newest K merge brief with a wrap on record and a fast-forward row like this one (the head contains develop, tree equals the head's own tree). Three things in how it ran:
1. The kit: four tools re-keyed by a counted edit, the one pinned squash-line edit on Wednesday's word, `--dry` before `--real`, the tree assertion first after the merge; the GO gate is strict (full head, pin, tree, `gate NNN` in lower case and the verdict path in the READY).
2. Its slips: two reads before `pwd`, a placeholder guard too wide on a dollar-brace, one sentence claiming more than was checked, a mail claim about a tap's timing it could not know. Launch to merge took 18.9 minutes.
3. The plan QUESTION carries launcher warnings verbatim, then WAIT; the merge is on Wednesday's own GO naming head, pin and tree; she verified the squash at source (tree, one parent, 10 files, the squash line once).

## (e) Brief size and last line

Bytes (`wc -c`): 42083. Last line: `- **Scoring:** at the wrap, on: brief facts measured wrong and named; the pins read at your own boot; tree equality and byte equality shown; the squash facts reported exactly; no edit, comment, deploy or deletion; what you declared.`

Proposed seat name: **Seat K 95th**. PROVENANCE rows: 23, all of the form fact | source | read 2026-11-29; every NOT-read row says so. Self-check: done at 19:30, found no contradiction, including R1 against the tool's own refusal on a moved develop.
