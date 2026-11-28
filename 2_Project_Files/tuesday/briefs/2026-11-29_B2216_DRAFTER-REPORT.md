STARTABLE: NO now; YES once seat X105 (section 1, lane L1x round 2) has LANDED on `main` and Tuesday stamps S1 to S8 (S2 naming X105's squash and that main's hosted numbers, S4 answering Q1, Q2 and Q3 in words, S8 the counting runner's sha256).

# B2216 DRAFTER REPORT: seat X110, lane L6, the OXPd 1.x scan job calls

Commission: `tuesday/briefs/2026-11-29_B2211-B2219_OXPD-WAVE3-KITS_COMMISSION.md`, section 6. Drafter: read-only, Opus, for Tuesday s338. First `date`: Sun 29 Nov 2026 09:23:02 AEDT; the sidecar's write clock: Sun 29 Nov 2026 09:52:43 AEDT. Scratch `<d>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s338/d2216/`.

Outputs:
- Kit `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-11-29_B2216_SEAT-X110_oxpd2-l6-scan-job-calls.md` (267 lines, sha256 `7ee5b041...` at 09:52; 9 unfilled `____` slots, S1 to S8 and the last line).
- Sidecar `...md.measured`: 260 claims, 260 measured, `stamp_check.py <kit>` rc 0 (`<d>/gen/stampcheck.out`). Written by `<d>/fill_sidecar.py` over a fixed corpus of files I read or produced, plus 25 hand entries (`<d>/manual.json`).
- Seat tools `<d>/seat-tools/` (8 files): `clone.py`, `hosted3.py`, `run_step.py`, `words.py`, `mutants_c3.py` equal to kit B2186's (sha256 printed); `heavy.py` = the counting runner B2172 `89223aca...` (byte copy of `fleet/state/s335/d2172/heavy.py`); `checks_l6.py` `ea5ab92d...` (new, ten checks, the form of B2186's `checks_l1x.py`); `commit-message.txt` `0873876c...` (324 bytes, subject 266 characters).
- Prototype (never compiled, a reading aid the kit names): `<d>/proto/src/Datasec.Suite.Adapters.Oxpd1/Oxpd1Scan.cs`, `<d>/proto/tests/Datasec.Suite.Adapters.Oxpd1.Tests/ScanTests.cs`.

## BLUF
1. **The slice:** one new public class `Oxpd1ScanCaller` with a closed list of four HP Scan operations at the first revision: `GetDefaultBasicOptions` (transmission mode Job), `GetDefaultFileOptions`, `StartScanJob`, `CancelScanJob`. The ticket is the device's own defaults sent back unchanged, to an https receiver, with the server's per-job secret in the destination's `networkCredentials`. Each call is a dry run unless `Execute`; an answered start carries the cancel of its own job id. Guest user through the landed `SendGuestAsync`. Two new files, no landed line changed, no contract file (HP's Scan description is already on main from PR 63, MEASURED).
2. **Cells S01 to S10, 64 cases** (4 Facts, 6 Theories with 60 rows). **Ten mutants**, frozen reds. Every request body the code writes, and the answer shapes the cells script, were validated against HP's committed `scan.xsd` with `xmllint` (each printed `validates`); a control body printed `fails to validate`.
3. **Runner:** this kit adopts the counting runner B2172, as the commission decided. `heavy-slots` was absent at 09:29 and holds `2` at 09:48 (X111 wrote it). The HEAVY section quotes the runner's header for the slot-2 load gate, the exit 96 `checkout busy`, and the `ORPHAN` lines.
4. **Built so X105 can land first and change things:** the moved-main test accepts exactly ONE commit on the module since `e078e6f6`, namely X105's squash (S2). Step 2 re-prints every anchor. The cells never assert the guest password half or a missing-setting row, because gate B2210 F2 is X105's decision. A GUEST PASSWORD TEST stops the seat if X105 makes the guest password a constant that occurs in a synthetic value (the landed mask would change it).
5. **Three STOP-CLASS questions** (Q1 guest, Q2 dry run for all four, Q3 where the secret goes). **The real unknown is Q3:** how an M577 presents a destination's network credentials to an HTTPS receiver is UNMEASURED. HP's committed description names them only in validation codes.

## Facts re-measured (instrument, control)
- Origin (gh api -X GET, 09:39:04 and 09:48:40): main `e078e6f60b6bc8061ee7088bd437cbb3d461145d`, tree `8cd196ac...`, PR 69. Open PRs 0. `matching-refs/heads/b2216` 0 and `b2211` 0. `.private` true, `.permissions.push` true.
- Main's push run: `hosted3.py e078e6f6 --total 2739 --rules 807 ... --guard-linux 28 --guard-windows 29` printed `HOSTED ...: PASS` rc 0. The control `--total 2740` printed `FAIL 4` rc 1 (`<d>/hosted-base.out`, `<d>/hosted-ctl.out`).
- Tree: tarball by sha. Its `git write-tree` in scratch `<d>/sim` = `8cd196ac...` (equal to main's tree), 807 files.
- OXPd 1.x test counts at BASE: 53 indented `[Fact`, 18 `[Theory`, 119 `[InlineData`, column-1 0. 172 cases, which equals gate B2210's pin `Total: 172`. Landed cell prefixes A B C K N T V W, so `S` is free.
- Scan service: committed by PR 63 `e1802e24` (gh api commits?path=scan.wsdl). It has 20 binding operations, and each operation's documentation says guest or admin (20 lines).
- Schema shapes: from my parse of `scan.xsd`/`common.xsd`, `BasicOptions` has 24 required simple elements and `FileOptions` has an optional `pdfEncryptionPassword` then 4. `StartScanJobResult` is `common:UUID`. `Retries` is 0-5, `RetryInterval` and `Timeout` are 1-300, `Password` and `UserName` are 1-128, `LimitedUri` is 256 with no `@`.
- Deny-list: only `pdfEncryptionPassword` of all 36 option, response and result names matches a stem (`password`), measured by program. That is why the kit drops it.
- Every `file:line` in the kit was printed by program (`<d>/gen/anchors.out`, 62 anchors, each found once except the five-fold HP text lines named as such).
- Machine (09:29 and 09:48): dotnet 10.0.404, gitleaks 8.30.1, xmllint libxml 20913. Load 2.15 at 09:29 and 7.04 at 09:48. 827 GiB free. Panes: tuesday, X103, X106, X108. Lock folder absent.

## Checks run on my prototype (each STOP-severity check, control first)
- `checks_l6.py`: `CHECKS: 3 of 10 PASS` over main's own index, with all ten controls `FIRED` (`<d>/gen/checks-base.out`). `CHECKS: 10 of 10 PASS` over the staged prototype (`<d>/gen/checks-staged.out`).
- `words.py --control`: `CONTROL FIRED: 13 of 13`. `words.py` over the commit message and both prototype files: `WORDS: clean (3 files)`.
- `mutants_c3.py --list`: `LIST: 10 mutants, 1 suites, 10 cells` rc 0. A bad row gave `LIST REFUSED: rows mBad` rc 1. `apply`/`undo` of all ten: each applied (OLD occurs exactly once) and `equal True` ten times; the tree was byte-equal after.
- gitleaks: the control token gave rc 1 (`leaks found: 1`, moved to quarantine). The two prototype files, the message, the rows and two tools gave rc 0.
- xmllint: 9 shapes `validates`, 1 control `fails to validate`.
- B-number count over the prototype's added lines and the message: 0 and 0. The kit itself has 24 (the control).
- **NEVER RUN:** any dotnet job, the pin run, `mutants_c3.py run`, `checks_l6.py` over real code, the counting runner on a real job. The kit marks each.

## D-decisions (all Tuesday's as coordinator; each a Q)
D1 one class over the landed guest sender. D2 guest for all four (STOP-CLASS Q1). D3 dry run for all four, an answered start carries its cancel (Q2). D4 the slice: four calls, first revision, defaults unchanged, no callback, status or metadata (Q4). D5 https only, the secret in `networkCredentials` (user `scan`), `internal`, replaced in `Request` (Q3). D6 the destination's fixed parts: `Plain`, 30, 60, 0 retries, interval 5 (Q5). D7 option values checked on both sides by `IsOptionValue`, names in HP's order, and the PDF password dropped. D8 arguments checked when the call is made. D9 no secret or id in any text. D10 cell prefix S.

## Q-questions for Tuesday (each with its default)
- **Q1 (STOP-CLASS)** the user. Default **a**: guest for all four. Alternative b: admin.
- **Q2 (STOP-CLASS)** the safety form. Default **a**: dry run for all four, and an answered start carries its cancel. Alternative b: gate only the start and the cancel.
- **Q3 (STOP-CLASS)** the secret. Default **a**: in the destination's `networkCredentials`, https only. Alternatives: b, in the address path; c, no secret.
- **Q4** the slice. Default: the four calls at the first revision with the device's defaults. Alternatives: add the status call, use the `...3` revision, or add one override.
- **Q5** the destination's fixed parts. Default: `Plain`, 30, 60, 0, 5. Alternative: parameters.
- **Q6** the record file holds the secret and the ids (R11). Default: a named limit. Alternatives: an OX-A scrub item, or no record for scanning clients.
- **Q7** an all-zero job id. Default: refused.
- **Q8** the README. Default: unchanged.
- **Q9** the gate and the windows. Default: one G1 gate, Opus, READY at Step 0 + 300, push at + 270, pane `Datasec/OXPd2-X110`.
- **Q10** the names. Default: `b2216-x110`, branch `b2216/x110-oxpd1-scan-calls`.
- **Q11** the base. Default: after X105 lands.

## UNMEASURED
- How an M577 answers any of the four calls.
- Whether it accepts guest for them.
- Which scan revision FutureSmart 5.10 implements.
- How it presents `networkCredentials` to an HTTPS receiver.
- Whether it needs binding `Plain` or `Soap12`.
- Whether `Guid.TryParseExact` trims white space (the kit's length test makes this moot).
- Every PREDICTED total, which moves with X105's cells.
- Whether my prototype compiles under `TreatWarningsAsErrors` (not compiled). The kit's THE CODE binds, not the prototype.

## For Tuesday's stamp
- **S2:** X105's squash sha and its main's hosted numbers, including the guard counts (28 and 29 at `e078e6f6`). Also say whether X105 changed `SendGuestAsync`'s password, and confirm no contract file changed.
- **S3:** X105's pane must be gone. The panes beside the seat may be X103, X106 to X109. `heavy-slots` = 2 (sha256 `53c234e5...`).
- **S8:** `89223aca309c11b228f99460c5209167840b45483281eb3c05f7b7e94bca3e5d` (the counting runner, per the commission). `<d>/seat-tools/heavy.py` hashes to it.
- **The receiver:** the host lane that wires the receiver must read the secret from the device's presentation. This is the first thing to measure at the L6 device run (FOR TUESDAY in the kit).

## Outside-the-fences disclosure
- **No write in the OXPd project, GitHub, Jira, Azure, cards or mail.** No lock or slot taken, no dotnet job, no az. Never cd, never deleted.
- **Project reads:** `CLAUDE.md`, `CLARIFICATIONS.md` (tail and one grep), BACKLOG and history (one grep each), design 02 (grep and lines 255-262 and 395-415), C1 analysis (lines 266-290 and one grep). I listed `.tools/` and read `heavy-slots`, read-only.
- **Git on the project checkout:** one `git ls-remote origin` and one `ls-remote` of a ref (read verbs, `--no-optional-locks`). A `rev-parse` of a sha not in the stale checkout failed harmlessly.
- **Scratch repositories:** `git init`/`add`/`commit` ran only in my scratch repositories `<d>/sim` and `<d>/sim2`, with a local identity `drafter-sim` there only. Also in that scratch: a `git stash list` (a read) and a copy `<d>/sim-base-copy`.
- **gh api:** `-X GET` only, under the project's `GH_CONFIG_DIR`: a tarball by sha, commit lists, pulls, refs and repo flags.
- **Quarantined in `<d>/_quarantine/`:** a `py_compile` cache that landed in `seat-tools/`, the first `chk-base` output folder, the gitleaks control file, and the `--init` sidecar skeleton before I overwrote it.
- **Not read:** `Source_Documents/`, key folders, `4_Credentials/` (except via `GH_CONFIG_DIR`), the NAS library, `fleet/briefs_staged/`, the ledgers, any other project, and the other drafters' outputs beyond the X111 report head and the folder listing.
