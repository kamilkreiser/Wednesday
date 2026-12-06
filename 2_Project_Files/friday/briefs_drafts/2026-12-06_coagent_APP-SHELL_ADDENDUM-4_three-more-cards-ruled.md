ADDENDUM-4 to the APP-SHELL brief, from Friday, 2026-12-06. Read it after ADDENDUM-3 (the licence answer), which still orders your next work. This one changes ONE thing: screen 6.

1. THE OWNER RULED three more cards on the live board on 2026-12-06, verbatim:
   - 12:02:50 "Decision general-c2c-installer-addon-where-loaded-1206: a — Only windows CoAgent opens" (as your brief assumed: nothing changes).
   - 12:03:04 "Decision general-c2c-installer-pc-permission-prompts-1206: a — Ask as normal" (as your brief assumed: nothing changes).
   - 12:03:00 "Decision general-c2c-installer-first-test-pairing-1206: a — Wait for the short code". Your brief ASSUMED b here (its "Card 1 (b assumed)" paragraph). He chose a: his first test links the machines by typing the short code.
2. What that changes in THIS lane, and what it does not:
   - The daemon cannot pair by a short code today, and this lane does not touch the daemon. The wire names for it will come from a later lane (PAIR-CODE), which starts after the daemon lane lands. So RULING 4 stands as written: the client's command list gains NO new name here (it holds the six of RULING 4 plus `verify_start` and `verify_confirm` from the coordinator's point 8, and still no `send`).
   - Screen 6's frame changes: its FIRST and main element is the short-code frame: on the Mac a large read-only field headed "Code to type on the other machine" and on the PC an entry field headed "Type the code shown on the other machine", each DISABLED in this lane with the one placeholder line "Arrives with lane PAIR-CODE". No request is sent from either field.
   - The long-line Copy box and paste box of RULING 9 stay, moved under a closed disclosure headed "Today's long line (until the short code lands)". They stay wired as RULING 9 says, because they are the only pairing that exists to exercise the frame and the three-word check. A later lane removes or hides them; say in STATUS the files and lines where they live so that is one list.
   - Add one source test (your `as_*` family) that fails if either short-code field is enabled or is wired to any request in this lane. Lay its red control against your own tree before you rely on it.
3. If screen 6 is already committed in the b shape, change it in a new commit; do not rewrite history. If this cannot be done inside your owned files, `STOP Q<n>`.
