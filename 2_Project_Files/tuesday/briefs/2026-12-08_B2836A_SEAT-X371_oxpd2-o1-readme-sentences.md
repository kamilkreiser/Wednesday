From Tuesday, Datasec / OXPd_2. **STATUS is the channel**; a question is a last line `STOPPED: NEEDS TUESDAY <one question>`. **Seat X371 (kit B2836A): README sentences, BACKLOG 404, 408 (README side), 412, 414, 416 and 310's verb sentence.** One commit, two READMEs, no code. Gate **G2** (docs). Model `claude-opus-5-5` (`<project>/CLAUDE.md:7`, every agent on the newest Opus; row C2, `fleet/specs/model-routing.md:92`, says Sonnet: Q1). Marks: MEASURED, DERIVED, RELAYED, PREDICTED. **R6 is frozen; the drafter ran nothing in this project and no STOP check on a real output (a failure traceable to this wording is a `STOPPED: NEEDS TUESDAY` question).**

## WHY (lines MEASURED at main 36cfa7e3 by GET; `SV` = `src/Datasec.Suite.Server`, `SR` = `SV/README.md`, `OR` = `src/Datasec.Suite.Onboarding/README.md`)
- **404** (`<project>/BACKLOG.md:3186`): `SR:468` reads `another 4xx or any other refusal refused`; 408 and 416 are NotConfirmed in code (`SV/Panel/ScanRoutes.cs:164`-`:165`, `:176`).
- **408** (`BACKLOG.md:3214`, README side): `SR:271` says an unreadable store answers 503; only the store's own exception is wrapped (`SV/Oxpd1/SecretStorePanelKeyStore.cs:69`) and StoreFailed (`SV/Oxpd1/PanelSignIn.cs:298`); any other type is 500 (RELAYED, gate F5). `SR:291` says "as there".
- **412** (`BACKLOG.md:3242`): with a record the table's `PanelKeySha256` is not read (`SR:270`); `SR:709`-`:710` and `OR:116` (K4) do not say what that does to the hand-placed key; `hand-placed` reads 0 in both (control `hand`: 70 and 2).
- **414** (`BACKLOG.md:3256`): `SR:719` "never printed, logged or stored"; `SR:724` refusals omit the empty UUID (`SV/Oxpd1/Oxpd1EnrolPanelKeyVerb.cs:79`) and a white-space-only title (`:85`).
- **416** (`BACKLOG.md:3270`): `ScanOptionRoutes|PanelJobDraft|PanelDeviceOptions` on 0 lines of `SR` (control `ScanResultRoutes` 2). Source: `SV/Panel/ScanOptionRoutes.cs:8`-`:24`; paths `src/Datasec.Suite.Panel/Apps/Common/CommonPaths.cs:51`-`:78`.
- **310** (sentence only; `BACKLOG.md:2432`): `SR:680` says no verb prints the serial, but `secret-put` prints the name it stored (`SR:684`), and an admin secret name holds the serial by convention (RELAYED, PR 162 review). Kit B2836C gives the verb's summary the SAME exception.

## THE RULES TO BUILD (CLOSED; a sentence beyond these is a STOP question)
1. **404** in `SR:468`: name 408 (a time-out) and 416 (a range not taken) that end the upload after its retries as not confirmed, before "another 4xx ... refused".
2. **408** in `SR:271`: the store's own failure (read or decrypt) answers `503` TryLater as now; a failure of any other type (for example a store disposed at shutdown) is `500`, also nothing started and no fall back. `SR:291` unchanged.
3. **414**: `SR:719`: never printed or logged, and never stored by the host (the device holds it, as intended). `SR:724`: `button id` also the empty UUID; `button title` also white space only.
4. **412**: one sentence near `SR:710` AND one in `OR:116` (K4): once a record exists the table's hash stops counting, so a plan without `--rotate` on a new button id leaves the hand-placed key's button unable to prove the device until the new button is pressed; re-enrol a working button with `--rotate` over its own id.
5. **416**: ONE new bullet after `SR:472`, in the form of the scan-result bullet (`SR:461`-`:472`): the paths (`GET /panel/{onedrive,sharepoint,teams}/scan-options` with no query or one `group` and a `page`; `GET` and `POST .../scan-option`; `POST .../scan-options/reset`), the checks in the summary's order, the draft by the session's own id (`404` NotFound without one), the device read (one profile and one defaults read until a pair succeeds; failed or no row: `503` TryLater), the `400` General answers, `303` after a POST, nothing logged or sent but the two reads. No fact beyond the two sources.
6. **310, FROZEN** (replace the words from `never prints a value` to `the serial;` on `SR:680`, re-flowed to the paragraph's width): `never prints a value, a hash, a password, a pin, a path or the serial, but for one exception: secret-put prints the name it stored, and an admin secret name may hold a serial (the device table's names do by convention);`

## PLACES
**BASE** = S2's main. `<project>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2`; `<lane>` = `<project>/.tools/b2836a-x371`; `<clone>` = `<lane>/clone`; `<src>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s487/d2830/kit-tools-a` (READ-ONLY; copy exactly `clone.py`, `heavy.py`, `hosted3.py`, `words.py`); `<briefs>` = `<project>/1_Project_Definition/Briefs`. Branch `b2836a/x371-readme-sentences`, push only it; Tuesday squash-lands (`<project>/CLAUDE.md:82`). Never `cd`.

## OWNED PATHS
Property: `git diff --name-status --no-renames <BASE>` lists exactly `src/Datasec.Suite.Onboarding/README.md` and `src/Datasec.Suite.Server/README.md`, each `M`. Written to `<lane>/gate/owned_x371.txt` at Step 1. Any other path: STOP.

## REFUSE AT ONCE (Step 0, before `<lane>` exists)
A Stamp slot unfilled or the last line not `READ-WHOLE-BY-TUESDAY: DONE`; a `<src>` file's sha256 not as S6; `<lane>` exists; `matching-refs/heads/b2836a` by GET not 0 (control `heads/b2827` 1); `<project>/.tools/dotnet/dotnet --version` not 10.0.404; an OXPd2 pane S3 does not allow; an `x371` name in `<briefs>` (your STATUS and kit copy excepted).

## THE WORK
0. FIRST line of `<briefs>/2026-12-08_B2836A_X371_STATUS.md`: `PROGRESS B2836A-X371: PENDING`, within 5 minutes; REFUSE AT ONCE; `cp -n` this kit into `<briefs>`, `cmp`. Each step APPENDS `WORKING: Step <n> <what> <clock>` (`date`, same command).
1. **Setup, PRIOR WORK, BASE.** `<lane>/{logs,scratch,_quarantine/locks,dotnet-home,gate}`; `cp` the four tools; `owned_x371.txt` and `commit-message-x371.txt` (subject `Server and Onboarding READMEs: scan options routes, store failures, enrolment refusals, the table hash`; body: BACKLOG 404, 408, 412, 414, 416, 310's sentence), sha256 in STATUS; `clone.py '<clone>' seat`; `switch -c` at S2. PRIOR WORK: `git grep -c -E 'hand-placed|ScanOptionRoutes' -- SR OR` (paths spelled out) prints nothing (control `git grep -c -F 'another 4xx' -- SR` prints 1); any open PR whose files hold an owned path (GET): STOP. Re-print every WHY line by `grep -n` at BASE (moved: correct it; gone: STOP). Read the READ LIST. BASE (HEAVY): locked restore, build, the Server test executable whole; its Total (0: STOP).
2. **The change.** Rules 1-6 (Edit tool); `git diff --stat` 2 files; R6's sentence `grep -c -F` 1 in `SR`; `ScanOptionRoutes` 1 or more.
3. **No tests, no mutants** (NOT RUN says so).
4. **Chain** (every restore/build/publish `CI=true`, `-p:NuGetAudit=false`; restore `--locked-mode`): `git add` the 2 by name; OWNED PATHS; lock files equal BASE; whole solution `failed: 0` (`TIMEOUT=1800`); the four `ci.yml` publishes with `release_guard.py`; `unittest` 162; `repo_rules.py .` count = S2's rules count.
5. **CHECKS:** OWNED PATHS by program (plant `SV/Panel/ScanRoutes.cs`: fires; quarantine); `gitleaks git --staged` clean (planted `ghp_` control finds 1); `words.py` on added lines and message (`--control` prints `CONTROL FIRED: 13 of 13`); non-ASCII bytes ADDED 0 (planted `\xc3\xbc` counts 1); CodeQL NOT RUN.
6. **Commit, MOVED-MAIN, push, hosted.** ONE commit `-F '<lane>/gate/commit-message-x371.txt'`, the repo's configured identity only (never `git -c user.*`, `GIT_AUTHOR_*`, `GIT_COMMITTER_*`); print `git log --format='%h %ae | %ce' -1`. GET main; moved with an owned path changed: STOP; else fetch, rebase (conflict: abort, STOP), Step 4, then `STOPPED: NEEDS TUESDAY main moved to <sha40>: hosted numbers?`. Push by sha, no force. `hosted3.py <sha40> '<lane>/logs/hosted' --wait --total <S2 total> --rules <Step 4's count> --skipped-linux 4 --skipped-windows 21 --unit 162 --floor 162 --hardened-scan --guard-linux 48 --guard-windows 49` (drafter's run at 36cfa7e3, push run 48042218740: PASS, total 5858, rules 1169). Red: STOP, never re-run.
7. **CONTEXT:** ~70% no new step; ~75% stop safely, `<briefs>/2026-12-08_B2836A_X371_HANDOVER.md`, last line `HANDOVER B2836A-X371: next <step> | done <steps>`.
8. STATUS: a section per step, PRIOR WORK, READ LIST, 247, 204, DEVIATIONS, NOT RUN, FOR RECORDS (404, 408, 412, 414, 416 close on landing; 310 closes with kit B2836C). **LAST LINE:** `READY B2836A-X371: <sha40>` (`tuesday/tools/status_watch.sh:56` matches `"READY B"[0-9]*`) | `STOPPED: NEEDS TUESDAY <q>` | `BLOCKED: <reason>` | the HANDOVER line.

## READ LIST (lines at 36cfa7e3)
`<project>/CLAUDE.md`; `BACKLOG.md` 2432-2440 and 3186-3283; `SR` 255-300, 455-480, 672-735; `OR` 100-125; `ScanOptionRoutes.cs` 1-30; `CommonPaths.cs` 45-115; `ScanRoutes.cs` 160-180; `Oxpd1EnrolPanelKeyVerb.cs` 70-90. About 70 KB with this kit (DERIVED).

## HEAVY, PARTITION, HOLDS
ONE OXPd slot via `<lane>/gate/heavy.py`, a new label per job; a wait is not a refuse; never move another lane's lock; a restore error but NU1900: STOP. RECORDED locally: 247 (a `Datasec.Suite.Server.Tests` cell at its 120 s bound, CELL-WATCH `step start`) and 204 (a lone red of `ContextTests.N08`, `.N14`, `ScanTests.S08`, `.S11`, `WriteTests.W05`, Lab `Oxpd1WriteTests.V04`, `Assert.Single() Failure: The collection was empty` or a `TimedOut`/`Answered` mismatch); any hosted red is a STOP.
**Partition** (drafter's `partition2836.py`: `PARTITION: 0 shared paths`; `SR` planted into X370's set FIRED): no path of X359-X361, X366-X370, N226, PR 242, B2836B-E (X366 owns the Panel and Hub READMEs). X367 changes K6: leave `OR:118`.
A READY without `## PRIOR WORK` is returned. No message to a human; no Jira; never skip a failure; never delete (quarantine); no B-number, seat id or name in the repo; STATUS and HANDOVER whole to a temp file, then `os.replace`. **No history.md entry, even at wrap: STATUS only.**

## Questions with defaults
Q1 model: (a) Opus by the project's rule; (b) Sonnet by the commission. Q2 416 also adds a routes-table row near `SR:69`: (a) no, one bullet only; (b) yes.

## Stamp
- (S1) STAMP: ____
- (S2) BASE (and hosted total and rules count if main moved): ____
- (S3) PANES AND SLOT: ____
- (S4) Q-ANSWERS: ____
- (S5) MODEL-AND-LEVEL: ____
- (S6) TOOLS-SHA (`<src>` files): ____
- (S7) HARD-STOP (start, push-by, READY-by, stop): ____

**Launch (Tuesday), after the Stamp:** `bash /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/launch_when_cool.sh Datasec/OXPd2-X371 "CLAUDE_CONFIG_DIR=/Volumes/Datasec_DEV/TUESDAY/4_Credentials/.claude BRIEF_SEAT_LEVEL=opus bash '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/brief_seat.sh' '/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2' '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-08_B2836A_SEAT-X371_oxpd2-o1-readme-sentences.md'"`

READ-WHOLE-BY-TUESDAY: ____
