From Tuesday, Datasec / OXPd_2. **STATUS is the channel**; a question: last line `STOPPED: NEEDS TUESDAY <q>`. **Seat X458 (kit B3035D, Lane F): BACKLOG 498, and the wording point of 130.** One commit, python and one workflow number only; no dotnet run. The drafter ran the frozen texts in a scratch copy of BASE (below); a failure traced to this text: STOP q.

## WHY (MEASURED by drafter B3035D at bb19c12c, files by `gh api -X GET` tarball, blob shas equal to the tree's)
`RG` = `build/release_guard.py`, `TRG` = `build/tests/test_release_guard.py`, `CI` = `.github/workflows/ci.yml`; READ ONLY: `TPC` = `build/tests/test_pipeline_controls.py`, `TRF` = `build/tests/test_release_followups.py`.
- **498** `RG:121` `MAX_MEMBER_BYTES = 1 << 30` bounds ONE member; nothing bounds a file's members together (`RG:358`, in `judge_zip` `RG:343`). Every member read is judged whole (`RG:366`), and the frame search costs 1.39 s / 4.18 s per 256 KiB (`RG:64-65`), so a small deflated artefact could cost hours. Fix (the item's first shape): a budget of member bytes read per file on disk, at every depth; a member that would pass it is a G3 finding and is not read.
- **130** (wording only) `RG:62-63` say a `30 83` frame "shorter than 256 bytes" is not read; the code reads none under 65536 (`DER_LONG_FRAME_MIN = 1 << 16`, `RG:155`).
- `TRF` K23 patches `Guard.judge(guard, path, data, depth)`: its signature stays. `TPC` hashes `CI` with the number after `FLOOR=` read as N (`TPC:33`, `:55`, `:59`), so FLOOR 166 to 168 moves no fingerprint (MEASURED: 168 OK).
- NOT IN THIS KIT (each read whole): 14 and 27 (open halves need the product owner's answer: release mode on a packaging job; whether `.pdb`/`web.config` ship), 17 and 20 (a standing limit; the runbook line, a records seat's), 21 (the secret-scan job: its own kit, with a scanner run), 234 (a later CI round), 274 (one start of the edition's host needs a publish), 130's other points.

## RULES (CLOSED; else a STOP question)
1. `RG` (BASE line numbers): `:63` becomes L1; `:64` unchanged; `:65-66` become L2-L6. T1 a new line after `:121`. T2 a new line after `:263`. `:358` becomes T3. T4 a new line before `:366`. T5 a new line before `:386`. Nothing else in `RG`.
2. `TRG`: the class C (below, 26 lines) goes before `:631` (`if __name__`), with two blank lines after it; BASE `:1-630` unchanged.
3. `CI:253` `FLOOR=166` becomes `FLOOR=168`. Nothing else in `CI`.
```
L1 65536 bytes is not, nor one longer than 262144 bytes). A file made of such frames costs time, which
L2 of the longest 30 83 frames. The members of the ZIP files in one file on disk, at every depth, are
L3 read up to 64 MiB in all (MAX_ZIP_BYTES): a member that would pass it is a G3 finding and is not
L4 read. So one file's ZIP members cost at most the time of 64 MiB of such frames (about 18 minutes
L5 at the 30 83 rate above); a file on disk is read whole, whatever its size. A certificate inside
L6 the encrypted content of a PKCS#7 EnvelopedData is not read.
T1 MAX_ZIP_BYTES = 1 << 26
T2         self.zip_read = 0
T3                 if member.file_size > MAX_MEMBER_BYTES or self.zip_read + member.file_size > MAX_ZIP_BYTES:
T4                 self.zip_read += len(member_data)
T5                 self.zip_read = 0
M1 Release guard: one file's ZIP members are read up to 64 MiB in all
M2 The guard read every ZIP member of up to 1 GiB, so a small crafted artefact
M3 could cost hours of certificate frame search. The members of the ZIPs in one
M4 file on disk are now read up to 64 MiB in all, at every depth; a member past
M5 that is a G3 finding. The Limits name the cap and correct the 30 83 frame
M6 sentence. Cells of ZipReadBudget, two; FLOOR 168. Backlog 498.
```
L, T, M: the text after the label and ONE space is the line, leading spaces included. C, verbatim:
```
class ZipReadBudget(GuardCase):
    def test_g3_zip_members_past_the_read_budget_of_their_file_fire(self):
        self.put("a.zip", zip_bytes({"one.txt": b"a" * 600, "two.txt": b"a" * 400, "three.txt": b"a"}))
        self.put("b.zip", zip_bytes({"four.txt": b"a" * 1000}))
        self.put("c.zip", zip_bytes({"inner.zip": zip_bytes({"five.txt": b"a" * 600})}))
        with mock.patch.object(release_guard, "MAX_ZIP_BYTES", 1000):
            code, lines = self.guard()
        self.assertEqual(code, 1, lines)
        self.assertEqual([line for line in lines if line.startswith("GUARD: ")],
                         ["GUARD: G3 a.zip!three.txt", "GUARD: G3 c.zip!inner.zip!five.txt"])
        code, lines = self.guard()
        self.assertEqual(code, 0, lines)
        self.assertIn("GUARD: clean (3 files)", lines)

    def test_g3_a_zip_member_past_the_read_budget_is_not_read(self):
        self.assertEqual(release_guard.MAX_ZIP_BYTES, 1 << 26)
        buf = io.BytesIO()
        with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as archive:
            with archive.open("big.bin", "w") as member:
                for _ in range(64):
                    member.write(b"\0" * (1 << 20))
                member.write(b"\0")
        self.put("big.zip", buf.getvalue())
        code, lines = self.guard()
        self.assertEqual(code, 1, lines)
        self.assertEqual([line for line in lines if line.startswith("GUARD: ")], ["GUARD: G3 big.zip!big.bin"])
```
**After Rules 1-3, `git hash-object`: RG `efe0f8b0745f`, TRG `6290260e40b1`, CI `43e943747aed`** (the drafter's prototype; any other: STOP q, never hand-fix toward the sha).

## CELLS AND PREDICTION (all RAN by the drafter on the scratch copy, python 3.14.10; the seat re-runs)
`python3 -I -m unittest discover -s build/tests -v`; whole suite, no filter (9 s). BASE: `Ran 166`, OK.
Red-first (C and Rule 3 only, `RG` as BASE): **2 ERRORs exactly**, the two ZipReadBudget cells (`AttributeError`: no `MAX_ZIP_BYTES`); `Ran 168`.
Rules 1-3: `Ran 168`, `OK`. Mutants (each on its own, undone, `git diff --quiet` against the Rules-1-3 state):
- **mNoBudget** T3 back to BASE's `:358`: FAIL both ZipReadBudget cells, nothing else.
- **mNoReset** T5 deleted: FAIL `test_g3_zip_members_past_the_read_budget_of_their_file_fire` only.
- **mNoCount** T4 deleted: FAIL the same one cell only.
Census of `build/tests/` at BASE: `MAX_MEMBER_BYTES`, `file_size`, `judge_zip` on 0 lines (control `release_guard` on 10 lines of `TRG`); no cell plants members near 64 MiB, so no other red is predicted. Any other red: STOP q. Tracked files +0 (3 `M`, 0 `A`); `repo_rules.py .` RULES count = S2's (drafter: 1217 at BASE and after).
CI predicate (`CI:254-258`): the rules job runs the same discover, requires `Ran` >= FLOOR and a line `OK` exactly.

## PLACES
**BASE** = S2's main. `<project>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2`; `<lane>` = `<project>/.tools/b3035d-x458`; `<clone>` = `<lane>/clone`; `<src>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s487/d2830/kit-tools-a` (READ-ONLY; S6's tools: clone.py, hosted3.py, words.py); `<briefs>` = `<project>/1_Project_Definition/Briefs`. Branch `b3035d/x458-oxpd-release-guard-zip-budget` (push only it); launch name `Datasec/OXPd2-X458`; never `cd`. No dotnet, no `heavy.py`, no slot.
**OWNED PATHS** (`<lane>/gate/owned_x458.txt`; `diff --name-status --no-renames <BASE>`) exactly `M` of `RG`, `TRG`, `CI`. **Any other: STOP.** Also not this seat's though the lane names them: `build/repo_rules.py`, `build/squash_scan.py`, the other `build/tests/` files, the root `README.md`.
**PARTITION** (breach = STOP), both sides. This seat owns the 3 above. **STOP list (the other four lanes):** PH `src/Datasec.Suite.Server/Oxpd1/{PanelPhoneSignIn,PhoneLink,PhoneLinkRoutes}.cs`, `src/Datasec.Suite.Server/README.md`, `src/Datasec.Suite.Panel/{PanelAssets.cs,PanelStyle.cs,README.md}`, `src/Datasec.Suite.Panel/Hub/**`, `tests/Datasec.Suite.Panel.Hub.Tests/**`, `tests/Datasec.Suite.Panel.Tests/{ShellFrameTests.cs,PlaybookStyleTests.cs}`, `tests/Datasec.Suite.Server.Tests/{PanelPhone*,PhoneLink*}.cs`; PA `src/Datasec.Suite.Panel/Apps/{Teams,SharePoint,Mailflow,OneDrive,Common}/**`, `src/Datasec.Suite.Panel/States/StateAction.cs`, `tests/Datasec.Suite.Panel.{Teams,SharePoint,Mailflow,OneDrive}.Tests/**`; A2 `src/Datasec.Suite.Adapters.Oxpd1.Agents/**`, `tests/Datasec.Suite.Adapters.Oxpd1.Agents.Tests/**`, `src/Datasec.Suite.Adapters.Oxpd1/README.md`; R `BACKLOG.md`, `CLARIFICATIONS.md`, `SETUP_RUNBOOK.md`, Briefs STATUS of others. None of them owns a `build/` or `.github/` path: 0 shared.

## REFUSE AT ONCE (Step 0, before `<lane>` exists)
A Stamp slot unfilled or last line not `READ-WHOLE-BY-TUESDAY: DONE`; a `<src>` sha256 not S6's; `<lane>` exists; `matching-refs/heads/b3035d` not 0 (control `heads/b2836` 4); an `x458` name in `<briefs>` but this seat's; a pane S3 refuses; BASE blobs not RG `3a96ef94b9`, TRG `82fb253a18`, CI `8ac516f1be` (a moved READ ONLY file is no refuse: re-print its WHY line).

## THE WORK
0. FIRST line of `<briefs>/2026-12-11_B3035D_X458_STATUS.md`: `PROGRESS B3035D-X458: PENDING` in 5 min; REFUSE AT ONCE; `cp -n` kit to `<briefs>`, `cmp`. Each step appends `WORKING: Step <n> <what> <clock>`, the clock from `date` in the same command.
1. **Setup**: `<lane>/{logs,scratch,_quarantine,gate,keep}`, owned list, `<lane>/gate/commit-message-x458.txt` (M1, a blank line, M2-M6, each without its label; sha256 starts `25aceccffb7fcc4d`), sha256 in STATUS; `python3 -I <src>/clone.py '<clone>' seat`; `switch -c` at S2. **PRIOR WORK** (`gh api -X GET`): an open PR or branch on an owned path: STOP. Re-print WHY's lines (mismatch: STOP q). BASE suite `Ran 166`, `OK` (0: STOP).
2. **Tests first.** C and Rule 3; red-first exactly as predicted, else STOP.
3. **Rules 1.** The three blob shas above; `Ran 168`, `OK`; then mNoBudget, mNoReset, mNoCount, reds as predicted.
4. **Chain:** `git add` the 3; OWNED PATHS by program (plant `build/repo_rules.py`: fires; quarantine the plant); ONE whole run of the suite: `OK`; `python3 -I build/repo_rules.py .` clean at S2's count.
5. **CHECKS:** `python3 -I <src>/words.py` on message and added lines, exit 0 (drafter: `WORDS: clean (2 files)`); `(?<![A-Za-z])X4[0-9]{2}(?![0-9])` over both 0 (control `_X458_` fires); non-ASCII added 0.
6. **Commit, push, hosted.** ONE commit `-F`; the repo's configured identity only (no `git -c user.*`, no `GIT_AUTHOR_*`/`GIT_COMMITTER_*`; print `git log --format='%h %ae | %ce'`, equal to the configured email); push; `python3 -I <src>/hosted3.py <sha40> <lane>/logs --wait --total <T> --hardened-scan --unit 168 --floor 168` plus `--rules --skipped-linux --skipped-windows --guard-linux --guard-windows`, each S2's value (the four guard steps judge the real publish folders: their clean lines are the measure that the budget fires on none). **Main moved**: rebase (owned conflict: STOP), Steps 1, 3, 4 again; every value moved main's, unit and floor moved main's + 2. Hosted red: STOP, never re-run.
7. **CONTEXT:** ~70% no new step; ~75% `<briefs>/2026-12-11_B3035D_X458_HANDOVER.md`, last line `HANDOVER B3035D-X458: next <step> | done <steps>`.
8. STATUS: PRIOR WORK, red-first, mutant reds; FOR RECORDS at `<sha40>`: 498 met (budget, two cells); 130's wording point met (its other points open). **LAST LINE:** `READY B3035D-X458: <sha40>` | `STOPPED: NEEDS TUESDAY <q>` | `BLOCKED: <why>` | HANDOVER.

## READ LIST, HOLDS
Whole: `<project>/CLAUDE.md` (12166 B), `TPC` (9521 B). `awk` ranges at BASE: `RG` 1-104, 115-160, 257-391; `TRG` 1-95, 194-227, 575-632; `CI` 239-261. HOLDS: no device, tenant, Azure, HP or human message; no Jira write; quarantine, never delete; no seat id in repo or history.md; **no history.md entry, even at wrap: STATUS only**; a records file is never this seat's.

## Questions with defaults
Q1 an unpredicted red: (a) STOP q; (b) go on. Q2 a hosted guard step red on the budget: (a) STOP q naming the file; (b) raise the budget. Q3 a blob sha differs: (a) STOP q with the `diff`; (b) none.

## Stamp
- (S1) STAMP: Tuesday s545 at 10:23. Kit read whole with the Read tool (108 lines, 12212 B), drafter report B3035D read whole. Main = BASE = bb19c12c (GET by Tuesday this action), so no landing since the drafting base (checklist 16 does not arise). Source lines printed by Tuesday at bb19c12c (gh api raw) for every WHY sentence: RG:62-66 (the 'shorter than 256 bytes' sentence at :63; frame rates at :64-65), :121 MAX_MEMBER_BYTES = 1 << 30, :155 DER_LONG_FRAME_MIN = 1 << 16, :263 self.files = 0, :343 def judge_zip, :358 the member.file_size check, :366 self.judge(member_path, member_data, depth + 1), :386 self.judge(path, data, 0); CI:253 FLOOR=166 and :254-258 the Ran/floor/OK predicate; TPC:33/:55/:59 the FLOOR=N substitution; TRG:631 if __name__. Who-decided words in the kit: one hit, line 8 'product owner' about items 14 and 27, which this kit does NOT build: no decision is claimed for this lane. Outside the frame (checklist 11): the budget counts ZIP members only; (1) a non-ZIP container (tar, gzip, PKCS#7) is read whole as before (the kit's L5 names 'a file on disk is read whole' as the limit); (2) a member whose declared file_size understates its stream is cut at file_size by zipfile (drafter read CPython 3.14 _read1; the hosted runners' python is UNMEASURED: a hosted red there is Q2, STOP q); (3) the budget is per file on disk, reset at :386, so many small ZIP files on disk each get 64 MiB (by design, D2). Every STOP-severity check was RUN by the drafter on its prototype (report lines 29-49). The prototype is the drafter's; the blob shas after Rules 1-3 are its, so a mismatch is a STOP q, never a hand fix.
- (S2) BASE (main sha40; hosted Total T; guard counts; skipped; unit/floor; rules count): main bb19c12c819a55b1ef045375f0ac84c43f59e1eb (GET by Tuesday at 10:23; 0 open PRs). Its tree d088394ba0bd333f0029d2ccfb5163e92aafa856 EQUALS the tree of X453's pushed 4fa8e8fb (both read by Tuesday by gh api), whose hosted3 PASS (X453 STATUS line 14) gives: hosted Total T 6285; guards linux 48 windows 49; skipped linux 4 windows 21; unit 166 floor 166; rules 1217. So Step 6: --total 6285 --unit 168 --floor 168 --rules 1217 --skipped-linux 4 --skipped-windows 21 --guard-linux 48 --guard-windows 49. BASE blobs RG 3a96ef94b9, TRG 82fb253a18, CI 8ac516f1be (read by Tuesday: equal to the REFUSE line). Lane dir absent; matching-refs heads/b3035d 0 (control heads/b2836 4); x458 names in Briefs 0 (control x453 2).
- (S3) PANES AND SLOT: At the stamp the only seat pane is %0 (Tuesday); %1519 and %1520 are harness sleeper panes (KamilsMacStudio bash), not seats, and are no STOP. This lane takes no heavy slot. Other OXPd2 seats may launch beside this one during its run: X456 (lane PA), X457 (lane A2), R457 (records), X459 (panel idle/busy/timing fix: src/Datasec.Suite.Server/Panel/** , ServerHost.cs, the panel launcher page), and later Universal Print seats; none owns a build/ or .github/ path, so a new pane is NOT a STOP. A breach of OWNED PATHS still is.
- (S4) Q-ANSWERS: Drafter report Q1 (a) 64 MiB; Q2 (a) item 21 later, its own kit with a scanner run; Q3 (a) 274's host start goes to a heavy lane later; Q4 (a) kit size accepted. Kit Q1 (a) STOP q; Q2 (a) STOP q naming the file, never raise the budget; Q3 (a) STOP q with the diff. All Tuesday's, not Kam's.
- (S5) MODEL-AND-LEVEL: claude-opus-5-5 (models_latest.json level opus, read this action) -- build seat on a security surface (release guard), routing row C3 per the drafter (fleet/specs/model-routing.md:93) -- P1 OXPd -- 7d gauge 65% at 10:23.
- (S6) TOOLS-SHA (`<src>` files): clone.py 6dc8394528ea9f94f14a3fe15e738f7ae3e7c6d46b196d07b902750a3b688f62; hosted3.py 969fe376db2f8823f29610e3989e5b341fd0bae7df91209d203281f4acae44ce; words.py 1863886bb7e2a421b7cd05ad4d9caec05fda0f996d4c7054a9874866674217ea (heavy.py df9add82469efad09634dafcb6ae4c57f72999e909fce03799d3c2b121249c28, not used by this lane) (shasum -a 256 by Tuesday at the stamp; equal to B3030A's S6).
- (S7) HARD-STOP (start, push-by, READY-by, stop): start at launch; push by launch + 60 min; READY by launch + 90 min; hard stop launch + 120 min (write HANDOVER and stop).

READ-WHOLE-BY-TUESDAY: DONE
