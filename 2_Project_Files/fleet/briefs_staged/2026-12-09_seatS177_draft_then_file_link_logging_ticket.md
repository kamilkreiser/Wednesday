# BRIEF: Seat S 177th, Secuura/Blockchain-S. BOARD SEAT: DRAFT ONE security ticket, send it to me, and FILE IT ONLY after my approval of its exact hashes.

## model: claude-sonnet-5-5
Routing row C7 (Sonnet posts only a body the coordinator approved byte for byte). If your pane's model differs, say so in your first mail and write nothing.

No box, code, PR, merge or deploy. Your only write: ONE new ticket, as Backlog, no assignee, no label, after my approval.

REC = `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/<machine date>_seatS-177th/` (new).
Form and tools to reuse: Seat S 176th's record `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-09_seatS-176th/` (its HANDOVER and tools: the filing and strict read-back tools). Re-key names and paths by counted edit.

## RULED BY KAM, NOT YET IN AN ARTEFACT
- Card `secuura-demo-pk-auth-swap-invite-mail-1209`: `ruling:  choice='a'  ruled_ts=2026-12-09T09:23:32.884838+11:00`. Option a "[a] Hold the auth swap until demo has mail"; detail verbatim: "Nothing changes on demo; the swap waits until mail is set up there (a separate card); a ticket stops one-time links being logged".
Re-run `bash /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/tools/decision_queue.sh show secuura-demo-pk-auth-swap-invite-mail-1209`; not ruled choice a = STOP and mail.

## THE TICKET (what it must say)
When auth does not send a mail (SMTP off, or not production), it writes the full one-time link, token included, to its log. Three places: the invite-claim link (issueInviteClaimLink), the email-verify link and the password-reset link. The invite-claim token is a 24-hour reset-store token: POST /reset-password with it sets the invited account's password. Anyone who can read auth's log can take over that account. Fix: never log a one-time link or token in full (log that a link was issued, with the masked address and a token fingerprint at most); a test that pins it.
Where: auth.ts, lines 190 to 207, 352 and 911 at develop 915092295c3b, as the 09:13 seat read them on GitHub. I do NOT know the file's full path. Find it at develop's CURRENT tip (read live; PR 2323 merged at 22134757e923 after that read) and cite the path and the line numbers you read, with the lines quoted.
Context to state: demo's auth runs with SMTP off and as development today (measured by Seat D 131st), so on demo the links are in the log now. Do NOT print or quote any real token, link or address from any log: you read code only, no box.
Priority 2. No relation unless you find an existing ticket on the same defect: if you do, STOP and name it in your mail (no new ticket).

## ORDER
1. The card check above. Read S 176th's HANDOVER and tools.
2. Read the code at develop's tip; search the board for an existing ticket on this (say how you searched and give a control that finds a known ticket).
3. Draft title and body into REC/drafts/. ONE QUESTION mail, topic `approve ticket draft, link logging`: the draft whole, its sha256 (title, then body), the path and lines read, develop's tip.
4. On my GO with the same two hashes: file it, read it back with the strict tool (title=True body=True), ONE STATUS mail with the KS id. Then HANDOVER, history.md entry, wrap mail, WAIT.

## CONTEXT LINES
At 70 percent on the pane statusline: stop, write HANDOVER, one STATUS mail, WAIT.

## STOPS
Any message to a person. Any change to an existing ticket (no comments). Any repository, CI or box change. A token, link or address printed anywhere. A hash that differs from my GO. A card not ruled choice a. An authorization error: report it, never work round it. Anything the tools refuse.

## AUTHORITY
Kam's ruling above and my approval of the draft, nothing wider. NOT covered: the fix itself (a build lane, later), demo's mail set-up (card secuura-demo-pk-mail-setup-1209, open), the auth swap.

PROVENANCE:
- the card | /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/tools/decision_queue.sh | read 2026-12-09 (show, whole)
- auth.ts lines and the demo settings | /Volumes/DevMASTER/WEDNESDAY/0_Brain/daily/2026-12-09.md | read 2026-12-09 (the 09:13 entry, whole)
- develop tip 22134757e923 | https://api.github.com/repos/Secuura/Distributed_Secuura/branches/develop (as kksecura) | read 2026-12-09
- form | /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/briefs_staged/2026-12-09_seatS176_file_five_tickets_from_s175.md | read 2026-12-09 (whole)

COORDINATOR'S STAMP. Wednesday wrote this brief herself. Unread by Wednesday today: auth.ts itself (the 09:13 seat read it), the KS board, S 176th's tools. Model: Sonnet, routing row C7.
SELF-CHECK: re-read end-to-end for contradictions | 2026-12-09 09:37
