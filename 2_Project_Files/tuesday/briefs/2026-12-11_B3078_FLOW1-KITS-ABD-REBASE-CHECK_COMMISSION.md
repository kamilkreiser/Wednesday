# CHECK COMMISSION B3078 (Tuesday s558, Fri 2026-12-11 evening): RE-BASE check of flow-1 kits A, B, D after two landings on main. Write only your receipt and your slots draft.

You are ONE of three in-session checkers. Your lane letter (A, B or D) is in the prompt that launched you.

## Why
Round-2 checkers B3073 A, B, D all PASSED (receipts `<kit stem>.CHECK-RECEIPT.md`, last line `CHECK B3073<lane>: PASS`) at BASE `111a61569bf4e4625b97947ef26a22d304795754`. Since then main moved twice (read by Tuesday s558 with `gh api repos/datasecau/OXPd_2/commits/main` and `gh pr view`):
- PR 307 (lane X474, phone-badge core, kit B3065A) landed: main `d8c60f40fa2de345e4a5de79b7e876e16cafa69c` (one parent 111a6156).
- PR 308 (lane X468, kit B3057A, printer registration + device-token issuer) landed: main `68180453b686e2b0a86824c9d48f18fc5e913189` (one parent d8c60f40), merged 2026-12-11T08:34:33Z.
- PR 309 (lane X470, kit B3057C, head `063dcb8ae540ab43857e178eeeb0013f27c1d918`) is OPEN, not landed; it may land while you work. Re-read main at the end and say which main your measurements are at.
Your job: say whether your kit, stamped at the CURRENT main, is still true, and re-measure the slot values the old base fed.

## Inputs (read whole)
- Your kit (table below) and its `.measured` sidecar, your lane's round-2 receipt `<kit stem>.CHECK-RECEIPT.md`, your slots draft `<kit stem>.slots.draft.json`.
- `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-11_B3070_FLOW1-KIT-CHECKERS_COMMISSION.md` for the tools, the Never list and the measuring methods (same instruments; the project path, the gh config dir and the tools folder are named there).
- `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-11_B3072_FLOW1-TUESDAY-RULINGS.md`, your lane's section (it becomes S4).

## Do
1. List the files PR 307 and PR 308 changed (`gh pr view <n> -R datasecau/OXPd_2 --json files`). For EVERY path, anchor or line number your kit cites (SPEC, CELLS, read list, STOP list, census rules, sidecar lines), say whether a landed file touches it. For each touched one, re-read it at the new main (`gh api repos/datasecau/OXPd_2/contents/<path>?ref=<main sha>`, decode) and state whether the kit's cited line, count or text is still exact. Print old vs new for every difference.
2. Grep the kit for state words a landing falsifies (`X468`, `X474`, `B3057A`, `B3065A`, `in build`, `not landed`, `in flight`, `open PR`, `live lane`, `111a6156`) with `/usr/bin/grep -n -i`, positive control from the same kit. For each hit: still true, or the corrected wording the Stamp must carry.
3. Re-run the partition check of round 2 against the landed file lists AND PR 309's file list (planted control must fire).
4. Re-measure the S2 BASE and S3 PANES AND SLOT values the B3073 draft gave (same instruments, at the current main and now). Do not measure hosted totals unless B3070 told you how; else say NOT measured.
5. Run `stamp_check.py` in launch mode on the kit (as B3070 says) and paste its claims line.
6. Write your slots draft to `<kit stem>.slots.draft.json` after `cp -n` of the old one to `<kit stem>.slots.draft.r2.json` and `cmp` (that copy is your only extra write). Keep the B3073 draft's keys; update only values you re-measured, each saying "checker B3078<lane> measured ... at main <sha>".
7. Write the receipt `<kit stem>.REBASE-RECEIPT.md`: FOUND / TESTED (and what was NOT) / HOW (commands, controls), then a section STAMP CORRECTIONS listing every kit sentence the Stamp must correct (verbatim old line, proposed Stamp wording).

## Never
Write in the OXPd_2 project folder, fetch, clone into it, or run a git write verb there; edit the kit; post to any board, mail or pane; measure production hosts. Read-only GitHub API only. Never print a secret.

## STOP
If a landing makes your kit's SPEC or a cell impossible as written (not a wording fix), last line `CHECK B3078<lane>: STOPPED <one line>` and explain in the receipt.

| Lane | KIT (abs path) |
|---|---|
| A | /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-11_B3068A_SEAT-X477_oxpd-flow1-card-blob-codec.md |
| B | /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-11_B3068B_SEAT-X478_oxpd-flow1-card-pages.md |
| D | /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-11_B3069B_SEAT-X480_oxpd-flow1-device-registration.md |

Last line of the receipt exactly: `CHECK B3078<lane>: PASS` | `CHECK B3078<lane>: CORRECTIONS <n>` | `CHECK B3078<lane>: STOPPED <reason>`.
Your context at 70%: write what you have, last line `CHECK B3078<lane>: STOPPED context`.
