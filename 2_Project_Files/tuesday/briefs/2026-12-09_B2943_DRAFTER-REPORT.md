# DRAFTER REPORT B2943 (kit B2943A, seat R445, OXPd_2 records), 2026-12-09 ~20:55 AEDT

Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-09_B2943A_SEAT-R445_oxpd-records-x409-x410-and-owed.md` (10188 bytes, sha256 55535d8831967a9423816c33615bfccef6be5b73fc8e1126f3adeb64f4ffb82e; 8 Stamp slots S1-S8, ASCII only). Read-only drafting: GET only, no project write, no Jira.

## Measured at source (also in the kit)
- Main 3ab03792 by GET, 0 open PRs. 02 md/docx/pdf = B2942 "after"; 03 docx/pdf = X409 "after".
- BACKLOG top item 451; 140 at :1070. Both items close only on the rewrite AND the attach to OXPD2-55, so the kit ticks them only after the attach reads back (Q-1 a).
- CLARIFICATIONS last C-377. **Kam's 15:01:12 firmware words are already C-356 (:4246): not refiled.** 20:02:57 goes in as C-378, verbatim, with the board's **two spaces** after "passkeys)." (the output of kam_rulings_today.sh shows one: it collapses whitespace; the raw kam_msgs.sh line has two). The kit has the seat byte-compare against kam_msgs.sh. The parked passkey route is C-86 (:1148); the card id is kept out of the record.
- 05: "1.8.4.1" on 138/139/140/259 (count 4); judged stale (the 1.9 package is in hand, C-85; contracts re-pinned, contracts/oxpd1/README :5-14). Correction by appended passages + a .pre-1209 copy; **05's PDF is not re-rendered** (Q-3, OWED).
- B2934 F1-F3 (VERDICT-X404 :14-16) and the read-back circle (prep B2935 :46, W5/W6) carried as items (c)-(f), one ticket each.
- B2942 F1/F2 are items (a)/(b), **with no ticket by default** (Q-2: R444 filed gate findings as lines only; alternative b = ticket each).
- OXPD2-55 attach precedent: `.tools/b2708a-r428/b2708a.py` (sha256 258e0124...1604) holds the upload + comment path; the kit has the seat model its lane script on it (credentials by name, in-process).

## Judgment calls for Tuesday
1. No pinned tool (the R444 template had one): the seat builds and proves its own writes. Heavier for the seat; say so at the stamp if a tool is wanted.
2. No history.md entry (the commission names no history write); add it at the stamp if wanted.
3. Kit is 10.2 KB, just over the "6 to 10 KB" if KB is read as 1000 bytes.
4. Running kam_rulings_today.sh (per the commission) moved the read marker kam_read_unset (WED_AGENT unset), not Tuesday's.

DRAFTER B2943: DONE
