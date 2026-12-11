STARTABLE: YES once Tuesday fills S1 to S8, but read Q-1 first: as written (S6 = STAGE, the commission's holds) the seat builds and proves the two records files and does NOT land them. HPSM-POC records land only through git on the analysis repository.

# DRAFTER REPORT B3118: kit B3118A, seat R461, HPSM-POC records for layout lane A (X488)

Drafted from 02:28:29 to 02:42 AEDT 2026-12-12 (clocks from `date`).
- Kit: `2026-12-12_B3118A_SEAT-R461_hpsmpoc-records-layout-lane-a.md` (30351 B, 131 lines, ASCII only). The Stamp slots S1 to S8 and `READ-WHOLE-BY-TUESDAY: ____` are left empty.
- Sidecar: `.measured` (26 of 26 claims measured). `stamp_check.py <kit>` gives rc 0 in launch mode; the read list is 66846 B.
- The frozen blocks A1, A2 and A3 were assembled into the kit by python `os.replace` from the scratch files that were proved. Each is found once in the kit, byte for byte.

## BLUF
- **The records of record are NOT in the project root.** `<project>/1_Project_Definition/CLARIFICATIONS.md` in the root checkout is stale: 192 lines ending at C-30, on `main` at `76bb8ba4`. That checkout also holds someone's uncommitted edits to `BACKLOG.md` and `history.md`.
  - The live records are on `datasecau/HPSM-POC-analysis` main: `13d5ab45394274c3a34205d094dedda086a63038`, the merge of analysis PR 215 (records/b1723).
  - There, CLARIFICATIONS is 6578 lines and ends at `### C-393` (line 6569). The new entry is **C-394**.
- **The landing conflict (Q-1).** This project lands records with git verbs: a records branch in a clone, one commit, a push, an analysis PR, CodeQL checks, and a head-pinned merge. B1723's Steps 5 and 6 did exactly that.
  - Commission B3118 holds the seat to no git verb, no GitHub write and no PR.
  - So the kit's default (S6 STAGE) builds both files in `<lane>/work/` from raw GETs of records main and proves them. It leaves the landing to Tuesday.
  - S6 FF would grant B1723's route for exactly the two paths. That departs from the commission's holds, so it is Tuesday's word only.
- **Follow-ups are Jira in this project.** `CLAUDE.md` says "BACKLOG.md | Pointer to Jira". BACKLOG's own follow-up sections stop at 2026-11-09 (B1374), and later records filed Jira tickets. The seat writes no Jira, so A3 is a FOR TUESDAY draft.

## Item 1: CLARIFICATIONS C-394 (A1), confirmed at source
- **Kam's request, verbatim.** `kam_msgs.sh 60` (rc 0) printed line 91 `2026-12-11T15:24:49.686000+11:00 | [live] view=tuesday | chars=400 | att=1`. Its text (line 93) is 400 characters and is quoted whole in A1, with its double spaces.
  - `kam_rulings_today.sh 2026-12-11` (rc 0) line 12 shows the same text at `15:24`. That tool collapses runs of spaces, so A1 uses the msgs form.
- **AD-06 lives in the code repository, not in CLARIFICATIONS.** It is `README.md` line 172, byte-equal at code main `3422c69b` and at the branch head `a8839552`. Printed: `| AD-06 | Next.js 16 App Router, TypeScript, Tailwind 4, ESLint; no build-time Google Fonts | Branding is open (QA-027); builds without an external font fetch |`. CLARIFICATIONS at records main holds 0 lines with `AD-06`.
- **What is superseded.** AD-06's letter is NOT contradicted by X488: self-hosting through `next/font/local` is neither a Google font nor an external fetch. What the change does supersede is the reading this project gave AD-06:
  - `brand.css:22` at main: "System font stack: no web-font download (AD-06)."
  - `design-system.md:13` at records main: the same words.
  - The branch's own `brand.css:25` calls it "supersedes AD-06's system-stack-only rule".
  - A1 therefore supersedes only the system-font-stack-only reading for the web. It says the rest of AD-06 stands: the stack, "no build-time Google Fonts", "builds without an external font fetch", and "Branding is open (QA-027)", which the branch keeps open (`brand.css:3`).
- **Also in A1, each confirmed:**
  - Kam's font default of 2026-12-04, from `kam_rulings_today.sh 2026-12-04` line 6, in the two-space form of the reference README.
  - The plan card's tap: `decision_queue.sh show` gave `ruled_ts=2026-12-11T15:51:20.998579+11:00`, option a "Go on the drafter's defaults", and a summary holding "HP Forma fonts". The card id is not written.
  - The six font files: names, bytes and sha256 prefixes. Each git blob at `a8839552` equals the blob of the attached file, computed by python.
  - The name-table quotes.
  - Where it stands: on the branch only, 3 ahead and 0 behind, nothing merged or deployed.
- **The licence.** A1 says the licence is not settled. The UAT-only hold is the coordinating agent's call (Q-3): B3053A's Q1 a was Tuesday's, and the plan card names no licence or UAT. Whether the licence covers this use is the product owner's question.
- **Reader B's provenance Info is folded into A1,** as the reader suggests.

## Item 2: the runbook line (A2)
- **Which runbook.** By its project name it is the analysis repository's `SETUP_RUNBOOK.md` (15 lines, byte-equal to the root copy, sha256 `9a4501b905ba37c7`). A2 is row 12.
- **What the row records:**
  - What was used: the six attached files, byte-equal.
  - Where they live: `web/src/assets/fonts/`, served by `fonts.ts`.
  - The name table: "Licensed by TypeNetwork to HP."
  - No terms are recorded anywhere.
  - The hold is UAT only, as the coordinating agent's call.
  - The licence is the product owner's question, put to the licensee.
- **Font facts and their sources:**
  - X488 STATUS LIMITS (line 113).
  - The X467 STATUS (line 24, the sha256 first-12 values, equal to mine).
  - `0_Brain/reference/2026-12-04_hp-fonts/` (six files plus README).
- **The deploy steps.** They live in the code repository's `infra/README.md`. Case-blind `font|licen` matches 0 of its 255 lines (control: `deploy` matches 55). A line there is a README byte in the code repository, so this kit does not write it. A1's last bullet names it as owed.

## Item 3: follow-ups (A3 and the NOT FILED table)
- **A-1** (VERDICT-X488-A line 29) and **reader B's Info on the guard blind spots** (VERDICT-X488-B line 25) are merged into one Jira draft, A3: same file, same fix.
  - Confirmed at `a8839552`: `PageHeader.test.tsx:69` holds the "every" comment, `:72` holds the end-anchored regex, and `visual-round.spec.ts:356` holds the computed floor.
- **Prior-work search.** In CLARIFICATIONS, BACKLOG, SETUP_RUNBOOK and design-system.md at records main, `belowFloor` and `PageHeader.test` each matched 0 lines. Controls: `font` 14 and `HPSMPOC-510` 8 in CLARIFICATIONS.
  - **Jira was not searched** (commission: no Jira). A3 tells Tuesday to search for both symbols before filing.
- **Reader B's other Infos are not filed** (MU3's note, and no CI on the branch). The reasons are in the kit's NOT FILED table.

## Out of scope, named (not added)
- X488 FOR RECORDS c, d, e:
  - Person names on untouched lines (`DesignSystemScreen.tsx:2`, `contrast.ts:103`).
  - The launcher's `core.sshCommand` pointing at `/Volumes/Laptop-DEV/...`.
  - The Dependabot notice.
- X467's "this restructure (palette, 15 px body, panel radius, new primitives)" C-entry wish (X467 STATUS line 104). Only the AD-06 part was commissioned.
- Rewording `design-system.md:13`, the README row AD-06, and the `infra/README.md` deploy line. These are design or README bytes in their own repositories.
- A code-side `PROVENANCE.md` beside the font files.

## Q for Tuesday (each has a default in the kit)
- **Q-1:** STAGE (a, default), or FF by B1723's route (b, departs from B3118's holds).
- **Q-2:** A3 as a FOR TUESDAY Jira draft (a).
- **Q-3:** the UAT-only hold is written as the coordinating agent's call (a).
- **Q-4:** keep the 15:51:20 card sentence in A1 (a).
- **Model (S4).** The launch line carries `BRIEF_SEAT_LEVEL=opus`, after the project launcher's Opus 5.5. B1723, the last HPSM records kit, ran Sonnet under the model-routing row C7 for Jira text. There is no Jira text here; S4 decides.

## Measured
- **Simulated on scratch copies:** CLARIFICATIONS 6578 -> 6590 lines, `### C-394` at line 6580, prefix equal, +6658 B; SETUP_RUNBOOK 15 -> 16 lines, prefix equal, +979 B.
- **Probes:** 17 of 17 OK, and every double-quoted fragment of A1 and A2 is covered.
- **SCAN:** 0 hits on A1 and A2. All 18 fire controls fired, and the 6 quiet controls stayed quiet. Bytes are ASCII 32-126 and LF only.
- **State at drafting:** no HPSM pane; open PRs 0 in both repositories; `records/b3118*` refs 0.

## Outside the fences (disclosure)
- **What I wrote.** The kit and the sidecar (python `os.replace`; the sidecar skeleton came from `stamp_check.py --init`), this report (Write tool), and scratch files under my session scratchpad.
- **Reads only:**
  - `gh api -X GET` on both repositories, under the project's `GH_CONFIG_DIR`.
  - `git --no-optional-locks` read verbs (`rev-parse`, `diff`, `status`, `log`, `grep`) on the root checkout, the old `2_Project_Files` clone and `.tools/b1723/analysis`.
  - `kam_msgs.sh 60`, `kam_rulings_today.sh` for 2026-12-11 and 2026-12-04, and `decision_queue.sh show` on one card. Their outputs sit in my scratchpad only; none is copied whole into a project file.
- **Nothing else.** No write under `!CODING`, no Jira, no mail, no human message, no git write verb.

DRAFT B3118: DONE
