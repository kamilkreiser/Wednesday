---
date: 2026-12-11
type: remaining-work-list
source: Friday (laptop seat), for Kam's ask in the terminal on 2026-12-11 ("a comprehensive list of everything that needs to be done to complete the claude to claude project")
status: a list, not a plan; no lane launched by it
project: General / Claude to Claude (CoAgent), no client
---

# CoAgent: everything left to do, as of 2026-12-11

## How this list was made, and what it rests on

- **Read today at the server:** main `d3f9f3fc`, branch `wizard` `00e5f630` (4 commits ahead of main, not merged), 73 lane branches merged, 2 not merged (`wizard`, and `measure-2`, whose content landed as `measure-2b`). `BACKLOG.md` at main: 356 open entries, 89 closed (grep on the checkbox lines).
- **Probed today at main (git grep, with a control that hit):** the daemon does not use the scanner crate; no `audit verify` command; no conversation view; no mode switch in the daemon; no result capture in the hook; no `/collaborate`; the app has no code-linking calls yet; the app bundle is still switched off in `tauri.conf.json`; the gate is still refused on Windows.
- **Taken from documents, not re-measured today:** the gap rows G01 to G68 of note 25 (written 24 Nov), the lane census of note 26 (29 Nov), the installer plan of note 32 (6 Dec), and the handover's owed lists (8 Dec). A lane is called "not started" when no branch of its name exists on the server and note 26 said the same. Sub-items inside a merged lane were NOT checked one by one, so some rows marked "part" may be further along than shown.
- **"Complete" is not defined in any document.** This list uses the bar note 25 used: your "one beta with everything" (groups, observers, native Windows), the two modes (allow and approve), the two views, an installed app, signed packages, user documents and a private beta.

## A. The installed app (the path to your first click-through)

1. **WIZARD lane: one fix, then a re-check, then merge.** The check said NO GO on one item: a failing add-on step can pass the start test. A fix order is drafted, not yet second-read or issued. Since the restart this needs three launches: a reader, a build seat, a check seat.
2. **WIZARD, held parts:** the tray's Uninstall item with its question and the delete branch (moves the data folder to the Trash); screen 1's linking sentence.
3. **LINK-UI lane (not started):** screen 6 wired to the short code (Mac shows the code and the address; PC types them in), the local-only warning, the three-word check after joining, the long-line boxes removed or kept (your call, item E-6 below).
4. **Next SERVICES round (list carried from 8 Dec):** End's restart can begin a program while an adoptable one answers; three false or loose sentences (C-1, C-2, C-3); C-7 rows; N4; ADDENDUM-10 item 2; the Mac's asking screen for the data folder at uninstall; reader notes; your ruled two-line change to the uninstall words (card of 7 Dec, not yet in the code); the verdict's c1 (refuse unsafe work folders), c2 (the renderer and a world-writable CoAgent folder), c3 (a save during a live session).
5. **Next LAUNCH words round (carried):** N3-1, N3-2, N3-4, N3-5, N4-1, N4-2; L-m2 to L-m4; notes N-1 to N-11; the refusal line for a name holding a control byte; the README test counts; the whole-answer assertion.
6. **WIZARD later round (from its verdict):** m1 to m5, n1, n2, c4.
7. **PACKAGING final:** switch the bundle on with all lanes in; build the Mac `.dmg`; build the PC setup program on the PC (work order WO-P2); check both against the expected file lists; the Windows uninstall run with the daemon running.
8. **Never yet seen by anyone:** the wizard's screens, the folder picker or any dialog in a real window; anything of the installed app on the PC; a real launch at today's main. A Mac-only first look is possible once items 1 and 7's Mac half are done.
9. **Your two-machine click-through** of the installed app (Mac and PC), then a findings round.
10. **Risks the first look will settle:** the macOS firewall and local-network dialogs; Smart App Control on the PC; the PC's two networks; the Mac's address changing between sessions; an app crash leaving a daemon behind; Claude Code versions outside the measured range.

## B. Core product, built in part or not at all

| # | Piece | State | What is left |
|---|---|---|---|
| 1 | Session binding (GATE-BIND) | Merged (two lanes) | Not checked item by item: the owner's answer to a terminal prompt learned by the daemon (G43), truthful "who asked" on cards (G44), calls over 128 KiB (G45), card or summary (G46), a hand `send` from any program (G47) |
| 2 | Known tools: the product's own inbox and wait taught to the policy (KNOWN-TOOLS, G35) | Not started | Needed before allow can read peer text |
| 3 | Scanner wired into the daemon (SCANNER-WIRE, G51) | Not started | The scanner crate exists; the daemon does not call it |
| 4 | The mode switch: allow and approve in the running daemon (DAEMON-MODE, G48, G49) | Not started | Mode value, the switch on a surface the agent cannot drive, back to approve at restart; the allow texts |
| 5 | Conversation view (CONVERSATION, G52) | Not started | Both sides list the same messages; the notice; the other side's mode as one word |
| 6 | Result capture (RESULT-CAPTURE, G50) | Not started | Exit and size of each action shown in the activity view |
| 7 | Activity view, the rest (G37) | Not started | Kind and target for allowed and refused calls, subagent mark, local time |
| 8 | Audit, the rest (AUDIT-NEXT-B and G53's remainder) | Part | `coagent audit verify`; the verdict's F-2, F-4, N-3; rate limits; a full log handled; audit on Windows (refused today) |
| 9 | Audit notes (AUDIT-NOTES, G04 to G08) | Part (the email masking lanes landed) | Redaction misses, two small faults, test items, the design items, receipts and full capture |
| 10 | Roster notes (ROSTER-NOTES, G09, G10) | Not started | Removed keys coming back under a new id; deputy notes |
| 11 | Relay notes (RELAY-NOTES, G22, G23) | Not started | Slow-reader timeout test, identity-file notes, wipe the TLS key |
| 12 | Daemon leftovers (G29, G30) | Part | Items waiting on rulings; a lost invitation blocking a new one |
| 13 | Policy leftovers (G68 and any open notes) | Part | The 160-word bound, custom helper types, recursive search under default exclusions |
| 14 | Groups of 3 to 8, observers, the deputy in a live session (GROUPS-WIRE, G54) | Not started | Large |
| 15 | Commit-then-reveal verify for introduced pairs (VERIFY-COMMIT, G55) | Not started | Design note first |
| 16 | Browser console with embedded terminal (CONSOLE, G60, G39) | Not started | Large; also the safe place to confirm the switch to allow if no other is found |
| 17 | `/collaborate` entry point (COLLABORATE, G61) | Not started | The skill, the plugin shim, the hook as `coagent hook` |
| 18 | Connection choice at start (CONNECTION-CHOICE, G63) | Not started | Waits on your item E-19 |
| 19 | `coagent doctor` for the gate; the update notice (part of G62) | Not started | |
| 20 | Unread peer text stored in clear (G67) | Open | Accept and say so, or encrypt at rest |
| 21 | Both-agree mode | Design only | Not part of the two modes you ruled; built only on your word |

## C. Windows

1. **WIN-SECURITY (G18, G19):** refuse a data folder another account can open; pipe caller checks. Not started. Owed before any Windows build goes to another person.
2. **The second-account test (G20):** needs the empty second Windows account you agreed to.
3. **The plugin maker on Windows (G11, G12):** not started.
4. **The gate on Windows (W-GATE-ON, G56, G57):** not started; the PC runs ungated today.
5. **Windows lifecycle (W-LIFECYCLE, G58):** hosting a relay, closed window and logoff, second Ctrl-C, folder sync.
6. **Windows test layer (W-TESTS, G59).**
7. **The first real `shutdown` of the daemon by the app on Windows,** and the uninstall with the daemon running (in WO-P2).
8. **Owner call carried:** lower-case `anthropic_` names are not removed on the Mac while the PC compares without case.

## D. Release

1. **Signing:** Windows through Microsoft's service and a Mac developer signature and notarisation. Both need your accounts and cost money.
2. **One-command install and the marketplace entry (G62).**
3. **User documents (USER-DOCS, G64):** install, first session, the two modes and their limits said plainly, `SECURITY.md`, the disclosure texts.
4. **README refresh** (stale again since the audit and the app landed).
5. **Continuous integration** (a proposal file only today); fuzz targets run (needs a nightly toolchain); Linux never run.
6. **The two-hour soak with injected drops; an external review.**
7. **Pre-publication sweep on the final tree; the history** (rewrite or a fresh squashed repository) if it goes public.
8. **The private beta:** 5 to 10 pairs, then a findings round.
9. **The open BACKLOG:** 356 open entries at main. Many sit inside the rows above; they have not been placed one by one since 24 Nov, so a sorting pass is owed before anyone says "nothing else".
10. **Phase 2 (agents from other makers):** in the requirements, outside this list's bar.

## E. Yours: decisions and acts no agent can make

Answered already and not listed: model runs for measurement, the second Windows account (yes, when ready), the terminal search gap, the activity view's cut mark, the installer rulings of 6 Dec.

1. Where you confirm the switch to allow (the measured finding: a typed line and Claude Code's own dialog are not safe from the agent).
2. The words you read in allow; the conversation notice.
3. What Claude Code's prompt shows: the whole card or a summary.
4. A hand `send` from any program of yours: same proof as reading, a separate socket, or out of scope.
5. In allow: refuse fetches from your own machine and the cloud metadata address, or not.
6. The long-line linking boxes: removed or kept as a fallback.
7. The data folder at uninstall: ask with "keep" pre-selected, always keep, or ask with nothing selected (if not already settled by your 6 and 7 Dec cards: to be checked against the 96 ruled cards not yet marked delivered).
8. Seal timing and how many filed logs are kept.
9. A lost invitation: replaced by a new one, or "end first".
10. Groups: whether people your deputy let in take part in the signed log; what a hard verify failure does.
11. Receipts telling a "nothing" member counts and times; full capture in the log.
12. Unread messages at rest: accept, or encrypt.
13. The Windows gate test on a PC without Git for Windows; model runs on the PC.
14. The two policy limits (the 160-word bound; custom helper types).
15. The outside connection service, if any.
16. Signing accounts and spend; a hosted build machine.
17. Public or private at the beta; history rewrite or a fresh copy.
18. Who joins the beta, and when.
19. Your time at both machines: the click-through, the Windows sittings, the second account.

## F. Housekeeping owed by the coordinator

- 96 ruled cards of this project are not marked delivered: a reader lays each against main (some may hold work not yet in the code).
- Project history entries for the later seats of 7 Dec.
- The screen recording notice of 8 Dec is unexplained; the folders that could explain it went with the restart.
- Tool fixes on Friday's own side (push and note tools meeting each other, a wake when the coordinator's pane shows a dialog).

## Size, honestly

Note 26 (29 Nov) put the agents' part of "one beta with everything" at 16 to 30 calendar days from then, with the beta after it. Since then the installer was added (your 6 Dec ask) and three of its five lanes are on main (services, launch, packaging) with the short-code pairing beside them; of the 21 core lanes note 26 listed as not started, session binding is the one found on main by its branch name today. No new estimate was made today.
