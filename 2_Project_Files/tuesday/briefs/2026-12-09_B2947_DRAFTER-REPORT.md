STARTABLE: YES

# DRAFTER REPORT B2947: kit B2947A, seat X412 (OXPd_2 documents: 02 pointers, 05 PDF, OXPD2-55 attach, BACKLOG 452/453)

Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-09_B2947A_SEAT-X412_oxpd-docs-02-pointers-05-render.md` (10208 B, 65 lines; sidecar `.measured`, 7 claims, `stamp_check.py <kit>` rc 0, READ-LIST resolves, 0 UNRESOLVED). Drafting window 20:50-20:59 AEDT 2026-12-09 (`date`).

## BLUF
- One seat, documents only. 02 gets five in-place additions (366 inside row C3's last cell; 502 in the mermaid note with no backtick or `;`; 881, 1466, 1474 as prefix-kept appends) plus one closing entry (1542 empty, 1543); 05 gets line 259's note moved inside the WP0.4 cell plus a closing line (315 empty, 316); 02 Word+PDF re-rendered by X410's recipe and attached to OXPD2-55 with one comment; 05 PDF re-printed by X256's `pdf05_x256.py`; BACKLOG 452 and 453 ticked with a Closed line each, after the Jira read-back (ids filled by program).
- All frozen texts were built by program from the kit's own TEXTS block onto copies of the live files in scratch: they produce exactly the kit's line counts and changed-line sets, and they pass the kit's Step 4 pandoc checks.
- Model: Opus (the commission's choice, Tuesday's; project `CLAUDE.md` line 7, C-56, says newest Opus). Id `claude-opus-5-5` (`models_latest.json` levels.opus).

## Launch line (for Tuesday, after the stamp; the R445 form)
`bash /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/launch_when_cool.sh Datasec/OXPd2-X412 "CLAUDE_CONFIG_DIR=/Volumes/Datasec_DEV/TUESDAY/4_Credentials/.claude BRIEF_SEAT_LEVEL=opus bash '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/brief_seat.sh' '/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2' '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-09_B2947A_SEAT-X412_oxpd-docs-02-pointers-05-render.md'"`

## Facts re-measured (instrument; control)
- Main: `gh api -X GET repos/datasecau/OXPd_2/commits/main --jq .sha` at 20:50:42 = `3ab03792a5910d6c2497f4a7fd18379ebf4e8b90`; tree recursive 1186 blobs, truncated False (equals X410's census).
- GET raw at 3ab03792, `sed -n`: `ServerHost.cs:202` `app.MapPost(Oxpd1AgentRoute.Path, Oxpd1AgentRoute.HandleAsync);`, `:203` `app.MapPost(Oxpd1ActionRoute.Path, ...)`; `Oxpd1/AgentRoute.cs:26` `internal const string Path = "/oxpd1/agents/authentication";`; `Oxpd1CheckedAccessoriesEndpoint.cs:90` `public sealed class Oxpd1CheckedAccessoriesEndpoint`. Path census of the tree: `corewcf` 0 in `src/` (positive control `Agents/` 22 paths).
- Live sha256 (shasum 20:50:17): 02 md `fe98e3c876411a8ee0922ec082f47d1a34c240cbcb0cd1acc3199439656cc814`, docx `7051fc60c8831eb0e446253dac62f88fe05594ffd3adf1a0c730e3ed17056128`, pdf `a78f5ecbf47cefb7b35d9144ca6c3d1e08c6db15a5b894f66be47e2753e23ef1`; 05 md `097ef879e124853feb5db55ee83cbe29e40f946c6352c61ee2def9a04379b8aa`, pdf `e36e94a4c2ed0a14988770d4f789064026cb6d8b66244ff8dcfc477cee095d26`; BACKLOG `0224471a10008d51544113e95f866ea7ded82bf519e1cc2d1669f651d6833e50` (3625 lines). All equal R445's STATUS "after"/"unchanged" values.
- 02: `wc -l` 1541; LF-ended; 1605 non-ASCII bytes already (so the seat must encode added bytes only). `awk NR==n`: 366 ends ` Server |` (7 cells: awk -F'|' NF 9); 493 ```` ```mermaid ````, 502 `Note over D,S: ...`; 1529 `### 12.6 ...`; 1541 `**Correction of 2026-12-09 ...`. pdfinfo 141 pages.
- 05: 314 lines; :259 holds ` | **Superseded 2026-12-09 (C-85):**` once (python count). pdfinfo 19 pages. `pdftotext | grep -o -i -c 'Superseded2026-12-09'` (spaces stripped) 0; control `Detailsoftheupdateof2026-12-05` 1.
- pandoc on the LIVE 05 (`-f markdown-smart`): WP0.4 row holds no note, `contracts/oxpd1/inputs.sha256` 0 (whitespace-normalised) = the note is dropped today. On the prototype: row 2 td, note inside, count 1.
- Prototype 02 from the kit's TEXTS: 1543 lines, changed lines exactly [366, 502, 881, 1466, 1474], prefix True for the four appends; pandoc gfm: 34 tables, 497 rows (= live), C3 7 td holding `owed item 453`. `docx02.py` on it (scratch, rc 0): heading 68, para 130, list 355, table 34, table_rows 497, code 4 (X410's render: para 129, rest equal). 05 prototype: 316 lines.
- Texts scan (python): non-ASCII/control 0 in all 10 texts; `[XR]4\d\d|B2\d{3}` 0; underscore-aware names (Kam, Kamil, Kreiser, Tuesday, Wednesday, drafter, seat) 0; control `_by_Kam_` fires.
- BACKLOG prototype: 452 `- [ ]` at 3561, Discovered at 3568; 453 at 3569, Discovered at 3576; 454 at 3577. After the two inserts: CLOSED-452 at 3569, 453 header 3570, CLOSED-453 at 3578, 3627 lines.
- PRIOR WORK probes (`/usr/bin/grep -c -i -F`): 02 `owed item 452` 0, `owed item 453` 0, control `owed item 451` 2; 05 `Details of the second update` 0, control `Details of the update of 2026-12-09` 1. (`second update` alone is 1, at 05:177, an unrelated "second update route"; hence the longer probe.)
- Absent (ls | grep -c -i): `.tools` b2947/x412 0; Briefs b2947/x412 0; Design `pre-1209c` / `05_readiness-to-build.pre-1209b` 0.
- Tool sha256 (for S6): docx02.py `3dca2b4ef597129c3c7aa0ffe01bb81aa46cbcfc8faa418174230ac42f1a9cdf`; style_r379.html `22aac034f84aa50dba4aefe83d6e3f8fd2a7d5505f0ac30345de931190f6c8e8`; render_x410.py `4698e119377ff5d150f6c1d579a3be6e5324e978f88bb3fa4c96201b1f756ee0`; pdf05_x256.py `96b2e5e430e2af46b9942d8289b988c3c5dbf32a7a0ab09b88f6f74d06efb39a`; style05_x256.html `c25c984189572b5c0fe94d1acde50523ac68745360449893c5ccd7c721ad292b`; HPFormaDJROffice-Regular.ttf `70003708676c0777eeecf0a9e58026e3f716d65684093d1467576a508a507984`; -Bold.ttf `d4a9a8514d2505c2554d3e669d4de18ec2f4f66ad20f9e5ac4c3ffeaeeed908f` (both = X263 STATUS rows 5, 6); r445_jira.py `0ce903005ceac7d3b1f3f5e5404d19152ee60d495f27df7536859c0d8bc09f8d` (= R445 STATUS).
- Panes (`tmux list-panes -a`, 20:52): %0 Tuesday; %2078 "B2944A M577 inactivity-180" (X411); %2072 "OXPd_2 panel timeouts build seat" (X402); rest plain shells. No documents or records pane.

## Step inputs (each made earlier or present at BASE)
| Step | Inputs | From |
|---|---|---|
| 1 | 8 tools, 5 Design files, BACKLOG | BASE (shas above) |
| 2 | main by GET, `before/` | BASE, Step 1 |
| 3 | `before/` 02 and 05, THE TEXTS | Step 1, kit |
| 4 | `work/` files, `before/`, `facts/` | Steps 1-3 |
| 5 | `work/` 02, docx02.py, style_r379.html, render_x412.py; `work/05/` md, style05, TTFs, pdf05_x256.py | Steps 1, 3 |
| 6 | `render/`, `work/`, `before/` | Steps 1, 3, 5 |
| 7 | live 02 docx/pdf (sizes, shas), r445_jira.py | Steps 1, 6 |
| 8 | attachment and comment ids, `before/` BACKLOG | Steps 1, 7 |

## D-decisions
- D1 Row C3 (453): a dated note inside the last cell, old words kept (the documents' supersede convention and the commission's table rule), not a rewrite in place; Q1 lets Tuesday choose (b).
- D2 Line 502 is a mermaid `Note` line: its pointer has no backtick and no `;` (a mermaid statement separator); rendered as code text by pandoc gfm.
- D3 One closing change-log entry at 02:1543 and one closing line at 05:316 (appends only, so every `02:n` citation and every 05 line stays put). 05:314's old sentence ("may drop it ... not re-rendered") is kept as history; 316 supersedes it.
- D4 Pre-copies named `02_architecture.pre-1209c.*` (pre-1209 and pre-1209b exist) and `05_readiness-to-build.pre-1209b.*` (pre-1209 exists).
- D5 Jira: R445's fenced script reused with 2 uploads + 1 comment only, no creates; BACKLOG written after the read-back so the Closed lines carry real ids (R445's DEVIATIONS 1 order, made the kit's order).
- D6 05's PDF is not attached to Jira (the 2026-11-24 rule names 02 and 03); Q3.
- D7 The kit is 10208 B (just under 10 KiB); X410's partition sentence, frozen texts and checks were kept over prose.

## Q-questions for Tuesday (defaults)
- Q-A Q1 (C3 note vs rewrite): default (a).
- Q-B Q2 (main moves before Step 6): default (a).
- Q-C Q3 (05 PDF to Jira): default (a) no.
- Q-D L366 says the authentication and action agent routes are "wired into the host" (ServerHost.cs:202-203) and does not name CoreWCF beyond quoting the row; tree has 0 `corewcf` paths, but CoreWCF package references in csproj/lock files were NOT read. Default: wording stands (it claims nothing about CoreWCF).

## UNMEASURED
- OXPD2-55's current attachment/comment state: RELAYED from R445 STATUS (24+4 attachments; comment 41802). The drafter did not run any Jira request (that needs the project `.env`, which this drafter does not open); the seat's `check` measures it.
- PDF rendering of either document (Chrome) and the Jira script: not run by the drafter. The docx and pandoc checks WERE run on prototypes (scratch).
- Whether `x412_jira.py`'s adapted selftest covers the same cases as R445's 13: the seat prints its count.
- Visual layout of the long note inside C3's last ("Runs where") cell in Word/PDF.

## Outside-the-fences disclosure
- Wrote only the kit, its `.measured` sidecar (by `stamp_check.py --init`, then filled) and this report. Scratch files under `/private/tmp/claude-501/s/298584148433/scratchpad/` (GET copies, prototypes, pandoc HTML, a prototype docx).
- Ran project tool `docx02.py` and `pandoc` on scratch copies (read-only of project files; no lock held, no build, light load). GitHub: GET only under the project's `GH_CONFIG_DIR`.
- One Bash output was persisted by the harness under `TUESDAY/4_Credentials/.claude/.../tool-results/`; I did not open it (re-read the source instead). No file under `4_Credentials` or `3_Access_Keys` was opened; no card store, scoreboard, ledger, WEDNESDAY/FRIDAY tree read.

DRAFTER B2947: DONE
