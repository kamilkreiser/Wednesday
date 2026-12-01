STARTABLE: YES

# B2438 drafter report: seat X187, OXPd lane OL4 (OXPD2-68, the Embedded Design System v1.0 and its prototype)

Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-02_B2438_SEAT-X187_oxpd2-68-embedded-design-system.md` (169 lines, ASCII only). Its sidecar `....md.measured` holds 71 claims, all 71 measured, and `stamp_check.py` exits 0. Clocks by `date`: first `Wed  2 Dec 2026 10:27:48 AEDT`, last check `10:39:07 AEDT`. Scratch: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s359/d2438/`.

## BLUF
- **Startable once stamped** with PLACE WRITE and JIRA WRITE. One Opus seat, about 2 to 3 hours.
- The seat builds ONE new folder, `1_Project_Definition/Embedded_Design_System_v1/`. It sits beside `Design/`, not inside it, so it never meets lane OL5's paths (`Design/02_*`, `03_*`, `Registers/**`). The folder does not exist: the count is 0, and the control (`Design`) reads 1.
- The folder holds:
  - the design system document: 14 fixed sections, every token and size tied to its DS/PF item and FB line;
  - the prototype: 10 pages, ES5;
  - three check programs I wrote and tested, which the seat copies and never edits;
  - the evidence files;
  - ONE PDF of the document and the prototype;
  - `FOR-KAM.md`.
- One frozen BLUF comment goes on OXPD2-68, posted only after the checks pass. No status move, no history, C-entry or BACKLOG line.
- The output is a PROPOSAL for approval point B (C-143 answer 9), and the kit says so throughout. Nothing goes into the repository.
- **Design facts found:**
  - Action-blue text on the Selected colour is 4.47:1, below 4.5.
  - Selected against Surface is 1.13 and against Canvas 1.03. So a selection needs a second signal besides colour.
  - The kit forbids changing any colour value (answer 4). The seat restricts how the colours are used instead, and lists this as an open point for Kam (Q6).
- **Measured against the v1 mocks:** my limits checker over the 52 v1 mocks reports 1302 hits. 156 are ALPHA, all `transparent`. 1146 are inline style. SVG, gradient, ES5, modern-CSS and budget hits are 0. So the checker fires on real material, and the prototype must drop `transparent`.

## Facts re-measured (instrument; control)
- **Card:** `decision_queue.sh show <exact id>` into scratch, read with an id filter. Ruled, choice `c`, `ruled_ts` 2026-12-02T10:03:20. The show print holds **no note line**: `reviewed with positive` reads 0. So Kam's note is RELAYED from the commission, and the kit marks it that way.
- **OXPD2-68 (GET):**
  - Backlog `10052`; labels `no-hardware`, `oxpd-feedback-v1-1`; unassigned.
  - 0 attachments, 0 links, 0 comments.
  - The Done-when literal reads 1.
  - Control: OXPD2-99999 returns 404.
- **SOURCES:** 10 rows hashed. Row 11 (CLARIFICATIONS) is print-only, because other passes append to it.
- **Answers 4, 9 and 15:** each reads 1 in CLARIFICATIONS (`grep -c -F`).
- **Checkers:**
  - On a sample: limits 0 hits, contrast 8 pairs and 0 fail.
  - `controls.py`: 22 planted, 22 fired.
  - On an id selector (`#add`): ERROR OFF-PALETTE fires. The kit therefore bans id selectors.
- **Chrome print:** headless Chrome 158 printed the sample: Skia/PDF m158, 1 page, label found by `pdftotext`.
- **J-68:** 1463 characters, 5 lines. The project scanner copy (sha `5e766b28...`) finds 0 problems on every line, and all controls fired.
- **Panes:** the only OXPd panes are `OXPd2-X181` and `OXPd2-X182`. `X187` is free in briefs, `.tools` and the panes.

## Chain inputs
| Step | Inputs |
|---|---|
| 0 | the stamped kit, SOURCES at BASE |
| 1 | the scanner copy (Step 0), a fake transport |
| 2 | SOURCES, Jira GET |
| 3 | the tools copied (rows 7-9), sources read at 2 |
| 4a | the Step-3 work folder, which passed every check |
| 4c | the placed folder's check results (`<<PAIRS>>`, `<<PAGES>>`) |
| 5 | all of the above |

## D-decisions
- D1: I wrote the checkers myself rather than leaving them to the seat. That way every limit has a measured control before launch.
- D2: the ES5 checker is stricter than ES5 (it also bans forEach, querySelector, JSON, flex, CSS variables and shadows) so the pages run on the oldest engine, AppleWebKit 534 (Q3).
- D3: one representative composition (v1 mock O1) per profile, because approval point B also approves a "representative mock" (Q4).
- D4: the profile sizes are 800x600 (RELAYED, measured on the M577), with Compact 480x272 and Large 1280x800, both UNMEASURED and labelled as such.

## Q-questions for Tuesday (defaults assumed in the kit)
- Q1: the folder name and location. Default: as written.
- Q2: the seat also writes its STATUS and kit copy under `Briefs/` and its working files under `.tools/b2438-x187/`, beyond "only its new folder". Default: yes.
- Q3 to Q7: stricter limits; the O1 composition; Jira comment only; contrast restrictions; no records writes. Defaults: as written.
- **Q8 (for R379's stamp):** R379's REFUSE 5 says "a design agent of lane OL4 ... if one appears: STOP". As worded, the X187 pane would stop R379, even though X187 writes nothing under `Design/` or `Registers/`. Default: Tuesday's R379 stamp NOTES says the X187 pane is not a bar.

## UNMEASURED
- The checkers have not been run on the seat's real prototype; that happens at Step 3. I ran them on my sample and on the v1 mocks.
- The Compact and Large panel sizes, the native bar height, and the 10 s script cap.
- Kam's note text, which I could not re-read in the store.
- How headless Chrome behaves in a seat pane.

## Outside-the-fences disclosure
- Jira: GETs only, for OXPD2-68, OXPD2-67, OXPD2-99999 and the 68 comments. I used a copy of the earlier drafter's `jget.py`, which reads the `.env` in-process by name; nothing was printed.
- One `decision_queue.sh show`, by exact id.
- One `tmux list-panes`, read-only.
- Name hits in the kit: the SOURCES path `2026-11-30_kam-oxpd-feedback/`, and the file name `FOR-KAM.md`. The commission named that file, and the scanner reads lines, not file names. The kit holds no card id.
- I wrote only the kit, its sidecar, this report and scratch files. Nothing was deleted.
