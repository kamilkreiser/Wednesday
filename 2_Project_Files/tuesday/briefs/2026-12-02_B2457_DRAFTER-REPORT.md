STARTABLE: YES (with the defaults of Q1 to Q10 below; Q1, Q2 and Q3 are the three Tuesday should read before stamping)

# DRAFTER REPORT B2457 (seat X190, OXPD2-67, the v2 panel screens)

Drafted 2026-12-02 14:14 to 14:31 AEDT (`date` prints in this session: first `Wed  2 Dec 2026 14:14:01 AEDT`, last `Wed  2 Dec 2026 14:30:30 AEDT`).
Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-02_B2457_SEAT-X190_oxpd2-67-v2-panel-screens.md` (252 lines, 77991 bytes, ASCII).
Sidecar: `...SEAT-X190_oxpd2-67-v2-panel-screens.md.measured` (123 claims, 123 measured; `stamp_check.py <kit>` exits 0 when run alone).
Scratch: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s362/d2457/`.
Unstamped copy: 8 slot lines ending `____` (`/usr/bin/grep -c -E '_{4}'` prints 8); no stamp slot written.

## BLUF
- OXPD2-67 asks for **screens only**: all 52 v1 ids revised for the P1 items, the shared anatomy, the 14 state variants and H3 without a frame. No build is in the ticket (it says "a design revision, not a platform version"; its last Done-when clause is his approval, which the kit does not claim). The kit commissions the screens and says where the rest waits (his answer 9; lane OL3 build tickets).
- The kit has the seat draw **268 panel pages**: Compact 480x272 holds 40 of the 52 ids (Mailflow M1-M9 out by FB:93; O2 no tile view; O11 and S6 "not on 4.3-inch panels"), the other three resolutions hold all 52; plus H3's four outcome pages and the 14 states at every resolution: 58 + 70 + 70 + 70. Output: HTML pages, one PNG per page, four contact sheets, **four real-size PDFs (one per resolution)**, a document, `FOR-KAM.md`, a page table, all in `Panel_Screens_v2/`.
- Two findings that change what the kit can ask: (1) `1_Project_Definition` is **not a git repository** (only `2_Project_Files` is), and X187 and X189 placed their folders with no commit and no branch, so "READY on a branch of the project repo" has nothing to hold the folder; the kit uses X189's READY form (manifest hash). (2) The M577-reference sizing Tuesday posted back cannot be applied as new pixel sizes without a token addendum; the kit keeps X187's pixel tokens, computes the M577-equivalent sizes by program and puts them in the open points (Q1).
- The commission's B2445 pointer is X181's code gate (five Info findings, none about screens). The screen findings are B2451 (X189) and B2443 (X187): all carried into the kit.
- New finding by the drafter: `ds.css` line 160 gives the type badge `.ty` 14 px with no Large override, so Large pages show 14 px text while X187's table gives Large metadata 16 px (8 nodes on X189's `r1280x800-o1.html`). The kit makes it a documented exception, not an edit.

## Facts re-measured with instruments (each carries its control)
| fact | instrument | printed | control |
|---|---|---|---|
| OXPD2-67 scope sentence, Done-when, status, labels, 0 comments, 0 attachments, 0 links | `jget.py` (my GET-only scratch reader, `.env` read in-process by name) GET `issue/OXPD2-67` and `/comment`, 14:19 | 200; `Backlog` 10052; `['no-hardware', 'oxpd-feedback-v1-1']`; comment total 0 | `issue/OXPD2-99999` -> 404 |
| OXPD2-68 comments | GET `issue/OXPD2-68/comment` | total 2: 41626 and 41632 | n/a |
| 52 ids, by app 7/12/6/5/9/4/9 | `screens_table.py` over INDEX.md and the matrix | `ids 52 matrix rows 52`, no id without a matrix row | `ls mocks | wc -l` -> 52 |
| Compact holds 40 | same program | `compact 40 others 52` | the 12 excluded ids named: M1-M9, O2, O11, S6 |
| Priorities | matrix | P2 on T4, M4, M5, C7; the other 48 P1, P0/P1 or P0 | n/a |
| 12 sha256 of sources, 7 helper programs, the 52 mocks as one hash | `shasum -a 256` | in the kit's SOURCES table; mocks aggregate `0e491501...` | the same command reproduces X189's rows 8-11 shas (equal to B2447's table) |
| Git state | `git -C 2_Project_Files rev-parse --show-toplevel`; `ls 1_Project_Definition/.git`; `ls-tree` | repo = `2_Project_Files`; `1_Project_Definition` has no `.git`; 0 tracked `Embedded_Design` files | origin tree by `gh api -X GET`: 980 blobs, 728 `.cs`, 0 `.html`/`.css`/`.cshtml` (local checkout is stale: it lists 2 `.cs`) |
| Prior work | `grep -rIl -F` with the three exclusions over `1_Project_Definition` | `Panel_Screens`: 0 files | `Embedded_Design_System_v1`: 11 files |
| Panes | `tmux list-panes -a -F ...` | live OXPd: X183, X184, X185, X186; none holds `OXPd2-X190` (0) | `OXPd2-X18` -> 4 |
| Seat id and lane | `ls briefs | grep -c -i X190`; `ls .tools | grep -c -i x190` | 0 and 0 (before I wrote the kit; the first now reads 2 because the kit carries the name: the sidecar says so) | X189 -> 5; x18 -> 10 |
| TOK-C (computed-style token resolution) prototype | `tok_probe.py`: Chrome 158 `--dump-dom` + ES5 probe on scratch copies of X189's placed pages | `r1024x768-o1` probes 301 offsystem 0; `r480x272-o1` 261/0; `r1024x768-sheet` 1479/0; `r1280x800-o1` **8 off-system, all `SPAN.ty` 14 px** | planted `font-size:15px;color:#123456` span -> offsystem 1 (fired) |
| CLIP and OVERLAP prototype | `clip_probe.py` same method | `CLIP 0 OVERLAP 0` on six pages | planted trio -> CLIP 1, OVERLAP 2 (fired). A first version read OVERLAP 3 on `r480x272-sheet`: controls hidden under a modal's opaque `.scrim` were counted; the kit's rule (hidden = precedes a later `.scrim` and lies inside it) fixed it and the rerun reads 0 |
| Spacing token set | `tokset.py` over `ds.css` | margin/padding values {0,1,2,4,6,7,8,10,11,12,14,16,18,22,26} (15 values) | 15 is outside it (a naive union of all px values in ds.css plus rs.css is NOT usable: it contains 15 and 150 values, so the kit uses per-property sets) |

## D-decisions (mine, in the kit)
- D1 Per-resolution, per-id page files `r<WxH>-<id>.html` in a flat `prototype/` (limits_check's BUDGET and FILETYPE rules were read; flat is what X189 passed).
- D2 `ds.css` and `rs.css` byte copies; new `ps.css` of `.ps-` classes only under closed rules (TOK-T, TOK-L, DS). The off-system rule is made checkable by three programs: text rules (colours, per-profile font sets, spacing set), layout lengths (a value of the same property in ds/rs, or listed in `derived.txt`), and computed styles in Chrome (TOK-C). TOK-L was never run.
- D3 H3 is a hand-off page, a labelled "not drawn by this design" stand-in for Microsoft's own page, and four outcome pages (FB:125 names success, cancel, MFA, Conditional Access denial); no iframe/frame/object/embed/canvas/img on any page, checked by a regex whose control I ran (0 on X189's page, 1 with a planted `<iframe>`).
- D4 T4, M4, M5, C7 (P2; C-143 answers 6, 7, 8) stay drawn because the ticket says all 52, each with a visible "Not in the first release" line.
- D5 Four PDFs, one per resolution, each a cover plus panels at 1:1 (Q3); proof by X189's method plus the B2451 reviewer's independent ruler parser.
- D6 Gate findings answered as kit rules: look at six real-size pages per PDF chosen by program (B2451 Minor 1); no table above 7 columns (Minor 2); BLUF and FOR-KAM carry the smallest text per resolution equal to `mintext.txt` (Minor 3); no check changed after its first run (Minor 4a); one command per Bash call and `date` clocks (4b, 4c); role-like synthetic names, an underscore-aware `alex` scan with its control (Info 2; `(?<![A-Za-z])alex(?![a-z])` matched `_by_alex_` and `Alex Test`, not `alexander`); full source names in citations (Info 3); STATUS section order Questions first (Info 4); no pair table printed (B2443 F-X2).
- D7 Jira: GETs only, through a GET-only reader with a fake-transport selftest (HOLD J); no comment, no POST. The seat copies none of `b2447.py` (it holds the poster).
- D8 Context band and handover form: five parts, each ending with L, C, K, DS, TOK, TT, CLIP/OVERLAP over what exists; WORK DONE +360 min, HARD STOP +450 (my sizing: 5 to 6 hours; two seats is Q7).

## Q-questions for Tuesday (each with the default the kit already assumes)
- **Q1 (the sizing rule).** Your reading to him says sizes are set relative to each panel in millimetres with the M577 as reference. DS v1.0 is pixel tokens, and the commission says an off-system value is a STOP. Default (in the kit): pages use X187's pixel tokens per profile; `relative_mm.tsv` and section 5 give each token's millimetres, its ratio to the M577, and the M577-equivalent pixel size (44 px at 1024x768 is 6.99 mm; the M577's 8.94 mm needs 56 px), never applied; the decision goes to him as an open point. If you want 1024x768 drawn at the M577-equivalent sizes, a token addendum has to be written first and the kit re-drafted (the 1024x768 set is 70 of the 268 pages).
- **Q2 (READY form).** Commission says "READY B2457: <sha> on a branch of the project repo, per the X189 form". X189's STATUS shows no git verb at all and its READY carries the manifest's first 40 hex; `1_Project_Definition` is not a repository, so there is no branch to push. Default: X189's form exactly, no commit, no branch. (Alternative: you commit the folder into some repo yourself afterwards; nothing in the project does that today.)
- **Q3 (PDFs).** Four PDFs (one per resolution) instead of one combined (my estimate 20 to 30 MB in all from X189's 3.5 MB for 39 images; the mail limit for him is UNMEASURED). Default: four.
- **Q4 (the 52).** All 52 are drawn, including the four not in the first release; Compact holds 40 by the cited sources. Whether any more ids leave Compact is UNMEASURED.
- **Q5 (H3, H1).** H1 holds a labelled QR reserve (quiet zone, which app scans it) and no drawn code, no passkey word; H3 as in D3. Default as written.
- **Q6 (the 14 px badge on Large).** Documented exception to TOK-C (`ds.css:160`), reported, `ds.css` untouched. Alternative: you ask X187's design owner to amend `ds.css` first (changes SOURCES row 13).
- **Q7 (split).** One seat in five parts with a handover; alternative two seats writing disjoint page names into one folder (H, O, S, T = 30 ids; U, C, M and states) with one placing.
- **Q8 (writes outside the folder).** STATUS, HANDOVER, Step-0 kit copy under `Briefs/` and the lane `.tools/b2457-x190/`. Default yes (the project CLAUDE.md requires them; the commission names only the folder and the lane).
- **Q9 (Jira).** GET only; the OXPD2-67 comment is a records pass's.
- **Q10 (gate pointer).** B2445 is X181's G1, not a screen gate; I used B2451 and B2443. If you meant another verdict, say which.
- Also for you, not a question: `Design/03` row WP1.6 (line 310) may still read "frame or full page" (B2443 F-R1); it is the records seat's; the kit names it and forbids the seat to touch it.

## Chain inputs (rule 4: each input exists at BASE or comes from an earlier step)
| step | inputs | from |
|---|---|---|
| 0 | this kit, tools list, clocks | BASE (kit stamped) |
| 1 | helper copies (`jget.py` is written by the seat; scanner copy) | BASE (SOURCES row 16; X189's files by sha) |
| 2 | SOURCES rows 1-20, X187/X189 manifests, Jira GETs | BASE |
| 3 part 1 | `gen.py` copy, `ds.css`, `rs.css`, `profiles.tsv` rows, v1 mocks, matrix rows | Step 0 copies and BASE |
| 3 part 2-3 | `ps.css` and spec module of part 1 | part 1 |
| 3 part 4 | all pages, PNGs, `mintext.txt`, `targets.txt`, `counts.txt` | parts 1-3 |
| 3 PDFs | PNGs, `book.py` copy, `c4_pdf.py` copy | part 4, Step 0 |
| 4 | work folder passing all checks, manifests of X187/X189 | Step 3 and BASE |

## UNMEASURED (in the kit and here)
- Everything in the seat's checks CNT, TOK-T, TOK-L, MT, H3F/NOPK/NOQR (only the regex was run on X189's page), TRC, D-1 to D-5, PNG, RT over `ps.css` pages, S over the new folder, TT over the 268 pages (X189's TT method was proved by X189 and its gate, I did not run it), and P (four PDFs, 268 images) were never run on a real output; the kit says so in FACTS and says a failure traceable to its wording is a `STOPPED: NEEDS TUESDAY` question.
- PDF sizes (20 to 30 MB estimate); the seat's 5 to 6 hours; whether 268 pages from one generator fit its context.
- The diagonal and the one-pixel-one-pixel assumptions under every millimetre; the M577 confirmation before any size is final (a device check).
- His board words of 13:21 and 10:02 are RELAYED from the commission (I read no board and no card).

## Outside the fences, disclosed
- One recursive `grep -rIl` over the whole project root (with the three exclusions) ran past the 120 s tool limit (the tree holds `.tools/dotnet` and clones); I stopped it with TaskStop and redid the prior-work search over `1_Project_Definition` only (finished, 0 hits, control 11). It opened no excluded folder.
- Jira: GET only, via my scratch reader `jget.py` (reads `.env` in-process by name; nothing printed): `issue/OXPD2-67`, its comment list, `issue/OXPD2-68/comment`, `issue/OXPD2-99999`. No POST.
- `gh api -X GET repos/datasecau/OXPd_2/git/trees/main?recursive=1` under the project's `4_Credentials/.gh-config` (by env var only); no other GitHub call.
- Chrome 158 headless on local `file://` copies in my scratch (two prototype probes, then reruns for the sidecar), each ended by pid group; `pgrep` found no leftover. No hosted host contacted.
- Read-only reads of X187's and X189's placed folders, of their `.tools` files (`measure.py` lines 1-145, `gen.py` hashes, and the Jira-reader part of `b2447.py` to learn what NOT to copy: its `env()` function names the `.env` variables only, no value was read or printed), of Tuesday-tree verdicts B2443, B2445, B2451, of the v1 INDEX, REPORT and mocks (hashed, not read), of the matrix, CLARIFICATIONS lines 1986-2032 and the feedback. Nothing under `Source_Documents/`, `3_Access_Keys/` or `4_Credentials/` was opened except the in-process `.env` read for the GETs.
- Written: the kit, its `.measured` sidecar, this report, and scratch under `fleet/state/s362/d2457/`. Nothing else, no git verb, no mail, no message.
- Three hook advisories fired (case-sensitive grep, `cut` after grep, `$?` after a pipeline); I read each as a prompt to add controls and did (the `grep -c` counts carry controls; the one `echo rc $?` after a pipeline was repeated alone and printed 0).
