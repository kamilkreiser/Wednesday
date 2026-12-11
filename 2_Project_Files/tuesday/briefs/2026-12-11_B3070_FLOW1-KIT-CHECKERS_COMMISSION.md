# CHECK COMMISSION B3070 (Tuesday s556, Fri 2026-12-11 evening): four KIT CHECKERS (KC) for the OXPd flow-1 kits, same shape as B3060 (Phase 0 pilot of design B3059). Write only your receipt and slots draft.

You are ONE of four in-session checkers. Your lane letter (A, B, C or D) is in the prompt that launched you. Each lane checks one kit; never touch another lane's files. Your receipt's last line uses B3070<lane> in place of B3060<lane>.

## Inputs (printed by Tuesday at commission time)
| Lane | KIT (abs path) | sha256 at commission | lines |
|---|---|---|---|
| A | /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-11_B3068A_SEAT-X477_oxpd-flow1-card-blob-codec.md | 23f815d8687790f9d5d1c494e196c6dd6fd0970b31eccd14f9bfcaf567916dbc | 75 |
| B | /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-11_B3068B_SEAT-X478_oxpd-flow1-card-pages.md | 24275b1d661791f5cf9b3d2df5c06335f6dc995e15288ec3c227715fe82f52fa | 73 |
| C | /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-11_B3069A_SEAT-X479_oxpd-flow1-card-trigger-handler.md | 0f22117b81ba6f2c89fb5a278576fdbfdbccd1e0126d21710fd6cce2be5fd115 | 66 |
| D | /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-11_B3069B_SEAT-X480_oxpd-flow1-device-registration.md | 0d6e95163b93d68062719303e8766c6342c04fba35b6c98f0cdc5d5a0d98a062 | 64 |
- DRAFTER REPORT: same folder, `2026-12-11_B3068_DRAFTER-REPORT.md` (lanes A, B) or `2026-12-11_B3069_DRAFTER-REPORT.md` (lanes C, D); the drafter's measurements: the kit path + `.measured`.
- BASE: `111a61569bf4e4625b97947ef26a22d304795754` (OXPd_2 main, read by Tuesday with `gh api -X GET repos/datasecau/OXPd_2/commits/main` at commission time). DRAFTING BASE: whatever the kit names; if it differs from BASE, item K16 applies.
- PROJECT `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2` (READ ONLY; git read verbs only: show, log, diff, ls-tree, cat-file, rev-parse; `git --no-optional-locks status`). GH: `GH_CONFIG_DIR='/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/4_Credentials/.gh-config' gh api -X GET ...` only.
- THE PARTITION (K15a) is against the other three flow-1 kits in the table AND the live or queued lanes: X468 (kit B3057A), X470 (B3057C), X474 (B3065A), X469 (B3057B), X471 (B3057D), PH X455 (B3035A), all under the same briefs folder: list each file path any of them OWNS that yours also owns; NO overlap is expected for these four kits. Report every overlap; do not resolve it (ownership is Tuesday's ruling).
- RECEIPT: `<kit path without .md>.CHECK-RECEIPT.md`; SLOTS DRAFT: `<kit path without .md>.slots.draft.json` (only if the kit has stamp slots).

## Read whole first
1. `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-11_B3059_DELEGATED-CHECKS-DESIGN.md` sections 1a, 2 and 4a (the item list K1-K21, the receipt format 2c, STOP list 2d).
2. `/Volumes/Datasec_DEV/TUESDAY/0_Brain/learnings/2026-11-18_the-kit-stamp-checklist.md` (the 16 items).
3. `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/DRAFTER_RULES.md`.
4. Your kit (Read tool, whole) and its drafter report.

## Phase 0 note (the scripts in design section 3 do NOT exist yet)
`stamp_gate.sh`, `kit_census.py`, `partition_check.py`, `state_words.py`, `base_blobs_check.py` were partly built by seats X473 and X476 today but are NOT audited or adopted: do not rely on them. For K6a, K15a, K16a, K18: write a small program in your own scratchpad (never in the TUESDAY tree or the project), run it, paste the program's command line and its printed output into the row, with a planted control that FIRED. Existing tools you may run: `python3 -I /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/stamp_check.py` and `stamp_paths_check.py` (read each header first for its arguments; record the sha256 of each tool you run in TOOLS). K6c (measured red set) needs a build: you do NOT run builds; mark it NOT-RUN "K6c needs MC, Phase 0" unless the kit's own predictions are all marked PREDICTED.

## Do
1. Print `date`, the kit's sha256 and `wc -l`; if the sha differs from the table: STOPPED.
2. Every K-item K1-K21 (minus K2c, K17, K22, K23: those are Tuesday's) as one receipt row: instrument (exact command), rc, printed lines verbatim, control that fired, verdict. A row without an instrument is NOT-RUN. Zero or empty needs a control that fired.
3. List every QUESTION-with-default from the drafter report verbatim under PROPOSALS (you never answer them), plus any exemption or correction you propose, each with its source `file:line` printed.
4. Re-read BASE (gh GET) and the kit sha at the end. Moved: STOPPED.
5. Write the receipt in design 2c format. Last line exactly: `CHECK B3070<lane>: PASS` | `CHECK B3070<lane>: FAIL <items>` | `CHECK B3070<lane>: STOPPED <reason>`.

## Never
Edit the kit or its report; answer a Question; stamp; launch; merge; push; fetch; post, mail or tap; type a clock (paste `date` output); `cd`; open 4_Credentials/ or 3_Access_Keys/ (GH_CONFIG_DIR is passed as an env var only); GET a hosted, demo or production host; write "Tuesday read" or "Tuesday checked" anywhere.

## STOP (write STOPPED and end)
1 an instrument did not run; 2 kit sha changed; 3 a tool's sha differs from the tracked tool; 4 a finding needs a ruling (scope, security acceptance, a Q with no default, any signature class: write it as a PROPOSAL and continue if it can wait for Tuesday; STOP only if the rest of the check depends on it); 5 a write outside your two files and your scratchpad would be needed; 6 BASE moved; 7 your own context at 70%.

## Reply
Under 60 words: the CHECK line, PASS/FAIL/NOT-RUN counts, the number of proposals, the overlap file list.
