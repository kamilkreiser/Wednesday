STARTABLE: YES after the stamp. Kit X446 (Lane A) carries 7 BACKLOG items' code-and-text points (492, 493, 490, 491, 495, 494, 461 point 3): 7 owned paths, 1 new cell (2 rows) + 1 cell strengthened, 5 mutants, no behaviour change, no route wiring.

# B3012 DRAFTER REPORT: OXPd_2 Lane A Action+Security cells (X446)

Drafter B3012 (claude-opus-5-5), reads 23:58:15 Thu 2026-12-10 to 00:04:52 Fri 2026-12-11 AEDT (`date`). Writes: the kit, its `.measured`, this report (plus scratch under my session scratchpad). The kit file did not exist at the start. Marks: MEASURED / RELAYED / DERIVED / PREDICTED.

## Outputs
- Kit `2026-12-11_B3012A_SEAT-X446_oxpd-lane-a-action-security-cells.md`: 10206 B (sha256 1feaa194b952e549). Stamp S1-S7 are `____` in the template's labels, and the last line is `READ-WHOLE-BY-TUESDAY: ____`.
- Sidecar `.measured`: 11 claims, 11 measured. `stamp_check.py <kit>` gives rc 0 in launch mode. In stamp mode it also gives rc 0, with `STAMP_CHECK_REPO` set to a scratch copy of the 10 read paths at 087be3f3, written by `cat-file`. Its upper-bound total is 124345 B against a cap of 153600 B.
- **Seat read list (`wc -c`)**: kit 10206 + CLAUDE.md 12166 + SF 6436 whole + awk ranges 17592 = **46400 B** (under 60 KB). The ranges were measured with `cat-file -p | awk NR range | wc -c`.
- My own read list: the commission 4372, the sweep 15274, the template set 12489 + 6140 + 904, CLAUDE.md 12166 and CLARIFICATIONS C-375 to C-388 (about 9 KB). Then 9 BACKLOG items extracted by program, and the source and test files of the Agents module.

## Facts measured
- Main by `gh api -X GET .../branches/main`: **087be3f3ba9b8251d806ed97f546a18bd657afbf** at 23:58:25. At 00:00:08 it read **70711e0b6c28d9ff78efee2be572e76f9f27b2f1** (tree f1800cc6). PR 292 had landed: the compare 087be3f3...70711e0b shows 1 ahead, 0 behind and 10 files, all Entra/Server/Server.Tests. None of them is a kit path, so the 8 BASE blobs in REFUSE are the same at both shas. Open PRs: 0.
- `matching-refs/heads/b3012a` is 0 (control `heads/b3004a` is 1). `<project>/.tools/b3012a-x446` is absent. Briefs hold 0 `x446` names.
- All reading was done with `cat-file -p 087be3f3:<path>` in the read-only x442 lane clone. That is the only clone holding 087be3f3, and the project's own clone does not have it.
- Line facts (awk): `AE:101` and `AE:196` both read `catch (Exception ex) when (ex is not OperationCanceledException || !cancellationToken.IsCancellationRequested)`. `RS:63` names only the Body cases. `SG:14` has no word of a throw. `NZ:20,22` carry NonBacktracking (2). No test reads the signer's text (`git grep 'does not normalise' -- tests`: 0). SF holds `(F01 to F05)` once, at line 10, and F06 0 times. PW's `finally` is at line 163.

## Items: in, how
1. **492**: new Theory F06 (rows verify, bind), in F05's shape at the seam's verify and bind. Mutant mSeamLiveHalf.
2. **493**: P05 gets two counters, both asserted above 0. Test-side mutant mFlipIdle.
3. **490**: **at main, the breadth half is already reached.** P03 (PR 290) nulls an operation entry, so the write throws NullReferenceException, which is none of the old three types. This is PREDICTED, and mutant mWriteOld decides it. The cancellation half is an equivalent mutant: the write runs no handler code and reads no token (DERIVED). Records only, plus one comment at AE:196.
4. **491**: the signer's message and summary also name malformed XML and a root that is not a SOAP Envelope. No cell, because no test reads the message.
5. **495**: one sentence in the `TryVerify` summary: a malformed header answers false, never a throw.
6. **494**: record-only item. One README Limits bullet (its own fix shape allows it).
7. **461 point 3**: one K13 summary sentence on the M9 margin, plus a re-run of M9 (mLinear) with its ms printed. Points 1 and 2 are already on main (BACKLOG 461's evidence of 2026-12-10).

## Dropped (whole item read against main)
- **270**: its one open note (the frame check for the two request readers) waits on a device capture of a real request (its 2026-12-05 evidence). That makes it a device run.
- **196**: its open points are the credential in the device's agent record, the check in front of the accessories callback, the store over the vault, and the device run. That is device and Azure work, and the accessories path is not built under C-375.
- Q3 holds: no item needs route wiring. `src/Datasec.Suite.Server/` is not owned.

## Frozen texts tested at drafting (00:02:02 and 00:03:08)
- `words.py` (the `<src>` copy, sha16 1863886bb7e2a421) on the commit subject (110 B), the message (539 B, sha256 662b5a21) and every rule text (rules.txt, 1967 B): `WORDS: clean`, rc 0. `--control`: `CONTROL FIRED: 13 of 13`, rc=0.
- Seat-id regex `(?<![A-Za-z])X4[0-9]{2}(?![0-9])`: subject 0, message 0, rules 0. The control `_X446_` gives 1.
- The kit's COMMIT MESSAGE block is byte-equal to the tested file (python compare: True).
- Predicted counts: Agents.Tests +2 is PREDICTED, unmeasured. No cell or mutant text has been compiled.

## Questions for Tuesday (defaults)
- **Q1** (kit Q1): if mWriteOld leaves P03 green (for example, if the XmlWriter's dispose replaces the NullReferenceException), default **(a) STOP q**, then a cell P06 is added at Tuesday's word.
- **Q2** (kit Q2): mLinear (M9) green on the seat's machine: default **(a) record its ms, not a STOP**.
- **Q3**: 490's records: close the item with "breadth pinned by P03 (mWriteOld red), cancellation half an equivalent mutant"? Default **yes**, records seat R454 or the next one.
- **Q4**: S2 numbers at 70711e0b (hosted T, skipped, unit/floor, guards, rules) are not known to me: Tuesday fills them. Lane S's hold on PR 292 is gone (it landed).

## Outside the fences
None crossed. Git: only `cat-file`, `grep`, `rev-parse` and `log`, with `--no-optional-locks`, in the x442 clone. One `git clone`/`checkout` toward my scratchpad was refused by the no-cd hook and ran nothing. I made the scratch copy with `cat-file` instead. GitHub: `gh api -X GET` only, under OXPd_2's GH_CONFIG_DIR. I opened no `4_Credentials`/`3_Access_Keys` file. No build. One earlier hook refusal (an unquoted `=====`) ran nothing.

DRAFTER B3012: DONE
