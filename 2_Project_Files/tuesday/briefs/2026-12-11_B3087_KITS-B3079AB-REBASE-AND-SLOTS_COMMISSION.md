# CHECK COMMISSION B3087 (Tuesday s560, Fri 2026-12-11 evening): RE-BASE check + slot drafts for kits B3079A (X479) and B3079B (X481). Write only your receipt and your slots draft.

You are ONE of two in-session checkers. Your lane letter (A or B) is in the prompt that launched you.

## Why
Both kits were drafted at main `49ed8c934ea5d5fbfaf7dcc4f2cdd104847a8445` and checked by B3083 (receipts `<kit stem>.CHECK-RECEIPT.md`: A FAIL K11 K13, B FAIL K6a K13). Tuesday s559 ruled all four in ROUND-2 of `2026-12-11_B3083_KITS-B3079AB-TUESDAY-RULINGS.md`. Since then main moved (read by Tuesday s560, `gh pr view 310` + `git ls-remote`, 20:25:50):
- PR 310 (lane X478, kit B3068B, Panel card sign-in pages) LANDED: main `87793291f8b93c7a98553217fe7b2fb6e1e56cc8` (one parent 49ed8c93), mergedAt 2026-12-11T09:25:46Z.
- Lane X477 (kit B3068A, branch `b3068a/x477-oxpd-flow1-card-blob-codec`, head `ceac460eac0b980b90dec9425381077573de41a8`, Identity files only) is READY and in its G1 gate; it may land while you work. Lane X480 (kit B3069B) is building. Re-read main at the end and say which main your measurements are at.
Your job: say whether your kit, stamped at the CURRENT main, is still true; and draft every Stamp slot value Tuesday will check and stamp.

## Inputs (read whole)
- Your kit (table below), its `.measured` sidecar, its `.CHECK-RECEIPT.md`, the drafter report `2026-12-11_B3079_DRAFTER-REPORT.md`.
- `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-11_B3083_KITS-B3079AB-TUESDAY-RULINGS.md` whole (it becomes S4).
- `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-11_B3070_FLOW1-KIT-CHECKERS_COMMISSION.md` for the tools, the Never list and the measuring methods (project path, gh config dir, tools folder).
- The slots format and wording model: `2026-12-11_B3068A_SEAT-X477_oxpd-flow1-card-blob-codec.slots.final.json` (same keys `(S1) STAMP` .. `(S8) SHARED FILES`, `READ-WHOLE`).

## Do
1. List the files PR 310 changed (`gh pr view 310 -R datasecau/OXPd_2 --json files`). For EVERY path, anchor or line number your kit cites (WHY, SPEC, CELLS, read list, PARTITION/STOP list, census, sidecar), say whether PR 310 touches it; for each touched one re-read it at the new main (`gh api -X GET repos/datasecau/OXPd_2/contents/<path>?ref=<main sha>`, decode) and print old vs new for every difference.
2. Grep the kit for state words a landing falsifies (`X478`, `X477`, `X480`, `B3068B`, `B3068A`, `B3069B`, `LIVE`, `live lane`, `in build`, `not landed`, `in flight`, `open PR`, `Open PRs 0`, `49ed8c93`) with `/usr/bin/grep -n -i`, positive control from the same kit. For each hit: still true, or the corrected Stamp wording. (Example: kit B's PARTITION lists F1-E X478 paths as live; X478 has LANDED.)
3. Partition: re-run the round's partition check of your kit's OWNED paths against (a) PR 310's landed file list, (b) X477's 4 files (`gh api -X GET repos/datasecau/OXPd_2/compare/<main>...ceac460eac0b980b90dec9425381077573de41a8`), (c) X480's kit owned list (`2026-12-11_B3069B_SEAT-X480_oxpd-flow1-device-registration.md`), (d) the other B3079 kit, (e) kit `2026-12-11_B3084A_SEAT-X484_oxpd-flow1-accessory-registration.md` and kit `2026-12-11_B3080A_SEAT-X482_oxpd-native-app-scaffold.md` (both drafted, NOT launched: report overlaps as future conflicts). Planted control must fire. This is S8.
4. Measure S2 BASE at the current main: main sha40 (`gh api -X GET repos/datasecau/OXPd_2/commits/main`, with `date` in the same command), the BASE blob (first 10 hex) of every file the kit's Step 0 names (`gh api .../contents/<path>?ref=<sha>` `.sha`), and the hosted values: read main's own PUSH run with the tools folder's `hosted3.py` exactly as B3070 describes (total both legs, skipped linux/windows, unit/floor, guard linux/windows, rules count). If main's push run is not complete, wait for it (poll every 60 s, up to 30 min, `gh api` check-runs on the main sha); still incomplete: write `NOT measured: push run incomplete at <time>`.
5. Measure S3 (`tmux list-panes -a` count, `sysctl -n vm.loadavg`, with `date`) and S6 (shasum -a 256 first 16 hex of clone.py, heavy.py, hosted3.py, words.py in the tools folder B3070 names).
6. S4: assemble, do not compose. It is: the B3083 rulings file's sections for your lane (the top correction, your lane's Q answers, your lane's ROUND-2 bullets, the time correction) VERBATIM, followed by each receipt fix the round-2 ruling adopts (A: P1, CT17, C2, C3; B: C2, C3) quoted VERBATIM from your lane's `.CHECK-RECEIPT.md`, each with its receipt line number. Then a line `Not fixed in this lane (named in Limits): <the receipt's P2 text>` for A only. Mark any place where the receipt's text and the ruling disagree as `CONFLICT:` for Tuesday; never resolve it yourself.
7. Leave `(S1) STAMP`, `(S5) MODEL-AND-LEVEL` and `(S7) HARD-STOP` as `TUESDAY` (Tuesday fills them). `READ-WHOLE` = `TUESDAY`.
8. Run `stamp_check.py` in launch mode on the kit as B3070 says (it will report unfilled slots: expected) and paste its claims line.
9. Write your slots draft to `<kit stem>.slots.draft.json` (use `cp -n` first if one exists, to `<kit stem>.slots.draft.r1.json`, and `cmp`).
10. Write the receipt `<kit stem>.REBASE-RECEIPT.md`: FOUND / TESTED (and what was NOT) / HOW (commands, controls), then STAMP CORRECTIONS listing every kit sentence the Stamp must correct (verbatim old line with line number, proposed Stamp wording).

## Never
Write in the OXPd_2 project folder, fetch, clone into it, or run a git write verb there; edit the kit; post to any board, mail or pane; measure production hosts; use `cd` in a Bash call. Read-only GitHub API only (export `GH_CONFIG_DIR='/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/4_Credentials/.gh-config'`). Never print a secret.

## STOP
If the move of main makes your kit's SPEC or a cell impossible as written (not a wording fix), last line `CHECK B3087<lane>: STOPPED <one line>` and explain in the receipt.

| Lane | KIT (abs path) |
|---|---|
| A | /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-11_B3079A_SEAT-X479_oxpd-flow1-card-trigger-handler.md |
| B | /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-11_B3079B_SEAT-X481_oxpd-flow1-card-report-callback.md |

Last line of the receipt exactly: `CHECK B3087<lane>: PASS` | `CHECK B3087<lane>: CORRECTIONS <n>` | `CHECK B3087<lane>: STOPPED <reason>`.
Your context at 70%: write what you have, last line `CHECK B3087<lane>: STOPPED context`.
