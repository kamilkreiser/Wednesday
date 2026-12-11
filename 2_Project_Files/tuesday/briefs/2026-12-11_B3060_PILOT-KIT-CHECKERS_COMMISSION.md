# CHECK COMMISSION B3060 (Tuesday s554, Fri 2026-12-11 evening): four KIT CHECKERS (KC), Phase 0 PILOT of design B3059. Write only your receipt and slots draft.

You are ONE of four in-session checkers. Your lane letter (A, B, C or D) is in the prompt that launched you. Each lane checks one kit; never touch another lane's files.

## Inputs (printed by Tuesday at commission time)
| Lane | KIT (abs path) | sha256 at commission | lines |
|---|---|---|---|
| A | /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-11_B3057A_SEAT-X468_oxpd-up-registration.md | 160e3b00272a3ccc706c3af675127f75b76d884c1a76776834c08c16485590d0 | 56 |
| B | /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-11_B3057B_SEAT-X469_oxpd-up-cloud-held-jobs.md | e8891638711a88e7fbc58548607b8fc25677ed512b830c675a877e25d6c087c4 | 74 |
| C | /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-11_B3057C_SEAT-X470_oxpd-up-pull-at-sign-in.md | 74a167e4ec522a7ec4df9a97ab2e70d07d5658abccb9f0d97535f2dbe1ab8d78 | 61 |
| D | /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-11_B3057D_SEAT-X471_oxpd-up-direct-release.md | 748e824f73c584242900297d691e2c4cd8395b3f3015a9c1ad2a9905ca913c4e | 65 |
- DRAFTER REPORT: same folder, `2026-12-11_B3057<lane>_DRAFTER-REPORT.md`; the drafter's measurements: the kit path + `.measured`.
- BASE: `111a61569bf4e4625b97947ef26a22d304795754` (OXPd_2 main, read by Tuesday with `gh api -X GET repos/datasecau/OXPd_2/commits/main` at commission time). DRAFTING BASE: whatever the kit names; if it differs from BASE, item K16 applies.
- PROJECT `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2` (READ ONLY; git read verbs only: show, log, diff, ls-tree, cat-file, rev-parse; `git --no-optional-locks status`). GH: `GH_CONFIG_DIR='/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/4_Credentials/.gh-config' gh api -X GET ...` only.
- THE OTHER THREE KITS ARE THE LIVE LANES for the partition check (K15a): list each file path the other kits OWN that yours also owns (a shared-file list is EXPECTED: ServerHost.cs, PanelRoutes.cs, UniversalPrintRoutes.cs, the .csproj/.slnx). Report every overlap; do not resolve it (ownership is Tuesday's ruling).
- RECEIPT: `<kit path without .md>.CHECK-RECEIPT.md`; SLOTS DRAFT: `<kit path without .md>.slots.draft.json` (only if the kit has stamp slots).

## Read whole first
1. `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-11_B3059_DELEGATED-CHECKS-DESIGN.md` sections 1a, 2 and 4a (the item list K1-K21, the receipt format 2c, STOP list 2d).
2. `/Volumes/Datasec_DEV/TUESDAY/0_Brain/learnings/2026-11-18_the-kit-stamp-checklist.md` (the 16 items).
3. `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/DRAFTER_RULES.md`.
4. Your kit (Read tool, whole) and its drafter report.

## Phase 0 note (the scripts in design section 3 do NOT exist yet)
`stamp_gate.sh`, `kit_census.py`, `partition_check.py`, `state_words.py`, `base_blobs_check.py` are not built. For K6a, K15a, K16a, K18: write a small program in your own scratchpad (never in the TUESDAY tree or the project), run it, paste the program's command line and its printed output into the row, with a planted control that FIRED. Existing tools you may run: `python3 -I /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/stamp_check.py` and `stamp_paths_check.py` (read each header first for its arguments; record the sha256 of each tool you run in TOOLS). K6c (measured red set) needs a build: you do NOT run builds; mark it NOT-RUN "K6c needs MC, Phase 0" unless the kit's own predictions are all marked PREDICTED.

## Do
1. Print `date`, the kit's sha256 and `wc -l`; if the sha differs from the table: STOPPED.
2. Every K-item K1-K21 (minus K2c, K17, K22, K23: those are Tuesday's) as one receipt row: instrument (exact command), rc, printed lines verbatim, control that fired, verdict. A row without an instrument is NOT-RUN. Zero or empty needs a control that fired.
3. List every QUESTION-with-default from the drafter report verbatim under PROPOSALS (you never answer them), plus any exemption or correction you propose, each with its source `file:line` printed.
4. Re-read BASE (gh GET) and the kit sha at the end. Moved: STOPPED.
5. Write the receipt in design 2c format. Last line exactly: `CHECK B3060<lane>: PASS` | `CHECK B3060<lane>: FAIL <items>` | `CHECK B3060<lane>: STOPPED <reason>`.

## Never
Edit the kit or its report; answer a Question; stamp; launch; merge; push; fetch; post, mail or tap; type a clock (paste `date` output); `cd`; open 4_Credentials/ or 3_Access_Keys/ (GH_CONFIG_DIR is passed as an env var only); GET a hosted, demo or production host; write "Tuesday read" or "Tuesday checked" anywhere.

## STOP (write STOPPED and end)
1 an instrument did not run; 2 kit sha changed; 3 a tool's sha differs from the tracked tool; 4 a finding needs a ruling (scope, security acceptance, a Q with no default, any signature class: write it as a PROPOSAL and continue if it can wait for Tuesday; STOP only if the rest of the check depends on it); 5 a write outside your two files and your scratchpad would be needed; 6 BASE moved; 7 your own context at 70%.

## Reply
Under 60 words: the CHECK line, PASS/FAIL/NOT-RUN counts, the number of proposals, the overlap file list.
