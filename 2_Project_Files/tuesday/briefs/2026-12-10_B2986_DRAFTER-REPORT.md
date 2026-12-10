STARTABLE: YES once Tuesday stamps S1-S8 (S4 answers Q1 subagent-for-Step-5 and Q2 hosted flags). Every IN HAND fact was re-measured at 18:27-18:32 and equals X431's HANDOVER lines 7-9. Main has not moved.

# Drafter report B2986: lean resume kit B2986A, seat X432

## BLUF
- Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-10_B2986A_SEAT-X432_oxpd1-panel-restyle-resume-3.md`, 16337 B, inside the 10-16 KB cap (16384 B is 16 KiB).
- Sidecar `.measured`: 30 claims, 30 filled, 0 TODO. `stamp_check.py <kit>` rc 0.
- **Read list total: 48320 B** (kit included), under the 50 KB cap. stamp_check prints 69494 B because it counts the ranged STATUS whole (24663 B, not 3489). That line is advisory in launch mode.
- The kit resumes exactly X431's `next`: Step 4 again, then Step 5 (the whole matrix, exact-size iframe shots, OVERFLOW=0 and CNTOVER=0), Step 6 (step6.sh), and Step 7 (commit, rebase onto 748838db, push, hosted3).
- The stray "ANSWER-4" line is named in RULINGS. Only ANSWER-1..3 exist; anything else is ignored and recorded in DEVIATIONS.
- **The kit makes no code edit.** A defect that needs one is a STOP.

## READ LIST (wc -c, 18:28-18:33; sum by program)
| # | File / range | Bytes |
|---|---|---|
| kit | B2986A kit, whole | 16337 |
| R1 | X431 HANDOVER, whole | 4974 |
| R2-R4 | ANSWER-1, -2, -3, whole | 815 + 1525 + 1691 |
| R5 | `<project>/CLAUDE.md`, whole | 12166 |
| R6 | X431 STATUS `sed -n '56p;92,96p;102p'` | 3489 |
| R7, R8 | `scratch/x431/step4.sh`, `step6.sh` | 2125 + 2774 |
| R9 | `gate/commit-message-x431.txt` | 2424 |
| **Total** | | **48320** |

## FACTS RE-MEASURED (instrument, control)
- Kit absent at start (`ls` 18:27:16: no match for `2026-12-10_B2986A*`).
- MAIN by `git ls-remote origin refs/heads/main`, 18:27:23: `748838dba921101192701f526f1c7b26a184d71e`, unmoved. There are no other `b2979a*`, `*x43*` or `b2986*` heads.
- Clone HEAD `e0ef74f4...`, on the branch.
- Porcelain: 42 lines (38 `M `, 2 `A `, 1 `MM`, 1 `AM`), sha256 `fd3837cd...c560`. Digest from `digest.sh`: `4db24b0c...dda0`, equal to HANDOVER line 7 and to muts2.out PRE.
- `owned_x428.txt`: 44 lines, sha256 `121a9be3...bc60`. Commit message: 2424 B, sha256 `0fde9204...c07e`, ends in one `\n`.
- The 8 lane tools are each equal to B2979A S6 line 76. The kit carries one combined hash, `9a1d3938...1e6d`; the same pipeline over S6's 8 values prints the same hash (control).
- State checks:
  - `keep/` is empty and heavy-slots reads `2`.
  - There is no `wave1-heavy.lock.d*`.
  - `pgrep 'b2979a-x42[8]'` rc 1 (control `tmu[x]` printed 1 line).
  - dotnet is 10.0.404.
  - `lsof` 58440-58449 LISTEN is empty.
- Briefs census: `x432` count 0 (control `x431` 3). Log labels `^u` 0 (control `^t` 104), so the seat gets labels u1-u9.
- Panes at 18:27:23: `%0`, `%1519` and `%1520` only. X431 (%2155) and R449 (%2152) are gone.
- Derivation diffs, measured by running the seds into my scratchpad:
  - step4.sh: lines 3 and 11.
  - step6.sh: lines 2, 9 and 10.
  - base_x432.sh: line 2.
- No `B2984A_X431_ANSWER-4` exists in `<tb>` or `<briefs>`.
- Port scan: a word-boundary scan of the 74 non-`.pre-` SEAT kits of 12-09/10 for `5844x` hit only B2984A, the same lane (control fired).

## HOSTED TARGETS (PREDICTED, arithmetic)
- `--total 6229` = 6213 + 16.
  - 6213 is the hosted total at MAIN's tree (RELAYED from X430 ANSWER-1:11, run 48477821930).
  - 16 is the cells added: 12 (X428/X430) + 1 (Y13) + 3 (PB08-PB10, ANSWER-3). MEASURED as t2g whole 6226 minus 6210 at e0ef.
- Local whole after the rebase: 6229 PREDICTED (6226 + 3, main's PR 288 cells).
- `--rules 1216` = 1213 + 3 added files (MEASURED `A: 3`; local 1215 at BASE = 1212 + 3).
- The other flags are carried from B2979A S2 at e0ef. They are UNMEASURED at MAIN.

## D-DECISIONS
- D1 Step 7's re-checks after the rebase run as one `step4.sh u7`, without `add`. The script already runs base all, the publishes, unittest and rules.
- D2 The stale PDF and PNGs are moved to `_quarantine/2026-12-10-x432-stale-pdf/` before they are re-made. Overwriting them would be a delete.
- D3 X431's scripts are copied into `scratch/x432` by `sed`. Each copy is checked by `diff` against the lines listed above. `<x1>` stays read-only.
- D4 The kit carries the B2979A line 49 quote condensed, not verbatim, to meet the size cap. The page list comes from STATUS line 92 (R6). "Kam's photo" became "the printer photo", because rule 7 bars names in the kit.
- D5 step6.sh has never run, so its expected outputs are marked UNMEASURED. They are taken from its own echo texts and from `words.py:12`/`:47`.

## Q-QUESTIONS FOR TUESDAY (each with a default)
- Q1 (S4) May the seat give Step 5 to ONE subagent, as X431 did? DEFAULT yes. The seat re-measures the OVERFLOW/CNTOVER lines, the PDF hash, the ports and the digest itself.
- Q2 (S4/S2) Should the hosted flags other than total/rules be used at MAIN, unmeasured? DEFAULT yes. A FAIL on any of them is a STOP, never a re-run.
- Q3 (S3) Which panes may run beside the seat? DEFAULT `%0` and unnamed shells only. Any other OXPd2 pane is a STOP.
- Q4 (S8) Ports? DEFAULT 58440-58449, which `lsof` read free at 18:27:23.

## CHAIN INPUTS
| Step | Inputs | From |
|---|---|---|
| R0 | kit, base_x431.sh, `<x1>` scripts, IN HAND facts | present (measured) |
| C | commit-message-x431.txt | present |
| 4 | `<x2>/step4.sh`, base_x432.sh | R0 |
| 5 | render tools, render/base, ports | present / S8 |
| 6 | `<x2>/step6.sh`, commit-message-x432.txt, staged tree | R0, C, 4 |
| 7 | message, MAIN, hosted3.py | C, GET, present |

## UNMEASURED
- Nothing was built, run or rendered.
- step6.sh outputs and the gitleaks control.
- The 6229 and 1216 totals after the rebase.
- The hosted flags at MAIN.
- Whether the ANSWER-2/3 fit fixes hold across the whole matrix. This is what Step 5 exists to measure.

## OUTSIDE THE FENCES (disclosure)
- I used read verbs only: `git --no-optional-locks` status, rev-parse and ls-remote; cat, sed, grep, wc, shasum, od, lsof, pgrep and tmux list-panes.
- I ran the lane's `digest.sh`. It runs only read-only git status and shasum.
- I ran `sed` into my own scratchpad to measure the derivation diffs.
- I moved my own superseded sidecars into my scratchpad with `mv`; nothing was deleted.
- I sent no mail and touched no build, test, lock, board, card or Jira.

DONE 18:33:21
