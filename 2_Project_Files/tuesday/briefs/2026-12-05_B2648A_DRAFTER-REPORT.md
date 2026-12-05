STARTABLE: YES — the closed scan list takes the two profile reads with no wider change. Every line is frozen, and the whole solution builds 0/0 on the drafter's prototype. Both changed suites are green, the product revert does not compile, and all 8 mutants MATCH. stamp_check exits 0 (183 of 183). It waits only on Tuesday's stamp of S1 to S8 and answers to the four STOP-class questions.

> PLACED BY TUESDAY s419 (between the 18:22 note line and its rotation handover): the drafter's Write of this report was refused by the harness, so its full text arrived only in its final reply. Tuesday copied that text here unchanged in substance (HTML entities for `<d>` and `<kit>` restored to angle brackets). The drafter's own words follow.

# B2648A drafter report (commission B2648, seat X276)

## BLUF
- **Kit:** `.../briefs/2026-12-05_B2648A_SEAT-X276_oxpd2-scan-options-profile-read.md`, 246 lines, 72790 bytes, sha256 `7ff08a98a6495ad856318d4a65320468cd942ce6aaa2aac64648f564597c6d0b`. Placed once with `cp -n` from `<d>/kit_draft1.md` (`cmp` equal). It has nine `____` lines: S1 to S8 and `READ-WHOLE-BY-TUESDAY: ____`.
- **Sidecar:** `<kit>.measured`, 183 lines, sha256 `4106ae18f92e38a9d27e583bd91d27f7d94aee9f30d88d030264adf084fff4e3`. `stamp_check --init` ran on a byte-equal copy, and `<d>/gen/fill_sidecar.py` filled every claim by program. On the placed kit, stamp_check printed `183 claims, 183 measured, 0 not measured`, rc 0. The sidecar was placed twice; see the disclosure.
- **What the lane builds** (one commit; 5 files modified, 1 added; 33 frozen edits plus one new file; 837 added and 18 removed lines):
  - **Adapter (`AD/Oxpd1Scan.cs`):** `GetBasicOptionsProfile` and `GetFileOptionsProfile` are appended to `Oxpd1ScanKind`, so the four landed values do not change. Each becomes a row of the catalogue with HP's action.
  - **Request bodies:** each profile reuses the body of its landed default-options counterpart.
  - **Reader:** strict. HP's lists must come in HP's order, each list needs one or more items, and each value must pass the landed `IsOptionValue`.
  - **Result:** a new public `Oxpd1ScanProfile` is exposed as `Oxpd1ScanResult.Profile`. A profile call carries no undo.
  - **Read set:** `ReadKinds` names the four read-only kinds.
  - **Credential:** the landed admin sender is reused unchanged (`Oxpd1Scan.cs:481` and `Oxpd1Client.cs:132`/`:136` at BASE). No new sender and no literal.
  - **Lab verb:** `oxpd1 scan-profile` at the end of `Oxpd1Command.cs`, modelled on `oxpd1 read` (`:241`, `:344`, `:346`, `:360` at BASE). It reads the discovery tree without a password, then makes the two profile reads, each ONE admin call, and prints every list. `Refuses(kind)` refuses every other kind, and the run stops at the first answer that is not a profile.
  - **Cells:** `ScanTests` S01 and S02 extended, S14 to S17 new (+18 rows). Lab: `Oxpd1ScanProfileTests` SP01 to SP05 (+10 rows), plus one planned-answer branch in the lab stub. Fixtures use HP's enumeration values, are built inside the tests, and are validated against `scan.xsd` (with a planted control).
- **What the prototype printed** (scratch only, drive-local dotnet 10.0.404, no lock, `TMPDIR` outside git):
  - Whole solution builds `0 Warning(s)`, `0 Error(s)` at BASE and at AFTER.
  - Adapter suite `Total: 363` at BASE, `381` at AFTER. Lab suite `Total: 380` at BASE, `390` at AFTER. `Failed: 0` in every run.
  - Product reverted (BASE product with AFTER tests): does not compile (35 and 9 errors).
  - Mutants: all eight built 0/0 and every one was undone equal. `REPARSE: 8 of 8 MATCH`.
  - Byte equality: `/usr/bin/patch -p1` of the expected diff onto BASE gives six files byte-equal to AFTER.
  - `CHECKS: 7 of 7 PASS`, `CONTROLS: 7 of 7 FIRED`. `WORDS: clean (2 files)`. gitleaks clean; its planted control printed `leaks found: 2`.
- **Hosted (PREDICTED):** BASE `c60fb985` reads total 5056 and rules 1127 (read-mode PASS at 18:18:52). The head should read total 5084 and rules 1128; unit, floor and guards unchanged.
- **Gate:** ONE G1 gate on Opus. The lane adds a device-credential call path and new public adapter API.
- `<d>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s419/d2648a`. `<src>` = `<d>/seat-tools/`.

## PRIOR WORK
- OXPd main: `c60fb985...` at 17:54:23, 18:21:09 and 18:26:08 AEDT (PR 192 on top of PR 193). Open PRs: 0.
- Project records (`grep -i -c -F`): `OptionsProfile` BACKLOG 0 / CLARIFICATIONS 0 / history 0; `options profile` 0/0/0; `GetBasicOptions` 0/0/0; `scan options` 4 (item 299, and `:2515`) / 11 / 3; control `OXPd` 696 / 446 / 169.
- Jira (GET only, `.env` read in-process, `project = OXPD2 AND (...)`): `OptionsProfile` 0; `GetBasicOptions` 0; `"options profile"` 0; control `"scan options"` 3 (OXPD2-81, -67, -1); control `scan` 21. No ticket names this read; the kit's FOR RECORDS asks the records pass to file one (Q-D9). [Tuesday s419: the R418 records pass, READY before this report was placed, filed owed item 348 for this lane with `Jira: none`.]
- Code at BASE: `OptionsProfile` 0 in `Oxpd1Scan.cs` (control 6); `scan-profile` 0 in `Oxpd1Command.cs` (control `undo-owed` 4); `S14_` 0 in `ScanTests.cs` (control `S13_` 1); no branch `b2648*` (control 19); no lane folder or Briefs file (controls 3 and 17).
- X275's pointers (`:17`, `scan.wsdl:192`, `:235`, `:386`) all correct at BASE.

## What I ran
- GitHub (`gh api -X GET`): `commits/main` x4, open and closed pulls, PR 193, `matching-refs`, repo flags.
- BASE tarball: 1127 files, 0 key or cert entries.
- `hosted3.py` in read mode on BASE: the first call used a guessed `--total 5054` and printed FAIL 4; the logs showed 5056, and a second call with 5056 printed PASS.
- Name check: a deny-list check over the 62 element names of both profiles. Only `isPdfEncryptionPasswordSupported` hits, which led to D3.
- Prototype: four trees (`after`, `after2`, `after3` final, `basebuild`), each restored, built Release and run whole on both suites. A revert build, plus the mutant runner (X274 drafter's copy over `mutants_c3` apply/undo), run twice; the first pass found `mProfileOrder` surviving, so the S15 `bounds-swapped` row was added. Load1 stayed between 2.10 and 15.61.
- Tools: `edits` (proto, apply, refusal control, rawcheck), `mutants --list`, `checks` (control and over the expected diff), `words`, `gitleaks` with its control, `patch`/`cmp`, `labels`, `stamp_check`.
- Partition: no OXPd pane live. Eight SEAT kits name the six paths: six belong to merged PRs (165, 172, 174, 177), two only read `Oxpd1Scan.cs` (X275, and R418/B2649A, records only).
- Chain inputs: every step's inputs come from an earlier step or BASE (the kit's CHAIN INPUTS table).

## What I did NOT run
- Nothing on any device or printer. No azbridge, Azure, mail, board or Jira write.
- No project-side jobs: no clone with a key, no `heavy.py` or lock, no `mutants_c3.py run`, no `hosted3 --wait`.
- No whole-solution test run, publish, guard, `repo_rules` or `unittest` (the seat's steps; the kit marks them PREDICTED).
- No commit or push. No `decision_queue.sh` verb.

## Questions with defaults
| Q | Topic | Default | Alternative |
|---|---|---|---|
| **Q-D1 (STOP)** | credential | the landed admin sender; the lab reads the credentials file by name; no literal | the guest credential (`scan.wsdl:235`) |
| **Q-D2 (STOP)** | closed list | append the kinds, plus `ReadKinds`, plus the strict reader; `For()` still throws for an unlisted kind (S17, `mForAny`) | a separate profile caller |
| **Q-D3 (STOP)** | masked PDF-password flag | required, dropped, never reported | change the mask or deny-list (a client security change) |
| **Q-D4 (STOP)** | lab verb | `scan-profile`, `--pin` required, `Pdf`/`Color`, stop at the first non-profile answer, code in `Oxpd1Command.cs` (L03 counts 4 files) | a new file and L03 raised to 5 |
| Q-D5 | mutants | 8 rows | none |
| Q-D6 | gate | G1 on Opus | G2 |
| Q-D7 | model | Opus, round 1 of 2 | none |
| Q-D8 | names and window | `X276`, `b2648a-x276`, pane `Datasec/OXPd2-X276`, READY at Step 0 + 150 | none |
| Q-D9 | ticket | the records pass files an OXPD2 issue | a note on OXPD2-81 |

## UNMEASURED
- Whether any printer answers either read, and whether it takes the admin user for them. Every answer in the cells is a stub.
- The whole-solution test run, publishes, guards, hosted totals and rules count. All PREDICTED.
- Whether `mutants_c3 run` through `heavy.py` reproduces 8 of 8.
- Whether 204-class flaky cells (`S08`, `S11`, `V04`) redden under load; the kit makes such a red a DIFFER to ask about.
- The PDF-password flag's value on any device.
- 19 of the 183 sidecar claims are commands, names, placeholders or PREDICTED lines rather than run outputs; each labelled as such.

## Outside the fences (disclosure)
- Sidecar replaced after placement: the first placed sidecar left 5 TODOs (the fill parser missed the `output/quoted` kind); moved (`mv -n`) to `<d>/_quarantine/kit.md.measured.placed-v1`, corrected one placed with `cp -n`. Sidecar path written twice; kit once.
- Seat tool replaced before freezing: the first `seat-tools/edits_x276_b2648a.py` copy is in `<d>/_quarantine/...v1`; it predates the `bounds-swapped` row; the hash in the kit is the final one.
- Lab verb moved into an existing file: the first prototype put it in a new file and `LabCertTests.L03` went red; moved into `Oxpd1Command.cs`; that tree is kept at `<d>/after`.
- Wrong `TMPDIR` in one lab run: with `TMPDIR` under `<d>` (inside the TUESDAY git tree) 151 lab cells failed with exit 9; re-ran with `TMPDIR` in the session scratchpad; the kit warns the seat.
- Harmless no-op `git apply`: a `git -C <d>/applycheck apply` ran inside the TUESDAY tree and applied nothing; `git status` clean of `src/` and `tests/`; `patch -p1 -d` used instead.
- Hook refusals: two Bash calls (an `rm -rf` of its own scratch, and a `git apply`) refused before they ran.
- Scratch-only edits: `sed -i` once, on its own scratch program.
- Jira: the `.env` read in-process only; key names printed, never a value.
- Report not placed by the drafter: its Write was refused by the harness; Tuesday placed it (note at the top).

LAST READ: main c60fb985 at 18:26:08 AEDT; kit placed 18:27:33; sidecar re-placed 18:27:59 AEDT Sat 2026-12-05
