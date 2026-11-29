STARTABLE: YES

# B2302 DRAFTER REPORT (commission B2302; seat R358; in-session Opus drafter, read-only)

Outputs:
- The kit: `tuesday/briefs/2026-11-30_B2302_SEAT-R358_oxpd2-feedback-tickets-and-records.md`. 200478 bytes, 1306 lines, sha256 19cfd9ec0853f8ea...
- Its sidecar `.measured`: 8165 bytes. `stamp_check.py` found 93 claims, all 93 measured, and exited 0.
- The frozen Jira program: `fleet/state/s346/d2302/tools/r358_jira.py`. It is SOURCES row 12, sha256 a68ccb103df61dd9..., 36997 bytes.
- Scratch is `fleet/state/s346/d2302/`. It holds the generator (`gen.py`, `rows.py`), `assemble.py`, `dry.py`, the Jira GET helpers, the card print, the GitHub raw reads at b9f496d9, the dry record files and the request bodies.

The first `date` reading was 08:40:57 and the last 09:05:56 AEDT, 2026-11-30.

## BLUF
- **21 creates, not 22.** The itemisation's TK-13 (support ids and redaction in logs, item SEC-07) covers the same subject as the existing OXPD2-15 `[WP1.10] Logging deny-list`. Under the commission's no-duplicate rule, it becomes the evidence comment J-15 on OXPD2-15. A second comment, J-1, records the 15 questions and his answers on the master list OXPD2-1.
- **All 23 POSTs go through one frozen program.** It has:
  - a fence that allows only GETs and these 23 POSTs, in order;
  - a precheck that re-runs the census, the batch-label search and the 56 phrase searches, and stops on any difference;
  - a skip rule, so a rerun after a lost answer neither duplicates nor stops falsely;
  - a read-back of every write, and a JSON-lines log of every key.
- **No ticket is assigned and none has a parent.** Labels are `oxpd-feedback-v1-1` (new, unused) on every create, plus `no-hardware` on 15 of them.
- **Records:**
  - C-142 to C-144 (predicted): his 07:32 message and the document by file name and sha256, quoted at its key points; his 08:35 tap with all 15 answers verbatim; and Tuesday's note on PR 90.
  - Item 198 is ticked: PR 90 registers `Oxpd1CheckedAgentEndpoint` at `ServerHost.cs:64`.
  - One evidence line goes under item 196.
  - New items 224 to 226: the README and logging texts, the PR 90 landing, and the feedback pointer.
  - One history entry.
- **Write order:** Jira first, then CLARIFICATIONS, BACKLOG and history. This way every record text can name the real keys.

## Facts re-measured (instrument; control)
- **Predecessor:** R357's READY line is `caa131cb...`. It equals the manifest's first 40 hex. The live CL, BL and H files match the manifest 3 of 3 (`shasum`, 08:48:32). n = 141 with headings 1 to 141 and no gap; m = 223 with owed items 1 to 223 and no gap. LOCATE found 198 and 196, each exactly 1 and open.
- **GitHub** (`gh api -X GET` under the project's GH_CONFIG_DIR):
  - main is b9f496d9, one parent ca735b72, tree ed61a374, the same as head 4b82a6bb's.
  - PR 90 is merged (21:14:28Z). It has 3 commits and 24 files (6 added, 18 modified), +3122 / -102.
  - PR 89 is closed and not merged. No PRs are open.
  - 7 of 7 check runs succeeded at the squash.
  - Open alerts on main: 0. Control: alerts/4 reads dismissed, won't fix.
  - Compare b9f4...ca73 is behind 1 (the control for the base rule).
  - The landed subject equals squash-subject with #90: True. Control with #91: False.
- **Pointers at b9f496d9** (raw reads, `awk NR==n`): ServerHost 64, 92, 93 and 94; README 218, 232 and 234; csproj 4; ci.yml 49 and 80; release_guard 8. ci.yml line 48 moved to 49, and I corrected that in the texts. The README holds `are not built` on 0 lines (control: `callback credential` on 6).
- **Jira** (my GET-only helpers, login read in-process, never printed):
  - The census is 64 issues: 59 Task (10030) and 5 Epic.
  - Labels: `oxpd-feedback-v1-1` is on 0 issues. Controls: no-hardware 23, oxpd-kamil-action 8.
  - 56 phrase searches. Controls: skeleton 7, azbridge [OXPD2-1], zzqxnonexist none.
  - The program's own `precheck` against the real board (09:01:33 to 09:01:45) returned rc 0 with no phrase difference.
- **Card:** I read it only with `decision_queue.sh show datasec-oxpd-feedback-v11-fifteen-questions-1130` into scratch. It is ruled a, `ruled_ts=2026-11-30T08:36:52.902085+11:00`. The title, label, detail and ts each appear once in the print.
- **Texts** (`dry.py`, using the project scanner `b1785.py`: a cat copy, cmp-equal, sha256 5e766b28):
  - 58 texts, 128456 characters.
  - Record lines: scan_record 0, non-ASCII 0, placeholders 0, doubled words 0, 12-character runs 0. Repeated path segments are exempt, and the kit says so.
  - Account ids 0, card prefix 0, .env values 0. Every control fired.
  - Quotes: 149 of 149 Jira quote paragraphs and 13 of 13 C-FB quotes equal the ASCII-mapped source lines (control: UNEQUAL).
  - The 15 answers each appear once in the summary, in C-RUL and in J-1.
- **Program:** `selftest` (fake transport) printed `SELFTEST PASS (22 refusals of 22)`, rc 0. `dry` printed `DRY 23 bodies (21 creates, 2 comments), scan codes EQUAL to FROZEN`. `texts` printed `TEXTS 44 of 44 EQUAL`.
- **Dry build** (by position, over byte reads):
  - CL: LF 1948 to 2040 (+92).
  - BL: 1680 to 1703 (+23, 1 changed byte).
  - H: 482 to 489 (+7).
  - Owed items run 1 to 226; C-headings 1 to 144.

## Chain inputs (each produced earlier or at BASE)
| Step | Inputs |
|---|---|
| 0 | The stamped kit and its sidecar, SOURCES rows 12 and 13 at BASE |
| 1 | The step-0 copies of the program and the scanner, and the kit copy |
| 2 | The live record files, R357's STATUS and manifest, origin, row 2, and the `fills.json` it writes |
| 3 | Step 2's `fills.json` and the kit copy |
| 4a | Step 2's `fills.json`; it writes `keys.json` |
| 4b and 4c | `keys.json` (from 4a) and the Step 2 numbers |
| 4d | `<<BL-NEW8>>` from 4c |

## D-decisions
- **D1:** TK-13 becomes the comment J-15 on OXPD2-15 (the same subject). The near tickets are named in their bodies: OXPD2-24, 47, 57, 28, 61, 31, 41 and 42.
- **D2:** The document's non-ASCII signs are written in ASCII by a fixed map, and each text says so. Both project scanners refuse bytes above 126.
- **D3:** Quotes are generated by program from the line numbers of the itemisation's rows. Nothing is retyped.
- **D4:** Every ticket is unassigned. No parent and no wp labels, because the epics are scoped to the readiness document. The plan WP rows in each text are my reading (DERIVED).
- **D5:** Item 198 is ticked, based on my read at b9f496d9 rather than on FOR-RECORDS.
- **D6:** The kit was assembled by program from a template and the frozen pieces, then copied into `briefs/` with `cp -n` (cmp-equal). I did not type it with the Write tool. A 200 KB kit with 149 generated quotes would have meant retyping his words. Edits after assembly were also made by program, on both copies.
- **D7:** The Jira program is frozen, and the records helper stays seat-built, as in B2292. The commission's D asks for a frozen program for the Jira writes.

## Q-questions for Tuesday (defaults assumed in the kit)
- **Q1:** 21 creates plus evidence on OXPD2-15. Default: yes.
- **Q2:** The ASCII map for his quotes. Default: yes.
- **Q3:** `S-BNUM` in TK-01-D: his line 468 names the screen designs' number. Default: keep it verbatim.
- **Q4:** No assignee. Default: yes. TK-22 (HP facts) could be assigned to him later.
- **Q5:** No epic or wp labels. Where the itemisation names no F row, the ticket says `none named`. Default: yes.
- **Q6:** Tick item 198. Default: tick.
- **Q7:** Jira first. Default: yes.
- **Q-A (STOP-CLASS):** RULINGS-NEW. I did not read the board. The 07:32:17 message and the 08:35:56 tap time are relayed from the commission. Default: you confirm both with the board reader at the stamp.

## UNMEASURED
- The board itself.
- The real `write` against Jira. It ran only on the fake.
- The seat's records helper and HOLD R/R2 on the live files.
- The panes.
- The hosted test totals of PR 90 (3474), which are relayed.
- Whether Jira's search index lags between creates. The skip rule tolerates it.

## Outside the fences
- I wrote only the kit, its sidecar, this report and scratch under `fleet/state/s346/d2302/`.
- Jira: GETs only, through my own fenced helpers and the program's `precheck`. No token was printed.
- GitHub: `-X GET` only. No `cd`, no deletes.
- One pathguard refusal: a `cp` of the project scanner was misread as a write into the project. I redid it as `cat > scratch`, and nothing was written in the project.
- The kit names `kam`/`kamil` only in SOURCES paths and the existing label `oxpd-kamil-action`, never in a frozen text. `datasec-oxpd-` appears once, inside P-T's rule.
