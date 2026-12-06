# BRIEF: Seat S 157th, Secuura/Blockchain-S. BOARD seat (Sonnet, routing row C7). Four Linear writes after the merge of PR 2304, each on its own licence from Wednesday: two filings, one comment on KS-1894, then the close of KS-2399. No code, no git, no deploy.

This brief is SHORT on purpose. Your kit is Seat K 99th's, which made the same three kinds of write today (a filing, a comment, a close with a comment).

## CONTEXT RULES
- Open NO memory note. Read this brief once, then `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-06_seatK-99th/HANDOVER.md` lines 7 to 30 (EACH WRITE, the tool list, TRAPS MET AT 99: traps 2, 5, 6 and 8 are yours), then gate 434's verdict lines 20 to 30, 48 to 63 and 71 to 84 only (`/Volumes/DevMASTER/WEDNESDAY/2_Project_Files/qa-checks/gate434-ks2399-ten-advisories/verdict.md`).
- Long outputs go to files in your record folder; read back counts, rc and the needed lines only. Wednesday reads your statusline; you do not measure your own context.
- NO `cd`; zsh rules; never `rm` (`mv -n`); keys only inside python, never printed. No git command in the shared checkout. No clock typed by hand: paste from `date` or leave it out.

## IDENTITY
Seat S 157th; record folder `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/<machine date>_seatS-157th/`. Ordinal [W: /usr/bin/grep -i -c over history.md, read 2026-12-06]: 'seat s 157th' 0, control 'seat s 156th' 2; re-run it. Mail: `[Secuura/Blockchain-S -> Wednesday] <KIND> ... (Seat S 157th)`, body line 1 `Seat S 157th`, to Wednesday only, no at-sign anywhere in any text you write.

## FACTS READ BY WEDNESDAY (each in the action that wrote this brief, 2026-12-06; re-read what you rely on)
- PR 2304 on GitHub (gh api as kksecura): merged true, merge commit bbd71d94a72b54a31612754c03d490e05cd3a727, merged_at 2026-12-06T05:19:12Z; develop tip = that commit, tree 9022c7fdc2282f246b5507b19f9389e7974854f4.
- Gate 434 verdict line 1 (carried from the previous Wednesday seat's whole read, and quoted in Seat K 100th's brief): `PR 2304: GO WITH NOTES (at head 1443f70e7166e4d468b10be16ad56eca73b0c0ed; tier 1)`. The squash tree equals the gated head's tree (Seat K 100th's HANDOVER line 5).
- KS-2399 live (Linear, board key, read-only): In Progress, not archived, 1 comment, no relations, no project, no label; assignee, creator and only subscriber are the board account. KS-1894 live: In Progress, project 'Dependency and Version Currency', 0 comments, only subscriber the board account, PR 2304 attached.
- At the develop tip, `apk add --no-cache postgresql16-client` is line 7 of `Blockchain/Dev/deployment/azure/migrate/Dockerfile` and line 73 of `Blockchain/Dev/services/originate/Dockerfile` (GitHub contents API at bbd71d94a72b; control: `services/billing/Dockerfile` has no such line). Both carry a comment 'Versioned pin (KS-420 #1)'. Whether any OTHER of the 37 Dockerfiles carries it: NOT read by me; you read it (GitHub contents or tree API, not git in the shared checkout).
- The image-build failure itself ("unable to select packages: postgresql16-client (no such package)", originate and migrations targets, every other stage canceled) is gate 434's measurement (verdict lines 48 to 58), unread by me at the job log.

## THE FOUR WRITES (plan first; nothing is written before its licence)
A. FILE a ticket: the CI image build fails on `postgresql16-client` under `node:24-alpine` (base-image drift; fails every PR's image build; a local or Kintsugi build of the originate and migrations images is likely to fail the same way: say 'likely, not measured'). Body: BLUF, where (the two files and lines, plus what your census of the 37 finds), the log line as gate 434 quotes it, what it blocks (no CI image evidence for any head; the four platform suites skip), KS-420 named as the origin of the pin, direction left open (measure which client package the current Alpine release carries before choosing). Before drafting: search the board for an existing owner (`postgresql16`, `postgresql-client`, `apk`, `image build`), each search with a positive control, and read KS-420 (state only matters: if a live ticket already owns this, propose a comment there and file nothing).
B. FILE a ticket: three dependency follow-ups that gate 434 names and no ticket owns as far as I know (you search first; KS-2398 owns the minimatch override itself): (1) the root override selector for glob 9.0.0 to 14.0.1 has the value `^14.0.2`, which admits 14.0.2 to 14.0.5, inside GHSA-c6wh (verdict lines 80 to 84); (2) the stale deepmerge baseline row GHSA-gcqx-w48m-w2h4 (named in KS-2399's own 'Not in scope' list; read the baseline file at the tip on GitHub before you describe it); (3) `engine-strict=true` with five manifests declaring `>=18.0.0` while minimatch 11.0.10 needs `20 || >=22` (verdict lines 71 to 78). If your search finds an owner for one of the three, drop it from the body and name the owner in your plan.
C. COMMENT on KS-1894: one short line set saying that PR 2304 (merged as bbd71d94a72b) removed every glob 7.2.3 from the audited locks by override to 14.0.7; that under glob 14 three dev-only consumers that expect the glob 7 export now break in a different way: test-exclude 6.0.0 (cannot load), `jest/reporters` (coverageThreshold globs) and jest-runtime (the not-found hint, inside a try/catch); that each is unreached by any configured path or was already broken at the base (gate 434, G434-2304-1 and G434-2304-2); and that the ticket's open direction now reads: a jest major that no longer expects the glob 7 export. Take every claim from the verdict lines above, not from this sentence.
D. CLOSE KS-2399 (In Progress to Done, not archived) with a closing comment that names the merge commit, gate 434's line 1, that the Kintsugi deploy follows as a round, and the keys of A and B and the KS-1894 comment as the owners of what is left. D is licensed only after A, B and C are read back.

## STEPS
1. Boot: preflight saved verbatim; ordinal; Linear identity (the board account); re-key K 99th's `file_k99.py`, `comment_k99.py`, `move_k99.py`, `find_k99.py`, `lin_k99.py`, `show_k99.py` into your tools by COUNTED derive, pre-edit copies kept, ast check before each write of a tool, every assertion kept; allow-lists re-aimed (comment: KS-1894 only; move: KS-2399 only, to Done); expected mention count 0 everywhere.
2. Searches and reads for A and B. Draft the four texts as files. Mail ONE plan QUESTION: search results with controls, the four texts in full, each text's byte count and sha256, the dry run of each tool. WAIT.
3. On each licence (Wednesday names the sha256 values): A, then B, then C, each ONE real write, read back byte-equal. Mail a STATUS with the two new keys and the comment id. Then, with the two keys filled into D's text, mail D's final text and sha256 and WAIT for its licence. Then D, read back (state Done, not archived, 2 comments).
4. WRAP on Wednesday's word (history.md entry at the top, HANDOVER, DECLARED).

## AUTHORITY
- D rests on the register row 'WEDNESDAY: CLOSE ON MERGE for 2 weeks (Secuura)' in `/Volumes/DevMASTER/WEDNESDAY/0_Brain/tasks/EXPIRING-GRANTS.md` (Kam, live board 2026-11-30 21:32:55, card `secuura-lift-rules-two-weeks-which-1130` = a; ends END OF MONDAY 2026-12-14). Its conditions, which I read as met and you re-check at D: the fix merged on develop; its QA gate passed at the merged head; nothing else open on the ticket (every item built or owned by another ticket: that is what A, B and C do); not payment; no Peter, Stuart or pending-Kam wait on it. If your reads disagree with any of these, STOP and QUESTION.
- A, B and C are ticket hygiene on our own board by the board account; no person is subscribed to KS-1894 or KS-2399 at my read. If a person other than the board account appears as subscriber, assignee or mention target at your read, STOP and QUESTION (a comment would notify them).

## RULED BY KAM, NOT YET IN AN ARTEFACT
- None for these four writes.

## OUT OF SCOPE
Any fix of the Dockerfiles or manifests; any PR; any deploy; KS-937; KS-2398's content; archiving anything; any ticket not named here; priority, assignee, label, project or relation on the new tickets (leave them empty, as KS-2398 was filed) unless your plan proposes one and the licence names it.

PROVENANCE:
- PR 2304 merge state and develop tip | GitHub API as kksecura (`gh api repos/Secuura/Distributed_Secuura/pulls/2304`, `.../commits/develop`) | read 2026-12-06
- the two Dockerfile lines and the billing control | GitHub contents API at ref bbd71d94a72b54a31612754c03d490e05cd3a727 | read 2026-12-06
- KS-2399 and KS-1894 live fields | Linear GraphQL with the Secuura board key, read-only | read 2026-12-06
- gate 434 findings G434-2304-1, -3, -4, -6, -7 | /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/qa-checks/gate434-ks2399-ten-advisories/verdict.md lines 18 to 99 (read by Wednesday) | read 2026-12-06
- the kit and its traps | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-06_seatK-99th/HANDOVER.md (read whole by Wednesday) and its tools folder listing | read 2026-12-06
- the CLOSE ON MERGE row | /Volumes/DevMASTER/WEDNESDAY/0_Brain/tasks/EXPIRING-GRANTS.md | read 2026-12-06
- ordinal counts | /usr/bin/grep -i -c over /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/history.md | read 2026-12-06
- routing row C7 | /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/specs/model-routing.md | read 2026-12-06

SELF-CHECK: re-read end-to-end for contradictions | 2026-12-06 16:52 | Wednesday: no write before its licence; D after A, B, C; no at-sign; nothing deploys
