# COMMISSION B2992 (Tuesday s534, Thu 2026-12-10): drafter for ONE OXPd build kit, seat X436 (the X434 fix round). Read only except the output files.

You draft a kit; you do not run, stamp or launch it and you write nothing in any project folder. Outputs in `<T>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs`:
- `2026-12-10_B2992A_SEAT-X436_oxpd1-action-x434-fix-round.md` + `.measured` sidecar
- report `2026-12-10_B2992_DRAFTER-REPORT.md`, last line `DRAFTER B2992: DONE` or `DRAFTER B2992: STOPPED <reason>`.
Kit 6 to 10 KB, standalone, Stamp section with `____` slots in the template's labelled shape, last line `READ-WHOLE-BY-TUESDAY: ____`; sidecar by `python3 /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/stamp_check.py --init <kit>`, filled, rc 0. If the kit file already exists, STOP and write only the report.

## Why (who decided what)
X434 (kit B2989A, branch `b2989a/x434-oxpd1-action-security-cells`, head `d5a69f9742695fce4dcf6256354a25c5e66a3554`, one commit on main 748838db) passed G1 round 1 with two GOs and two Minors. Kam ruled in the Tuesday terminal about 20:22 on 2026-12-10, verbatim: "yes, do the fix round before landing X434". So X434 does NOT land alone; X436 fixes the findings below on top of X434's commit, and Tuesday lands both together after G1 round 2. Which findings are in scope is Tuesday's decision (listed below), not Kam's.

## Read first (whole)
- `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/DRAFTER_RULES.md`.
- Template AND predecessor: `<T>/2026-12-10_B2989A_SEAT-X434_oxpd1-action-security-agents-cells.md` (+ `.measured`) and `<T>/2026-12-10_B2989_DRAFTER-REPORT.md`. Copy its shape (own clone, STATUS channel, REFUSE AT ONCE, OWNED PATHS, heavy.py slot rule, hosted3.py check, push branch only, PRIOR-WORK CHECK, final READY line). Its Stamp S1 correction about C-376 applies here too.
- The two verdicts: `<T>/2026-12-10_B2991_verify/VERDICT-X434-A.md` and `-B.md`. Quote the verdict line beside each kit step.
- X434's STATUS: `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/1_Project_Definition/Briefs/2026-12-10_B2989A_X434_STATUS.md` (confirm path).
- Code at d5a69f97 from the read-only clone `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/.tools/b2989a-x434/clone` with `git -C <clone> --no-optional-locks show d5a69f97:<path>` only.

## The fix list (CLOSED: nothing else; a sibling the seat finds is listed in STATUS and STOPs, never fixed)
1. **B m1 (Minor): check the copy, not the caller's element.** `OP:32` checks `payload.Name.NamespaceName`, `OP:37` copies later; reader B MEASURED 53940 foreign payloads accepted under a racing renamer. Fix shape (B's): copy first, then check the copy and build the operation from the copy only (one read of the caller's element). A cell that is red on d5a69f97 and green after. Prefer a DETERMINISTIC red (e.g. an element whose name read changes between the first and second read; drafter: find a real seam in `System.Xml.Linq` that makes this deterministic, or say there is none). If only a bounded thread race is possible: its GREEN side must be deterministic (the fixed code cannot accept a foreign payload whatever the schedule), its red side proven by a mutant run in the seat's logs, and its time bound small (state it). Never a flaky test on main.
2. **A Minor 1: a signature seam that throws after the body is read still escapes.** `EP:94` (`signature.TryVerify`) and `EP:99` (`signature.IsDeviceClient`) are outside any catch; a throw reaches `ActionRoute.cs:80-85`'s 400. 480's text: any exception that escapes after the body was read answers the 500 Receiver fault of fixed text. Fix: the same filter as `EP:173` around those calls, answering the 500 Receiver fault, unsigned. Cell: a throwing seam (a PRIVATE fake inside the test file this seat owns; `ActionFakes.cs` stays NOT owned), red on d5a69f97, green after, plus the request-cancellation control (a cancelled token with an `OperationCanceledException` from the seam still propagates).
3. **B I4 (Tuesday adds it; pre-existing, same file): `Signed`'s `catch (Exception)` at `EP:249` is unfiltered**, contrary to `EP:50`'s "a cancellation while this request's token is cancelled propagates". Fix: the same filter. Cell: a seam whose `Sign` throws `OperationCanceledException` with the token cancelled propagates; with the token not cancelled it is the 500 Receiver fault.
4. Words: update only the summary/README lines these three changes falsify (`TY:122-123`, `OP:20-21`, `RD:53-54`, `EP:49-52`, `RD:18` per A Info 2). No other text edits.

## Base, branch, partition
- New lane `<project>/.tools/b2992a-x436`, own clone, branch `b2992a/x436-oxpd1-action-x434-fix` created AT d5a69f97 (so the PR carries X434's commit and the fix commit). If main has moved past 748838db when the seat starts (PR 289, the panel restyle, may land tonight): rebase onto main first; an owned-path conflict is a STOP. Predicted hosted numbers are measured from the actual base the seat uses (X434's hosted total 6216 plus the new cells), never typed from this commission.
- OWNED PATHS: X434's eight (`EP`, `OP`, `TY`, `RD`, `SG`, `SR`, `ET`, `PW`) plus at most ONE new test file under `tests/Datasec.Suite.Adapters.Oxpd1.Agents.Tests/Action/` if the drafter judges `PW` the wrong home. Everything else STOP (`AF`, `src/Datasec.Suite.Server/**`, BACKLOG.md, CLARIFICATIONS, Jira).
- Beside: X435 (kit B2989B, unstamped: `build/release_guard.py`, its test file, `ci.yml`, root `README.md`), R451 (records, not yet drafted: `1_Project_Definition/**`, `BACKLOG.md`), any restyle fix seat on `.tools/b2979a-x428`. 0 shared paths. Heavy slot via heavy.py.
- Nothing wired into any route (Tuesday's reading of C-376, as X434's kit S1). No legal reply changes.

## Rules
Model: Opus. Never open `4_Credentials/` or `3_Access_Keys/`; never `cd`; never type a clock (print `date`); read-only git verbs in any project. Kit read list at most 60 KB by `wc -c`, printed in the report. Questions for Tuesday in the report, each with a default. Reply under 60 words.
