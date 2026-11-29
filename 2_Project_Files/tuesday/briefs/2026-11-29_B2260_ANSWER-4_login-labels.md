# B2260 ANSWER-4 (PUBLISHED by Tuesday; drafted by B2263, reviewed by B2266-2) -- seat X126, lane N2: login labels login-4 to login-9, then green2, the nine mutants, the after reads, Steps 8 and 9

**What this answers.** Your STOP `NEEDS TUESDAY no login label left`. Tuesday's decision as coordinator is to issue a new `az2260.py`. The new copy:
- accepts `login-2` to `login-9`, in order, each once;
- lets each one run only after the previous login's matching logout is PROVEN, meaning:
  - its `.rc` holds `0`; and
  - its argument list was exactly `logout`. For calls made by this copy, that list is the tool's new `logs/<label>.cmd` record. For the three logouts written before that record existed (`logout`, `logout-2`, `logout-3`), it is an empty `.out` AND an empty `.err`. Every other entry on the list answers JSON with rc 0, and only `az logout` leaves both streams empty.
- Plain `login` is unchanged.

Nothing else in the tool changes. `diff` against your current copy (`1b346a32...`) is in `<d>/alt-login4/vs-1b346a32.diff`, 111 lines; against Stamp S8's `ea146851...` it is in `<d>/alt-login4/vs-ea146851.diff`, 115 lines.

**Names:** `<lane>`, `<clone>`, `W`, `AZ <label> -- <args>` and `<d>` exactly as in ANSWER-2 (`<d>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s342/d2263`).

## What the drafter measured (in `<d>`, no az)
- `python3 -I -B '<d>/alt-login4/az2260.py' --selftest`, run with `TMPDIR` set inside `<d>`: `SELFTEST: 48 of 48 PASS`, rc 0 (`<d>/alt-login4/selftest.txt`). That is 36 old checks plus 12 new ones: login-2 before any logout refused; `.cmd` written with the matched arguments; login-2 after a proven logout runs; login-2 twice refused; login-4 before login-3 refused; a logout `.rc` holding 1 refused; a `logout*` label that ran another command refused; login-3 after a proven logout runs; a legacy `logout-3` with a non-empty `.out` refused; a legacy `logout-3` with both streams empty lets login-4 run; `logout-4` without a `.cmd` refused (legacy covers only `logout` to `logout-3`); labels `login-10`, `login-1`, `login-x` refused. The selftest calls only a stub az it writes into its own temporary folder (the header, lines 9 to 11; every login and run call in it passes `az=stub`). `pgrep -fl 'Caskroom/azure-cli'` after it: rc 1.
- Tool mutants: six one-line copies. Five lowered the count: rc-not-checked 45 of 48, cmd-args-not-checked 46, legacy-sizes-ignored 46, order-not-checked 47, any-label-legacy 47. The sixth, no-cmd-written, crashed the selftest with `FileNotFoundError ... logout.cmd`, so no PASS line was printed.
- `list` last line: `LIST: 27 entries (13 what-if, 14 read, 0 write)` (the list is unchanged).
- Against YOUR lane, read only: the new gate's check for `login-4` (earlier login `login-3`, logout `logout-3`) returns `(True, '')`. `logout-3` has rc `0`, `.out` 0 bytes and `.err` 0 bytes; the same holds for `logout` and `logout-2`. Control: the check for `login-5` returns `(False, 'the earlier login login-4 on record (logins run in order)')`.

## REFUSE AT ONCE (before any write; one failing: write it in STATUS and keep your STOP)
1. Stamp slots B1 to B3 below are filled; one reading `____` is a STOP.
2. `shasum -a 256 '<d>/alt-login4/az2260.py'` equals Stamp B1.
3. `ls '<lane>/logs/'` shows `login-3.rc` and `logout-3.rc`, and none of the labels of THE LABELS below (18 names) NOR any of their `-id` twins (`wi-green2-id` and the nine `wi-m...-id`; review B2266-2). One present is a STOP.
4. `pgrep -fl 'Caskroom/azure-cli'` prints nothing (rc 1). If the only line is az's own telemetry sender (`azure/cli/telemetry`, as you met at 22:20), name it in STATUS and run the check again before the login. It must be gone. Control: `pgrep -fl tmux` prints lines.
5. `git -C '<clone>' status --porcelain` shows exactly your 7 staged rows, HEAD `3f9d411a5cf5175e7688c7f988c7fed92a785673`. Your `whatif2260.py` sha256 is `38bd53d0...` and your `checks2260.py` sha256 is `11394c62...`, as your ANSWER-3 section prints them.

## THE LABELS (every one new, each used once, in this order)
| Use | Label |
|---|---|
| login | `login-4` |
| identity | `acct-4` |
| before reads | `inv-before-3`, `dep-before-3` |
| green2 what-if | `wi-green2` (plus the tool's own `wi-green2-id`) |
| the nine mutants, in this order | `wi-mnsgoutdeny`, `wi-mvmsize`, `wi-mnicforwarding`, `wi-mpipidle`, `wi-mdatadisksize`, `wi-mstoragesharedkey`, `wi-mblobsoftdelete`, `wi-mimagesdeny`, `wi-mbackupsdeny` (each plus its `-id`) |
| after reads | `inv-after-3`, `dep-after-3` |
| logout | `logout-4` (ONLY as `AZ logout-4 -- logout`) |
| proof of logout | `acct-after-4` |

`mBootData` gets no what-if: `NOT JUDGED (L1)`, per ANSWER-3.

## THE WORK
**A. The tool (no az).**
1. `mkdir -p '<lane>/_quarantine/2026-11-29_tools-before-answer4'`.
2. `mv -n '<lane>/gate/az2260.py' '<lane>/_quarantine/2026-11-29_tools-before-answer4/az2260.py'`.
3. `cp -n '<d>/alt-login4/az2260.py' '<lane>/gate/az2260.py'`.
4. `shasum -a 256` of it must equal Stamp B1. **This value replaces ANSWER-2's Stamp A2 value for `az2260.py`; the other three A2 values stand.**
5. `--selftest`: `SELFTEST: 48 of 48 PASS`.
6. `list '<lane>'`: last line `LIST: 27 entries (13 what-if, 14 read, 0 write)`.
7. Any other count is `STOPPED: NEEDS TUESDAY`.

**B. The nine mutant sets (no az; before the login, so the login stays short).**
1. For each `m` in the order of THE LABELS, run `W build '<lane>' '<lane>/bicep/bicep' '<clone>' '<lane>/gate/whatif/server.parameters.json' <m>` and expect `BUILD <m>: OK (0 warnings)`. Each mutant comes from the FINAL files in `<clone>`.
2. Then `W edits '<clone>'` and print its last line. PREDICTED `EDITS: 10 of 10 occur once` (`mBootData`'s OLD text is still in `boot.sh`; only its what-if is skipped).
3. A REFUSED build is `STOPPED: NEEDS TUESDAY`, with its line.

**C. Login and before reads (one `az2260.py` call per Bash call).**
1. `python3 -I -B '<lane>/gate/az2260.py' login '<lane>' login-4`: expect `RC 0` and `SECRET-IN-OUTPUT: stdout 0, stderr 0`. A `REFUSED` line is a STOP, never another label.
2. `AZ acct-4 -- account show`: by program, `tenantId` = `ec01829b-fdcb-4503-9834-eb2ffbd99169`, `id` = SUB and `user.type` = `servicePrincipal`. Another value: logout as in E, then STOP.
3. `AZ inv-before-3 -- resource list --resource-group oxpd2-dev-rg --subscription a6b8fe11-d1b5-4293-8727-b34aba08a705`, then `W inventory '<lane>' inv-before-3`. PREDICTED `INVENTORY inv-before-3: PASS (11 listed, 11 expected, rc 0)`. A FAIL: logout, then `STOPPED: NEEDS TUESDAY group changed`.
4. `AZ dep-before-3 -- deployment group list --resource-group oxpd2-dev-rg --subscription a6b8fe11-d1b5-4293-8727-b34aba08a705`: rc 0, PREDICTED 0 rows.

**D. Green2 and the mutants.**
1. `AZ wi-green2 -- ` followed by the `green2` entry of the list, token for token. Expect `IDENTITY: PASS`, and two `INPUT sha256` lines equal to green2's `main.json` (`1b038e5a...`) and its `parameters.json`.
2. Then `W judge '<lane>' wi-green2 green2`, its output WHOLE into STATUS.
   - **PASS:** go on to step 3.
   - **Any other `PIN-ABSENT`, or a FAIL on the eleven:** the after reads and logout (E), then `STOPPED: NEEDS TUESDAY` (ANSWER-3: never another pin moved without an answer).
   - **A FAIL on a value of your new resources:** the kit's convergence form, `green3` / `wi-green3`, with the edit logged in `<lane>/convergence.md`. `green3` FAIL: E, then STOP.
3. The nine mutants, in order, run whatever the earlier ones show (each is a read): `AZ wi-<m> -- ` followed by the `<m>` entry, then `W judge '<lane>' wi-<m> <m>`.
4. Print `MUTANTS: <p> of 9 MATCH` and `mBootData: NOT JUDGED (L1)`.
5. Any FAIL: finish the rest, run E, then `STOPPED: NEEDS TUESDAY mutant <m> did not match: <its rows>`.

**E. After reads and logout (always, also after a STOP in C2 to D; but a REFUSED or failed C1 login is a STOP with NO further az call: E is never run logged out, review B2266-2).**
1. `AZ inv-after-3 -- resource list ...`, then `W same '<lane>' inv-before-3 inv-after-3`: PREDICTED `SAME inv-before-3 inv-after-3: PASS (11 rows and 11 rows)`.
2. `AZ dep-after-3 -- deployment group list ...`, then `W same '<lane>' dep-before-3 dep-after-3` (PASS PREDICTED). A FAIL means what-if left a deployment record: name it; removing it is not yours.
3. `AZ logout-4 -- logout`: rc 0. Then by program, `<lane>/logs/logout-4.cmd` must read `{"args": ["logout"]}`.
4. `AZ acct-after-4 -- account show`: rc 1, and `/usr/bin/grep -c -F 'az login' '<lane>/logs/acct-after-4.err'` prints 1. Control: `acct-4.rc` holds 0.
5. `pgrep -fl 'Caskroom/azure-cli'`. Name a telemetry sender if one shows; never stop it.

**F. Then your kit's Steps 8 and 9 as written** (the checks on the final tree and set, with `checks2260.py` on `green2` (or `green3`) at the new counts `CHECKS: 11 of 11 PASS` and `CONTROLS: 37 of 37 FIRED`; words; gitleaks with its control; `repo_rules.py`; `build/tests`; commit; the neutral-name scan; the rebase check; push; read-back; hosted run).
- `<lane>/final-set.txt` names `green2` (or `green3`).
- The kit's HARD STOP (S7, 03:30 AEDT 2026-11-30) and its push-by time stand.
- The context band stands: at about 70% start no new part; at about 75% write `2026-11-29_B2260_HANDOVER.md`.

## HOLDS
Every HOLD of ANSWER-2 and ANSWER-3 stands, among them:
- a `logout*` label ONLY as `-- logout`;
- E1 or E2 only, never both;
- the README known-difference line for D7's tag names;
- never another pin moved without an answer.

In addition:
- no edit of the new `az2260.py` after the copy;
- no login label but `login-4` in this answer. A further login (`login-5`, after a proven `logout-4`) needs a Tuesday answer naming its labels.
- Never delete: quarantine with `mv -n`.
- Every STATUS rewrite: build and encode the whole new content first, write it to a temp file beside the target, `os.replace`, then `cmp` the prefix against a before-copy.
- One `az2260.py` call per Bash call.
- No `cd`.
- No message to any human.

## Stamp
- (B1) TOOL-SHA (`<d>/alt-login4/az2260.py`, as Tuesday prints it with `shasum -a 256` just before this stamp): 8f80e45a32a4de05b7d9e40b0e7ce96d6b8379f84c9d4c8484542a4d7dfd3006 (printed 22:31, equal for the source and Tuesday's scratch copy).
- (B2) SELFTEST-SEEN (Tuesday's own run of that copy's `--selftest`, last line and where it ran): `SELFTEST: 48 of 48 PASS`, rc 0, run at 22:32 on a copy in `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s342/st2260/` with `TMPDIR` there (the header's lines 9-11 say it runs a STUB az only); `pgrep -fl 'Caskroom/azure-cli'` afterwards rc 1.
- (B3) REVIEW (the review of this tool change, its verdict line, or "none"): `REVIEW B2266-2: GO WITH FINDINGS` (`tuesday/briefs/2026-11-29_B2266_verify/VERDICT-2.md`): 0 Blocker, 0 Major, 3 Minor (the selftest crashes rather than counts on a no-.cmd mutant, fails closed; the two wording gaps fixed in this published copy, C1 and REFUSE 3), 5 Info.

READ-WHOLE-BY-TUESDAY: DONE s342 2026-11-29 22:32:28 +1100
