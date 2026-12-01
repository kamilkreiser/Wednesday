STARTABLE: YES

# B2403 drafter report: kit X171 (OXPd_2 Server follow-up of gate B2394, F1 to F4)

Written 2026-12-02 by the read-only drafter (Opus) for Tuesday s356. First `date` `Tue  1 Dec 2026 23:57:32 AEDT`; last before this report `Wed  2 Dec 2026 00:21:26 AEDT`.

## Outputs
- Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-02_B2403_SEAT-X171_oxpd2-server-followup-b2394.md` (284 lines, 9 `____` slots: S1 to S8 and READ-WHOLE).
- Sidecar: `...b2394.md.measured`: `stamp_check.py --init` wrote 102 TODO lines; all 102 filled; `stamp_check.py <kit>` exits 0 (`102 claims, 102 measured`).
- Seat tools `<src>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s356/d2403/seat-tools/` (5 copied tools at their known sha256, `x171_lane.py`, `files/red/` and `files/x171/`, `mutants_x171.json`, `message.txt`). `heavy.py` is NOT there: Tuesday places it at the stamp (S8; runner v3 `df9add82...`, MEASURED on `fleet/state/s351/d2356/seat-tools/heavy.py`).

## BLUF
1. **F1: the options and the recommendation (Tuesday decides at the stamp, Q1).** The design is limited by one fact. The broker session the upload needs (`UploadAsync` asks `GetTokenAsync`) idles out on the same 330 s as the panel session. The cause is `AgentHandlers.cs:85`: the device's 300 s plus 30, with activity being only a successful token call (`Sessions/README.md:42-43`). So no design without a timer can STORE an upload that begins after 330 s of panel silence.
   - **(a) RECOMMENDED, frozen: "a running upload holds its scan".**
     - How: a per-scan count of receiving requests (`TryBeginReceive` / `EndReceive`). The tidy's liveness rule skips a receiving scan.
     - The mid-upload idle-out no longer closes and wipes the job under the upload.
     - The late upload stays `404` with nothing read: it fails closed, is pinned by cell N11 and is named in the README Limits.
     - Cost: about 90 lines in `ScanRoutes.cs`; no new service. The scan window and a session's end still close a receiving scan, as at BASE.
   - **(b) An open scan keeps its sessions alive (a background timer touches the panel session and the broker).**
     - It saves both cases.
     - Cost: a new hosted service and clock seam. A walked-away user's broker session (Graph tokens) stays live up to 30 minutes. It breaks the "device timeout plus 30" line, and N03 `page` changes.
   - **(c) The receiver prunes by the scan window only.**
     - Cost: the smallest diff, but a late upload is spooled to disk and then refused by the expired broker (`502`). That is the same loss after more data is handled, and the mid-upload close by a page's tidy remains.
2. **F2:** `PanelDevices.Read` refuses `printer.Port < 1`, the transport's own rule (`HttpIppTransport.cs:128` `printerUri.Port <= 0`). New N04 row `ippsnoport`. The census found ONE landed row asserting the old answer: N04 `twoserials`. Its second entry has a port-less `ipps` address, so under the new rule it would be refused at `:1:PrinterUri` before the duplicate serial. It is in the change list: it gains `:631`, and its expected key stays.
3. **F3:** `PanelScans.Tidy(PanelSessions, IServiceProvider)` resolves the receiver and the spool only when the prune hands out a scan (the gate's HOW). Cell N13 covers rows `apps`, `browse` and `signoutask`. The sign-out POST still needs the spool, as at `21764321`, where its `EndSession` also resolved both (MEASURED on that commit's file).
4. **F4:** six of the gate's seven classes are celled and mutant-proved: N15 `Taken` (made `internal`), N16 zeroing, N17 disposal / secret name / first call's `Execute` (which also makes N06 `nosecret` discriminate), seven N04 rows, and N14 sign-out tidy.
   - **The seventh class is NOT in this lane:** the starter's checks of an ANSWERED device call. `Oxpd1ScanResult`'s constructor is `internal` to the adapter (`Oxpd1Scan.cs:365`), and the adapter's 574-line `StubDevice.cs` lives in X170's folder. Q4 defaults to owed.
5. F5 and F6 are left as documented, as the gate's own HOW says. F7 needs nothing.
6. **Size:** 9 files, `438 insertions(+), 36 deletions(-)` (MEASURED on the rig). Server cases go from 253 to 277 (+24). The red-first tree is `Total: 270`, `Failed: 5`. There are 16 mutants. No csproj, lock or package change. Hosted is PREDICTED at `total: 3934`, rules 971, guards 40/41.

## Facts re-measured (instrument; control)
- `gh api -X GET commits/main` gives `e83e3bdd4432a111e75896474a7f0b6122b4bf05` (23:57). Open PRs: 0. `matching-refs/heads/b2403`: 0 rows (control `heads/b2` 75). `private` and `permissions.push` are `[true,true]`.
- The tarball and the recursive tree of `e83e3bdd` hold 969 blobs (`truncated False`). The partition program `<d>/partition.py` found:
  - X171 owns 47 blobs, X170 31 and X172 20 (X172's folders read from `pulls/108/files`);
  - 0 blobs with two owners, and 0 manifest or mutant paths owned by X170 or X172;
  - the controls fire: a planted X170 path, a planted X172 path, and a two-owner plant counting 2.
- BASE's hosted run is RELAYED from `fleet/state/s355/main_e83e3bdd/hosted3.out`, last line `HOSTED e83e3bdd...: PASS`. It reads:
  - `total: 3910` on both legs, succeeded 3906 and 3889, skipped 4 and 21;
  - guards 40 and 41, RULES 969, unit and floor 121;
  - `CELL-WATCH` on 0 lines (control `Running tests from` 30).
- Cell census (`<d>/work/census.py`, indented, column-1 0): BASE 253 cases, matching X169's STATUS line 44 `Total: 253` (RELAYED); red-first 270; head 277.
- Lane tool on the rig `<d>/rig` / `rig2` (log `<d>/runs_lane.txt`):
  - `x171 --dry-run` gives `2 would be added, 7 would be replaced`, then `APPLIED x171: 2 added, 7 replaced, 9 in the manifest`, then `CHECK x171: PASS (9 files)`. `red` gives `APPLIED red: 1 added, 2 replaced, 3 in the manifest` and `CHECK red: PASS (3 files)`.
  - Controls fired: `FAIL 9` before the apply, `REFUSED 10` on a second apply, `FAIL 9` on check-range BASE BASE, and `FAIL 6` for x171 on the red tree. `--self` gives `SELF: 12 of 12 equal`.
- Mutants: `--list` gives `LIST: 16 mutants, 1 suites, 9 cells`. Each row's OLD text was found once over the green files, and each row's apply/undo printed `undone ... equal True`. A second apply into the same keep folder raised `FileExistsError`; the kit says to use a fresh keep folder.
- `words.py`:
  - over the rig's 438 added lines plus the message: `WORDS: clean (2 files)`;
  - `--control`: `CONTROL FIRED: 13 of 13`;
  - B-number and seat-id scan, underscore-aware: 0 and 0 (control 2);
  - `Task.Delay` 1 (the copied bounded poll), `Thread.Sleep` 0;
  - all 12 frozen files are ASCII, LF, with a final newline and no trailing spaces.
- Census for stamp item 6 (sidecar and kit FACTS 5): the 330 s pins (P04 `idle`, `PanelCellTests.cs:658`, N03 `page`) keep their answers. The SpoolRoot pins (W09) resolve directly and are unchanged. The only OLD-answer row is N04 `twoserials`. No STOP.

## D-decisions (kit THE DECISIONS)
- D1: receiving mark (F1 (a)).
- D2: port rule at `Read` only.
- D3: lazy tidy.
- D4: `Taken` internal; test seams `FakePrinter.Handed` and `DeviceCalls`.
- D5: F4's answered-call class owed.
- D6: README.
- D7: whole frozen files.

## Q-questions for Tuesday (each with its default)
- Q1: F1 design (a). Alternatives (b) and (c) above.
- Q2: port rule at `Read` only. The alternative also refuses in the constructor, which changes the `Remote()` cells.
- Q3: lazy tidy. The alternative is a named error page.
- Q4: answered-call checks owed to a stub-device lane. The alternative ports X170's stub.
- Q5: Opus with ONE G1 gate.
- Q6: names `X171`, `b2403-x171`, branch `b2403/x171-server-followup`. READY at Step 0 + 300.

## UNMEASURED / NEVER RUN
- No build or test of any frozen file. Compile-correctness, and every PREDICTED red, green and mutant outcome, rest on reading.
- These .NET points are UNMEASURED by the drafter:
  - `ipps://host/path` gives `Uri.Port` -1 (RELAYED from the gate; N04 `ippsnoport` red-first is the measurement);
  - a DI factory throw on a page gives Kestrel `500` (N13's control);
  - exactly one adapter request reaches the rig's own host with the right pin (N17 `secret`, `Seen` 1).
- Not run by the drafter: `heavy.py`, `hosted3.py`, `clone.py` and `run_step.py`.
- Real scan-to-upload times are owed to a device run.

## Outside-the-fences disclosure
- Reads only toward OXPd: `gh api -X GET` (commits, pulls, matching-refs, the repo, `pulls/108/files`, the tarball and tree of `e83e3bdd`, and one contents read of `PanelRoutes.cs` at `21764321`), all under the project `GH_CONFIG_DIR`.
- Other project reads: the `.tools/` listing, `heavy-slots` (`od -c`), `dotnet --version`, and the X162 and X169 STATUS files.
- The drafter made scratch git repositories `<d>/rig` (`git init`, a repo-local `user.name rig` / `user.email rig@example.invalid`, one commit) and `<d>/rig2` (a local clone). They are not project repos, and nothing was pushed.
- Hooks refused two of the drafter's commands: one held a `cd`, and one an `rm -rf` in scratch. Neither ran; they were re-issued without those parts.
- No Jira, Azure, device, mail, board or card read. Nothing was deleted. No file was written outside `<d>` and the three output files.
