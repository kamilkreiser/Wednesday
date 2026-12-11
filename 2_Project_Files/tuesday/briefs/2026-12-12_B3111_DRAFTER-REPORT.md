STARTABLE: YES once Tuesday stamps S1-S8 (S4 answers Q1 Limits L1-L6 vs L1-L7 and Q2 the 60/65 context band). Every IN HAND fact was measured 01:18:18-01:18:57 and equals X487's HANDOVER lines 4-13. Main has not moved (16066f1a).

# Drafter report B3111: lean resume kit B3111A, seat X490

## BLUF
- Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-12_B3111A_SEAT-X490_oxpd-flow1-wiring-resume.md`, 22621 B (larger than B2986A's 16-18 KB because it carries SPEC 2-5, LIMITS, CELLS, OWNED, HOLDS and ANSWER-1 so that the seat never opens the 25.6 KB kit B3105A).
- Sidecar `.measured`: 44 claims, 44 filled, 0 TODO. `stamp_check.py <kit>` rc 0. The read list PASSES at the stamp on rule (a) RANGES: every file of 15360 B or more is ranged.
- **Read list total: 70506 B by `wc -c`** (kit 22621 + R0-R10 47885; R0 is CLAUDE.md, which the launch loads, counted and not re-read). X487 read kit B3105A (25628) plus about 15 whole-file ranges. On-demand cap is 80000 B.
- The kit resumes exactly X487's `next`: Step 3 (cp the final CardTapWiring.cs, then SPEC 2-5 by HANDOVER lines 16-37), then Steps 4 (10 mutants), 5 (chain), 6 (checks) and 7 (commit, push, hosted3 `--total 6611 --rules 1310`).
- ANSWER-1 is carried whole as a RULING, with its 4 conditions bound to Step 5 and Step 7.
- The context band is EARLY, as the commission asks: ~60% no new step, ~65% HANDOVER.
- The 925 KB `CLARIFICATIONS.md` is named "leave unopened". The launch prompt tells every seat to read it, and an opened 925 KB file is a likely cause of X487's 54%-in-3-minutes. Template B2986A had the same rule.

## FACTS MEASURED (instrument, control)
- The kit was absent at start (`ls` 01:17:54).
- Main by `gh api -X GET` (01:18:57): `16066f1a7907f116d255acfae6a6fecd4f98d05f`. `matching-refs/heads/b3105a` 0 (control `b3050a` 1). `heads/b3111` 0. Open PRs 0.
- Clone state:
  - HEAD `16066f1a`, on branch `b3105a/x487-oxpd-flow1-serverhost-wiring`.
  - Porcelain 5 lines (3 ` M` test files; `??` CTW and WRT), sha256 `7211dce1...7132`.
  - Diff stat: 3 files, +20 -1.
- CTW stub 2186 B (17 NotImplementedException). WRT 33771 B. `scratch/CardTapWiring.final.cs` 10775 B, 0 NotImplementedException. It holds the ANSWER-1 member at `:160`, and each of the five CTW mutant anchors (HANDOVER 41-45) counts exactly 1.
- Logs: S0 1358/0 (base-server.log); red-first 1378/21 (red.log). gate/ is EMPTY: X487 never wrote `owned_x487.txt`. The kit's R0 has the seat write it by program, sha256 `eafc074a...651f` (drafter MEASURED on the same sorted list in scratch).
- No lock held (3 released into `_quarantine/locks`). `heavy-slots` 2. `pgrep 'b3105a-x48[7]'` rc 1 (control tmux 1).
- Panes 01:18:57: %0, %2324 (X488, HPSM-POC), and %1519, %1520, %2325, %2326 (shells). No X487 pane.
- `<src>` four tool prefixes equal `<k1>:65`. `mutants.py` of X486 present, sha256 `935b957e...213a`.
- dotnet 10.0.404.
- Every BASE line the HANDOVER cites was re-read in the clone: SH:103/133/164/186/209/210, ACR:32-39, OAV:69-73/80/113-120, RCV:42/103-110, ROV:90/256/280-284, EPK:122-141, SAS:19, SRM:5-9/27, SRD:734. All match.
- `.Contexts` over `src/` 0, control `tests/` hits. `PhoneBadgePolicy|NfcRead` control over SignIn fires.
- The quotes of `<k1>` lines 12-15, 54 and 60 were checked by program as exact substrings. In LIMITS (`<k1>:18`) the source tags are dropped and there are two marked `[...]` cuts; the rest was checked by program.

## D-DECISIONS
- D1 The seat never opens kit B3105A or X487's STATUS. Every needed line is quoted with its `<k1>` line number.
- D2 `owned_x487.txt` is written at R0 by program, with a predicted sha256. Step 5 needs it, and X487 left `gate/` empty.
- D3 Step 3 has a separate `dotnet build` for the "0 warnings" check. The test runner's log (`base-server.log`) prints no warning summary. The `0 Warning(s)` text is marked UNMEASURED in this lane.
- D4 The read ranges are cut to what each edit needs: SRD has four windows (about 9 KB, not 100 KB), and SH has two windows (6.4 KB).
- D5 The commission's "ctx 80%" is RELAYED. X487's own STATUS line 12 says ~78%, and HANDOVER line 1 says "Written at Step 8 ... when Tuesday told the seat to".

## Q-QUESTIONS FOR TUESDAY (each with a default)
- Q1 (S4) Which Limits go into SRD and the commit body? `<k1>:15` (SPEC 5) and `:46` (Step 7) say L1-L6. `<k1>:18` LIMITS holds L7 (routed by s566, "into SRD Limits and the PR body"), and X487's HANDOVER line 37 says "Limits L1-L7 from the kit". DEFAULT L1-L7 in both.
- Q2 (S4) Is the context band ~60% no new step / ~65% HANDOVER right? DEFAULT yes, per this commission's "early handover at ~65%".
- Q3 (S3) Which panes may run beside the seat? DEFAULT %0, X488 %2324 (a different project) and unnamed shells. Any other OXPd2 pane is a STOP.

## UNMEASURED
- Nothing was built, run or compiled. Step 3 green (1378/0) and every mutant red set are PREDICTED from `<k1>:42-43`.
- The hosted 6611/1310 targets are RELAYED from `<k1>:61` S2 plus the arithmetic.
- The local whole-run total is not predicted: the seat prints it.

## OUTSIDE THE FENCES (disclosure)
- Read verbs only, all in the lane and the clone: `git --no-optional-locks` status, rev-parse, branch, diff and log; cat, sed, awk, grep, wc, shasum, ls; `dotnet --version`; pgrep; `tmux list-panes`; `gh api -X GET` under the OXPd_2 GH_CONFIG_DIR.
- Writes went only to the kit, its sidecar, this report and my scratchpad. My first sidecar skeleton was moved there with `mv`; nothing was deleted.
- There was no build, no message and no Jira.

DRAFT B3111: DONE
