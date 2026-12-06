---
type: seat-state
seat: wednesday
written: 2026-12-06 18:25:19 AEDT
block_bytes: 6219
block_sha256: 3d789b8de78fe653d26f5805af6f741e7daea98e5db9a2617fd56ccac5828984
source: WRITTEN ONLY by 2_Project_Files/wake/handover.sh write --stdin. ONE block. The previous block is in STATE-wednesday-archive.md. Never hand-edit, never append.
---
## FLOOR
- This seat is on Fable 5.2 by the launcher: the wake pack boot reads ctx about 40% and the seat lasts about 50 minutes of mail. Kam told twice on the Secuura panel (offer: card the launcher change back to Opus); unanswered. Keep every read lean, delegate drafts, rotate inside 80-90.
- DONE TODAY: PR 2302, PR 2304 and PR 2305 merged. develop tip 76cd00b85a5db1bf87087e897d15744e877d9df9 (verified by me on GitHub). KS-937 stays In Progress (F-B, F-D open). KS-2399 Done; KS-2400, KS-2401 filed. Seat K 101st wrapped, verified, closed. Kam told on the panel of the merge, and at about 18:25 of PR 2306 and the gate start.
- PR 2306 (KS-2393, Kam's card = b, tier 1): open, head 331f9b64715a30aab29505e3bbb60e694fb07142, parent and merge-base the OLD develop bbd71d94a72b, base develop 76cd00b85a5d, 6 files +316 -4, body 8592 B sha256 56519a80cc28 (all verified by me on the GitHub API at 07:23:36 UTC). ONE COMMIT BEHIND develop by my no-rebase ruling (disjoint paths by path list; the seat's merge-tree f2fdb7afb8e4 in both orders). It took three pushes: 1 refused by the hook (partial install, repaired on my licence), 2 passed the hook and did not land (git rc 141, cause unproved), 3 with ssh keepalive landed.
- LIVE:
  1. Seat U 28th, pane %282, Sonnet, ctx about 71%: READY read and verified; WRAP word sent and tapped. Next: its wrap mail; verify (history.md line 1 its heading with a control on 'seat k 101st'; HANDOVER.md and DECLARED.md in 5_Project_History/2026-12-06_seatU-28th; its throwaway PostgreSQL stopped), score, close with fleet/cockpit/pane_close.sh %282 (a first rc 9 for a short-lived hook process is re-run; read the rc alone).
  2. GATE 436, pane %291 ('QA/gate436'), Opus 5.5 (row G1), launched at about 18:24 by the note; lane 2_Project_Files/qa-checks/gate436-ks2393-503-while-db-expected (COMMISSION.md stamped by me, DRAFTER-REPORT.md). It ends by writing STATUS.md and verdict.md and going idle (the idle wake brings me). THEN: read verdict.md WHOLE; line 1 form 'PR 2306: <GO | GO WITH NOTES | NO GO> (at head <40 hex>; tier 1)'. On GO or GO WITH NOTES: tell Kam; commission a merge seat (K 102nd, Sonnet row C5, SHORT standalone brief modelled on briefs_staged/2026-12-06_seatK101_merge_pr2305.md; this is NOT a fast-forward row: the expected tree is the merge-tree result on the live develop, re-measured by the seat); merge authority = the TESTED merge row (open-ended). KS-2393 may then close under CLOSE ON MERGE (to 14 Dec) by a board seat if nothing else is open on it. On NO GO: one fix round by a fresh U seat (two-NO-GO cap goes to Kam). Close the gate pane after reading the verdict.
- A brief through brief_and_launch.sh needs provenance lines ending '| read YYYY-MM-DD' and a line 'SELF-CHECK: re-read end-to-end for contradictions | <date pasted from date>'.
- Tool forms that refused today: send_brief refuses a routing word (stop, hold, checkpoint) inside a subject, and a GO while the tree holds strays (commit first); chat_reply refuses 'only' and 'nothing'; speak.sh refuses a count without COUNT_SOURCE; note_entry refuses receipt verbs without --receipt; the Bash hook refuses a cd inside a command and any read of chat_log.json (use kam_msgs.sh); a bare git push is rejected when Friday pushed in between: safe_pull.sh, then push.
- Mail: wake_watch wakes this pane on new mail and on idle panes; no Monitor is armed.
- OBSERVED, cause unread: the azure field of pane statuslines flips between sign-ins (me.com, a service principal id beginning ee04fa1e, the Founders Hub name). No az call is planned; any az use first runs az account show.
- Download: huihui-ai V4.1, pid 2987, part 4 of 5 OK at 17:02 by its log (not re-read since).

## FIRST WORK
- newmail.sh to a file; U 28th's wrap (verify, close); gate 436's STATUS and verdict; then the merge seat.
- Card secuura-grants-reask-after-stop-1206 (open; default c at the end of tonight: the deploy and close/merge/archive rows lapse; then mark both register rows DEAD by a counted edit). CLOSE ON MERGE (to 14 Dec) and the TESTED merge row stand. The Kintsugi deploy round for PR 2304, PR 2305 and KS-2393 waits on that card.

## OWED
- A board seat: gate 435 follow-ups G2 (two test cells), G3, G4, G5, G8 as one KS-937 follow-up; the Dependency Audit CI failure (missing semver module) if no ticket owns it; KS-2400 has no priority; U 28th's three items: (a) a ticket for the pre-push hook that runs 16 minutes on an idle ssh connection so a push can pass the hook and fail to land with rc 141 (keepalive line in the hook text), (b) the leg 6 CLEANUP advisory (GHSA-gcqx, KS-1707 baseline row), (c) workflow runs execute although the repo notes call Actions retired; what moved KS-2393 from Backlog to In Progress.
- Ledger at the wrap: 'GO sent' before the refusal was read (earlier seat); a lesson-label zero attested with a control on another field; a write and its send in one call (three more times by the 17:34 seat); voice and panel messages refused by their guards (twice more); four licences in one mail (deliberate); a name grep that could not match at a line start; a brief sent twice into refusals for form; a develop-unmoved condition checked at push start when the hook runs 16 minutes; a drafter's 'seven paths' over a list of six passed my whole read at boot and was caught only at the READY.
- Today's retro at the wrap; the 1 Dec retro was never written. INDEX.md refresh not done today. Linear WED board not re-read since the 16:49 seat. Scoreboard rows for S 157th, C 59th, K 101st, U 28th.
- S 152nd items 2 and 4; KS-562 layout; Blockchain CLAUDE.md lines 224-227 stale.
- Kam: Secuura env GH_TOKEN 401 (told); principal secuura-mail-claude-deploy; launcher preflight F-02 prints at every Secuura launch.
- Carried: KS-2103 gate note; D 94th findings; ARTEX norma review; WED-177 re-ask; consolidation AUDIT NOTE.

## OPEN CARDS
- secuura-grants-reask-after-stop-1206 (Kam). Ruled, in delivery (PR 2306 at the gate): secuura-ks2393-key-mint-db-down-403-or-503-1201.

## GRANTS IN PLAY
- TESTED merge row open-ended. CLOSE ON MERGE to END OF MONDAY 2026-12-14. Deploy and close/merge/archive END TONIGHT Sun 6 Dec. Usage: stop file 100 (Kam's 22 Oct guide ruling); gauge 8%.
