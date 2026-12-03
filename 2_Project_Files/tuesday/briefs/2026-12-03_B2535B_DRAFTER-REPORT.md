STARTABLE: YES (kit B2535B1 / seat X219, OXPd owed 268 + 277 (first finding) + 271, one branch, one commit, 12 modified files; after Tuesday's stamp S1 to S8, and landing only after X211 has pushed)

# B2535 lane B: drafter report (read-only drafter, Opus, for Tuesday s370)

Clocks by `date`: first `Thu  3 Dec 2026 11:23:20 AEDT`, last before this report `11:42:18 AEDT`. Scratch `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s370/d2535B/` (`base/` = the tarball of OXPd main `d4b212aa`, 1027 files; `pointers.txt`; `partition2.py`; `measure.py`; `seat-tools/`; `hosted/` empty logs).

**Kit:** `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-03_B2535B1_SEAT-X219_oxpd2-library-owed-268-271-277.md` (+ `.measured`, 156 lines). **Seat number X219:** `ls tuesday/briefs | grep -o -i 'SEAT-X[0-9]*' | sort -t X -k2 -n -u | tail` printed X218 as the newest at 11:36:16; re-listed at 11:40:19 after writing: the only `SEAT-X219` file is this kit, and B2534 had written only its commission (no kit). If B2534 also takes X219 before the stamp, one of the two must be renumbered (Tuesday's call).

## BLUF
- **One kit, not three** (my call, Q-B1): the three items sit in four disjoint library folders (Graph + OneDrive, SharePoint, Onboarding) that no live lane owns; together they are 12 modified files and 12 new cases (size M), so one gate (G2 on Opus) and one hosted run cover them.
- **All three items are MEASURED open at main `d4b212aa`:** `GraphClient.cs:500-502` (no token check before `NewTokenAsync`; the file has 2 `ThrowIfCancellationRequested`, at `:463` and `:598`); `MyDriveFiles.cs:209` sends with no check in `FetchAsync` (0 `ThrowIfCancellationRequested` in the file); `SharePointFiles.cs:181` `catch (GraphCallException)` with no filter; `Oxpd1CredentialedOnboarding.cs:154` returns `Kept` for an agent row never written.
- **Where the commission differs from the code (the project wins):** the commission's default name for the undo's new state, `NotIssued`, ALREADY EXISTS (`Oxpd1CredentialedOnboarding.cs:10`, "None was issued: the run was not executed"), and would be untrue for a refused agent (a credential was issued, then forgotten). The kit adds a NEW state named **`NotHeld`** (D4); Q-B3 holds the reuse alternative.
- **No product-owner ruling or new word is needed** for any item: each is a library rule with no caller; owed 277's condition reads "fixed or accepted by the product owner": this round fixes the first finding. Owed 277's second finding (the find's visibility after a lost answer) needs a tenant and is left out, named.
- **Partition: 0** (MEASURED, below). One ordering constraint from the other side: X211's rebase rule STOPs it on any change under `src/Datasec.Suite.Graph/**` before its first push, so this lane must land after X211 has pushed.

## Facts re-measured (instrument; control)
| Fact | Instrument | Result | Control |
|---|---|---|---|
| OXPd main | `gh api -X GET git/ref/heads/main` 11:23:52 | `d4b212aa78225eded6ff12fcd648bd47ba214a58` (PR 149) | commits list: 12 rows, newest d4b212aa |
| Open PRs | `pulls?state=open` | 0 | closed list printed 12 rows (138 to 149) |
| BASE checks | `commits/d4b212aa/check-runs` | 7 of 7 completed success | (names: Analyze x3, linux, windows, rules, secret-scan) |
| Tree | tarball of BASE | 1027 files; 0 paths matching certificates, /keys/, .key, .pem | `tar -tzf` 1276 entries |
| Later commits in the 8 folders | `commits?sha=<BASE>&path=<folder>` | newest: Graph 82f12898 (PR 122), OneDrive 171e1be4, SharePoint 5b5e10cd (PR 129), Onboarding 41a465f8 (PR 125), tests the same | 3 rows each |
| Owed items | `sed -n` of `<project>/BACKLOG.md` (file time 02:10:12) | 268 `:2042` (proposal `:2045`), 271 `:2063` (`:2066`), 277 `:2105` (`:2108`), each `[ ]` | `grep -n -F` of each proposal text: 1 line each |
| Every `file:line` of the kit | `grep -n -F` over `<d>/base` into `<d>/pointers.txt` (clock 11:35:59) | 33 pointers printed | each a positive hit |
| Labels C05, F14, UR10, QC10, QC11 | `grep -c` over the four test folders | 0 each | `C04` 1, `F13` 1, `QC09` 1 |
| Cell census | indented `[Fact`/`[Theory`/`[InlineData(` per test folder | Graph 84/17/62 (+7 MemberData), OneDrive 12/13/82, SharePoint 8/18/71, Onboarding 30/23/83 | column-1 count 0 in each |
| `NotIssued` | `grep -r -c -F` over `src/Datasec.Suite.Onboarding` | `.cs` 2, `README.md` 1 | `NotHeld` 0 |
| Partition | `partition2.py` over each live kit's `## THE OWNED PATHS` (legend expanded) | X211 9 paths, X214 15, X215 16, X216 10, X217 9: intersection 0 each, **total 0** | planted `tests/Datasec.Suite.SharePoint.Tests/ReconcileTests.cs` -> 1 |
| Live panes | `tmux list-panes -a -F '#{pane_id} #{@cockpit_name}'` 11:27 | OXPd2-X211, -X214, -X215, -X216, -X217 | — |
| Live STATUS last lines | `tail -1` of each `_X21x_STATUS.md` | X211 `WORKING: Step 5 mutant run running` (10:52); X214 Step 4 next; X215 Step 1 done; X216 Step 2; X217 Step 5 | — |
| heavy-slots | `od -c` | `2` and a line feed | — |
| Tools | `shasum -a 256` of the five copies | each equal to kit X211's list | — |
| CI lines | `grep -n` over `ci.yml` at BASE | `:8`, `:41`, `:43`, `:46`, `:49`, `:79`..`:120`, `FLOOR=146` `:253`, `repo_rules` `:260` | — |
| Model / gate rows | `grep -n` / `sed -n` | `models_latest.json:17` `claude-opus-5-5`; `model-routing.md:92` C2, `:108` G1, `:109` G2 | — |
| stamp_check | `stamp_check.py <kit>` | **156 claims, 156 measured, 0 not measured; rc 0** | `--init` first wrote 153 TODO (before one added line) |

## D-decisions (all Tuesday's, each a Q at the stamp)
- D1 Graph: `cancellationToken.ThrowIfCancellationRequested();` between `:501` and `:502`; the summary and README say "before the one refresh after a 401".
- D2 OneDrive: the same check as the first statement of `FetchAsync`; one summary and one README sentence.
- D3 SharePoint: `catch (GraphCallException failure) when (LeavesUnknown(failure))`; unknown = Timeout, Transport, UploadSessionGone, Throttled, HttpStatus 5xx or 408 (the item's own list plus 408); every other failure leaves with no find. README bullet and Limits reworded; the stale-absent bullet untouched.
- D4/D5 Onboarding: new enum member `NotHeld`; the undo returns it (with no `Forget`) when the manifest's agent row is neither Written nor MayBeWritten; `Kept`/`Forgotten` paths unchanged.
- D6 Onboarding README: C5 gains the password-lifetime sentence, C6 the `NotHeld` clause, a new C7 (the throwing store, pinned), two Limits bullets.
- Cells: C05, F14 (with a file-local `CancelAtEndStream`), UR10 (5 rows, one new `PutAnswer.Refused` and one optional rig argument), QC10 (2 rows), QC11 (3 rows, a PIN of BASE). 11 mutants over 4 suites.

## Q-questions for Tuesday (each with its default, as in the kit)
- Q-B1 one kit or three: **one**.
- Q-B2 which failures of the pieces are unknown: **the item's list + 408**; MalformedResponse, ResponseTooLarge, UploadNoProgress, 416-past-retries leave with no find.
- Q-B3 the undo's state: **new `NotHeld`** (the commission's `NotIssued` is taken).
- Q-B4 throwing store: **pin and name (C7), no behaviour change**.
- Q-B5 password type: **README only** (a type change crosses into the Agents library and the OXPd 1.x client).
- Q-B6 gate/model: **Opus builder (`<project>/CLAUDE.md:7`), ONE G2 gate on Opus 5.5** (row G2 `:109`, Opus "1st if the follow-up's mechanism sits on a G1 surface": a callback credential and an upload that adopts a file). If Tuesday reads the credential path as a G1 surface, the gate is G1 on the same model; nothing else in the kit changes.
- Q-B7 names/window: X219, branch `b2535b/x219-library-owed`, READY Step 0 + 240.

## Chain inputs (DRAFTER_RULES, measured literals rule 4)
| Step | Inputs | Produced by or present at |
|---|---|---|
| 0 | the kit, Stamp S1 to S8 | Tuesday's stamp |
| 1 | `<src>` (five tools, at drafting) and `heavy.py` (S8); the origin; S2's hosted numbers | the drafter's scratch; Tuesday; GitHub; the stamp |
| 2 | the files at BASE | Step 1's clone |
| 3 | THE DECISIONS; the reading | the kit; Step 2 |
| 4 | the restored, built BASE; the seat's files; the four BASE blobs; empty `<lane>/keep-compile` | Steps 1, 3; `git show` |
| 5 | a compiled tree; `mutants_x219.json`; `<lane>/keep` made in Step 5 | Steps 3, 4 |
| 6 | the green tree | Step 5 |
| 7 | the staged tree; `words.py`; the message file | Steps 6, 1, a file written before Step 7 |
| 8 | the commit; `origin/main`; `hosted3.py`; S2's numbers | Steps 7, 1; the stamp |

## UNMEASURED / NEVER RUN (said so in the kit)
- **BASE's hosted job logs were NOT read:** `gh api -X GET actions/jobs/143872762577/logs` answered HTTP 404 (the first call, without `--allow-escape-sequences`, wrote 0 bytes); the windows job's log GET did not finish within 120 s and was stopped. So total, skipped, guard and rules numbers at `d4b212aa` are left to **Stamp S2** (the kit's Step 8 `hosted3.py` line is written in terms of S2: total + 12, rules + 0). RELAYED for orientation only: at `7e2c053c` (one landing earlier) X211's S2 read total 4401 per leg, rules 1027.
- Every product and test text in the kit is uncompiled; every Total and red-proof is PREDICTED. The Step 7 checks and the mutant `--list` are NEVER RUN on this lane's output (the kit marks them, so a failure traceable to the kit's wording is `STOPPED: NEEDS TUESDAY`).
- F14's red at BASE rests on the Graph layer's RELAYED claim (`GraphClient.cs:593-594`) that `HttpClient` hands an already-cancelled request to its handler; the kit makes F14 green-at-BASE a STOP that names exactly this.
- The `Throttled` arm and the 408 term of `LeavesUnknown` have no cell (the rig's status read answers 404, so a retried piece ends as UploadSessionGone): named OUTSIDE THE FRAME.
- dotnet `10.0.404` and gitleaks `8.30.1` are RELAYED from kit X211, not run by me.

## Outside-the-fences disclosure
- Writes: only this report, the kit, its `.measured` sidecar (written with `stamp_check.py --init`, then rewritten whole by my `measure.py` and one in-place patch of 6 lines), and the scratch folder `fleet/state/s370/d2535B/` (new). Two `os.replace` edits of my own kit (C-number fix C-207 -> C-199 after measuring the entry headers; three proposal pointers; one LIST line).
- Reads outside Tuesday's tree: OXPd's `CLAUDE.md`, `BACKLOG.md` (items 268 to 278 by `sed -n`), `CLARIFICATIONS.md` (grep-bounded; entries C-199 and C-206 read), `.tools/` listing and `heavy-slots`, the `Briefs/` STATUS last lines of X211 and X214 to X217. GitHub GETs under `<project>/4_Credentials/.gh-config` only. No Jira call, no `.env` read, no `decision_queue.sh` (no card was needed), no `Source_Documents/`, no key folder, no git verb in any project repo (the base is a tarball), no device, no Azure, no browser, no board, no mail.
- Two background shell calls (the job-log GETs) were stopped by TaskStop after timing out; neither wrote anywhere but `<d>/hosted/`.
- Deviation from the commission: none in scope. The commission's `NotIssued` default is not followed by name (see BLUF; the project's code wins).

## For Tuesday
- Stamp S2 must carry BASE's hosted numbers (both legs' total, skipped, guard lines; rules count) and whether X211 has pushed.
- Land order: after X211's push (its `src/Datasec.Suite.Graph/**` rebase STOP); X217 only reads `IGraphTokenSource.cs` and `GraphToken.cs`, which this kit forbids itself.
- Records after landing: tick owed 268 and 271 if the gate agrees; owed 277 stays open for its second finding (the tenant measurement).
