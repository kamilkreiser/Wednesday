# COMMISSION B3023 (Tuesday s541, Fri 2026-12-11): drafter for kit X452 = OXPd_2 Lane G, docs and registers (items 459, 476, 374). Read only, except for the output files.

You draft a kit. You do not run, stamp or launch it, and you write nothing in any project folder. Outputs:
- Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-11_B3023A_SEAT-X452_oxpd-lane-g-docs.md`. It is 5 to 10 KB and standalone. Its Stamp section has `____` slots in the template's labelled shape, and its last line is `READ-WHOLE-BY-TUESDAY: ____`.
- Its `.measured` sidecar: run `python3 /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/stamp_check.py --init <kit>`, fill it, and finish at rc 0.
- A report: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-11_B3023_DRAFTER-REPORT.md`. Its last line is `DRAFTER B3023: DONE` or `DRAFTER B3023: STOPPED <reason>`.

If the kit already exists, STOP and write only the report. Write the report within your first few minutes, then append one progress line after each phase. If 20 minutes pass with no new line, Tuesday treats you as stalled.

`<project>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2`; `<T>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs`.

## Where the lane comes from
The sweep `<T>/2026-12-10_B3010_OXPD-LANE-SWEEP.md`, row 9: "Lane G Docs and registers. Items [459,476,374]. Dirs: 1_Project_Definition/Design/02_architecture.md, Mailflow/README.md. Slot: none." The sweep is dated 2026-12-10. Re-read each item at source: its BACKLOG.md entry on main, by `gh api -X GET` or a read-only git verb. Quote the scope sentence of each item. Item text that is already met on main gets dropped, with its evidence in the report. Resolve "Mailflow/README.md" to the real path on main (the sweep shortened it).

## Templates (read whole)
1. The last documents kit, X410: `<T>/2026-12-09_B2940A_SEAT-X410_*.md` (use ls to find it), its `.measured`, and its drafter report. Follow its shape: frozen OLD and NEW texts, the blob sha by round trip, the re-render rule for 02 (Word and PDF, if the template does that), and the push rule.
2. The gate verdict on X409+X410: `<T>/2026-12-09_B2942_verify/VERDICT-X409-X410.md`. Its two Minors went to records R445 (02:502/881/1466/1474 corrected only by 02:1541, and 02:366 row C3). Check on main whether R445 fixed them. If it did not, and they are in 02, name them in the report as candidates. Do not add them to the kit unless an item's own text covers them.

Main is `3eba0c4c7dbc17771b6566f575e94d888d457dd9` (PR 294; read by Tuesday s540). Re-measure main by `gh api -X GET`, with `GH_CONFIG_DIR='<project>/4_Credentials/.gh-config'` passed by path, and print it.

## Partition (state it in the kit, from both sides)
OWNED PATHS: only `M` of 02_architecture.md (plus its rendered Word and PDF, if the template re-renders) and the Mailflow README. Any other path is a STOP.
Running beside Lane G:
- X451 (Lane A fix round: Agents Action/Security source and tests).
- The X450 drafter, later its seat (Panel READMEs and PlaybookStyleTests.cs).
- X449 (Lane S: Server panel routes), if it is launched.
- Records seat R454, the only writer of BACKLOG.md.
Lane G never edits BACKLOG.md. Ticks for its items go to records.

## Rules for the kit (mine, from the ledger)
- Every frozen sentence that says what the code does gets its source lines printed in the report, re-read at main.
- Frozen texts are tested at drafting. Run `words.py --control` on every frozen subject, message and doc line, and run the seat-id regex `(?<![A-Za-z])X4[0-9]{2}(?![0-9])` (0 hits, with the control firing). Print both in the report.
- A docs lane has no heavy slot and no build. If an item needs code or a test, drop that part and name it in the report.

## Rules
- Model: Opus.
- Never open files in `4_Credentials/` or `3_Access_Keys/`. Passing GH_CONFIG_DIR by path is fine.
- Never `cd`. Never type a clock: print `date`.
- Use read-only git verbs on project clones. A scratch clone in your own scratchpad may use write verbs.
- Keep the kit's read list at 60 KB or less by `wc -c`, and print the figure in the report.
- Put questions for Tuesday in the report, each with a default.
- Reply in under 60 words.
