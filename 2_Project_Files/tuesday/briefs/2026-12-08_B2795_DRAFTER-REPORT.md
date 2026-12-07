STARTABLE: YES (after the Stamp; G2 expected; Tuesday adds the launch line)

# B2795 drafter report: OXPd lane OXG (item 306), seat X344

**BLUF.** Kit `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-08_B2795_SEAT-X344_oxpd2-oxg-4xx-notheld-cells-306.md` is 10239 B (10 KB = 10240: no room left). Sidecar `.measured` 21 of 21, `stamp_check.py` rc 0. X344 is free (`ls Briefs | grep -i -c x344` printed 0, control `x342` 2). BASE is main `5b775470ab57fa94951b0c9cca9432f8ea12e201` (GET 05:35; it is X341's squash, 13 files, 0 in the owned folders). One open PR, 235 (X342, 3 Adapters.Oxpd1 files). Nothing was built, compiled or run.

Change (5 files, all M): wording in `SharePointFiles.cs` and `Oxpd1CredentialedOnboarding.cs` (comment lines only), two READMEs (SharePoint, Graph), and one new theory UR11 (8 rows) with a rig option in `ReconcileTests.cs`. Four frozen mutants; `mutants_c3.py --list` printed `LIST: 4 mutants, 1 suites, 2 cells`; each OLD text occurs once at BASE (1, 1, 1, 1).

## Item 306, part by part at BASE (BACKLOG.md:2398-2404 read on disk, `[ ]`)
No commit after the landing `95448d0c` touched `src/Datasec.Suite.SharePoint`, `src/Datasec.Suite.Graph` or their test folders (GET `commits?path=`, 5 paths). `Oxpd1CredentialedOnboarding.cs` changed once since (`c69b8f11`, one summary line about its caller: unrelated). All parts hold:
1. 4xx on a status read after an unknown piece: `GraphClient.cs:285` makes it `HttpStatus`; `SharePointFiles.cs:219` finds only for 5xx and 408; the summary `:211-213` and README `:72`, `:128` say "refusal of a piece". STILL TRUE.
2. NotHeld: the enum names three states; code `:155` gives it for FOUR (PresentBefore, WouldWrite, NotWritten, NotTried: 4 of the 6 `ManifestState` members). The item's "five" does not match BASE (measured 4). Describes the run's record, not the store. STILL TRUE.
3. Transport and Throttled arms and the 408 term: the rig's status read is always 404 (`ReconcileTests.cs:485-487`), so pieces end `UploadSessionGone` (DERIVED). STILL TRUE. The Timeout arm also has no cell and still gets none (a 100 s attempt time-out): recorded in the kit.
Dropped: none.

## Lock and slot
One OXPd heavy slot through `heavy.py` (byte copy of X342's; sha256 `df9add82...`). `heavy-slots` read `2\n` by `od -c`; `ls -d wave1-heavy.lock.d*` matched nothing at 05:35, so both slots are free. X343 (UPSD-C) and X344 may hold one each; heavy.py grants the lowest free.

## Disjointness (`s481/d2795/disjoint2795.py`, output `disjoint2795.out`)
- X344: 5 rows, all present at BASE, all pass the folder-prefix property (prefixes end in `/`, so `Panel.SharePoint.Tests` is not mine).
- UPSD-C (B2794 commission's three paths, resolved at BASE: `src/Datasec.Suite.Panel/Apps/UniversalPrint/HeldJobsPage.cs`, `tests/Datasec.Suite.Panel.UniversalPrint.Tests/UniversalPrintPageTests.cs`, `src/Datasec.Suite.Panel/Apps/UniversalPrint/README.md`): overlap 0 both directions. The B2794 drafter had written no `owned_x343.txt` yet, so **Tuesday re-runs the program at stamp against the real list.**
- PR 235: overlap 0. X339's landed list (not live): overlap 0; its Onboarding README and Onboarding.Tests rows are outside X344's.
- Controls FIRED: planting my first row into UPSD-C gives 1; planting an unlisted `Graph.Tests` file gives 1; `Onboarding/README.md` and `Panel.SharePoint.Tests` give 0 as designed.

## X332 and the S4 quote
X332's S4 (`2026-12-08_B2758B_SEAT-X332_oxpd2-m577-phone-signin-window.md`, line 79), quoted: "ALLOWED beside: a pane named Datasec/OXPd2-X<n> or Datasec/OXPd2-R<n> that Tuesday launches after this stamp as a build or records seat; Tuesday launches no seat that runs azbridge, touches the M577 or deploys the server before WEND. Any other pane holding OXPd2 is a REFUSE." Window: W0 10:48, WEND 11:45 (its S7). `Datasec/OXPd2-X344` matches the name pattern; the kit runs no azbridge, printer, server deploy or live-tenant call (cells use a fake). Allowed, provided Tuesday launches it after X332's stamp.

**Launch-order trap for Tuesday:** X342's S3 (stamped earlier) lists only X341, X332 and R<n> as allowed beside it, and says any other OXPd2 pane is a REFUSE at its Step 0. If X342 has not started when X343 or X344 launches, it will refuse. X342's PR 235 is open and its gate B2793 is commissioned, so it has probably finished; if not, launch X344 after it, or write X342 an ANSWER.

## Read list
`s481/d2795/readbytes2795.py` (control: CLAUDE.md read whole 12166 = `wc -c`): ranges 66953 B; with the kit about 77 KB. Under 250 KB; no file is read whole except CLAUDE.md.

## Gate tier and hosted numbers
G2 expected. The kit makes any non-comment changed `src/` `.cs` line a STOP and gives a program (control planted, must fire). Hosted numbers at BASE by GET (check-runs of `5b775470`, 7 runs, all success; job logs linux 146875387930, windows 146875387639, rules 146875387838): total 5750 (both legs), skipped 4 / 21, guards 48 / 46 oxpd1 / 49 / 47 oxpd1, `RULES: clean (1165 files)`, `ran 162, floor 162`. Kit's `--total 5758` = 5750 + 8 UR11 rows (DERIVED). **If PR 235 lands first** its 4 rows make main 5754 and the kit's number 5762 (PREDICTED): put the post-landing sha and numbers in S2, or the kit stops as designed (moved main).

`status_watch.sh:56` holds `"READY B"[0-9]*`; a `case` run in bash on `READY B2795-X344: <40 hex>` matched; control `READY: x` did not.

## Questions (each with a default)
- **Q1 (4xx after an unknown piece):** default (a) word it (G2); (b) treat a 4xx status read as unknown and find (a `src` behaviour change, G1; Graph's real answer is UNMEASURED).
- **Q2 (WouldWrite NotHeld):** default (a) wording only; (b) a cell in `Onboarding.Tests`, a widening beyond the commission's owned paths.
- **Q3 (kit at the size limit):** default accept 10239 B; I cut the context-band paragraph to one line and dropped the sequence-of-sections detail to fit.
- **Q4 (Stamp):** the `Stamp` has seven slots; S6 needs the sha256 of the 8 `<src>` files (see below).

## Tools (`<src>` = `s481/d2795/kit-tools`; list in `s481/d2795/tools_sha256.txt`)
Byte copies (`cmp` equal) of X342's `clone.py`, `heavy.py`, `hosted3.py`, `mutants_c3.py`, `words.py`; new `owned_x344.txt` (`ade8dad2...`), `mutants_x344_frozen.json` (`1d4279f6...`), `commit-message-x344.txt` (`9d6998fa...`). `words.py` printed `WORDS: clean (1 files)` on the message; control `CONTROL FIRED: 13 of 13`. The commit message carries the Co-Authored-By line the X342 message carries.

## Chain inputs (each produced earlier or present at BASE)
| Step | Needs | From |
|---|---|---|
| 1 | `<src>`, origin, S2 | BASE |
| 1 | clone and T0 | Step 1 |
| 2 | the json, the clone | Steps 1 and `<src>` |
| 3 | the clone, T0 | Steps 1 |
| 4 | the green tree, the json copy, `keep` | Steps 2, 3 and Step 4 itself |
| 5 | the 5 AFTER hashes | Step 3 |
| 6 | the staged tree, the message | Step 5, `<src>` |
| 7 | the commit, `hosted3.py` | Steps 5-6, `<src>` |

## UNMEASURED / never run
- Nothing was built, compiled or tested. The UR11 body, the rig edit, the mutants' NEW text (each applied only in text), T0, "T0 + 8" and every row-level red set are PREDICTED from reading `GraphClient.cs:198-308`. In particular the status-read-throws row ends `Transport` after one retry (`:292`) and 408 ends `HttpStatus` 408 by the same path (DERIVED, not run).
- No STOP-severity check of the kit was run on a prototype output (the comment-only diff check and the owned-path check are specified, controls named, never run).
- `hosted3.py` was not run; its numbers are from job logs by GET.
- No gitleaks, no CodeQL.
- Whether Graph answers a session status read with a 4xx at all.
- Whether the `Throttled` arm of `LeavesUnknown` is reached with a real `Retry-After` (the rig has no header).

## Outside the fences
- Writes: this report, the kit and its `.measured`, and `fleet/state/s481/d2795/` (tarball `ox.tar.gz` and `src/` with a key-path exclusion on extraction, job logs, tools, programs, `pr235.files`).
- `gh api -X GET` only, under OXPd's `GH_CONFIG_DIR` (main ref, open PRs, commits by path, compare, PR 235 files, check-runs, job logs, tarball). No file under `4_Credentials` or `3_Access_Keys` was opened.
- Git: one read, `log -1` in OXPd's checkout; a tmux pane list (`list-panes -a`) shows `%0 TUESDAY` only (the two others unnamed).
- No `cd`, no build, no `decision_queue.sh`, no Jira, no mail.
