STARTABLE: YES — once your stamp answers Q1, Q2 and Q3 in words: the read path is on main, the credential reaches the lab only through the earlier kits' pipe (never on a command line), and the kit needs one heavy slot for a 2-job lab build, then ONE `oxpd1 scan-profile` run.

# B2652A drafter report (commission B2652)

## BLUF
- **Kit:** `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-05_B2652A_SEAT-X277_oxpd2-m577-scan-profile-read.md`, 91 lines, 31820 bytes, sha256 `3244b7dd03632d0f90f22dcc1093cb7301c1021afc6668bee358f3ea69b9bd96`. Placed with `cp -n` from `<d>/kit.md`, `cmp` rc 0. It has six Stamp slots (S1 to S6) and the last line `READ-WHOLE-BY-TUESDAY: ____`, so 7 `____` lines.
- **Sidecar:** `<kit>.measured` beside the kit, 81 lines, sha256 `b38ad8ef134e3112761b47df0c8a2285278e228b43c2a658201b74968b8288fa`. `stamp_check.py --init` ran on `<d>/sc/kit.md`, a byte-equal copy. `<d>/gen/fill_sidecar.py` filled all 81 claims by program (each line holds the command and what it printed). The sidecar was placed with `cp -n`, `cmp` rc 0. **`stamp_check.py` on the PLACED kit printed `81 claims, 81 measured, 0 not measured`, rc 0.**
- **The read path:** `oxpd1 scan-profile` is on main `47a92982`. All 6 of PR 194's files hash to kit B2648A's THE FILES AFTER values (6 of 6).
  - Gate B2650 found: "The verb can make only the discovery-tree GET (no password) and the two profile reads" (`VERDICT.md:87`). **So the run sends three requests, not two.** The kit says this (D1, DEVICE CALLS). The commission says "the verb's two profile reads only", and the tree GET is the verb's own first contact.
  - The verb stops after a refused password (`Oxpd1Command.cs:1451` to `:1453`). Its list `Kinds` holds only the two profiles (`:1361`), and `Refuses` blocks every other kind (`:1364`).
- **The credential:** the verb reads the password ONCE from `--credentials-file` (`Oxpd1Command.cs:1411`).
  - The earlier device kits' runner `lab_run_env2.py` (sha `460b8ac7...`, unchanged) passes it through a mode-600 named pipe. It reads the value by NAME through `envsecret.py`, and it removes both names from the lab's environment.
  - **The command line, and so `ps`, shows only the pipe's PATH.** So the commission's `ps` condition does not arise. The credential path is still Q2 (STOP-class, default a).
- **Heavy slot: YES, one, for two short jobs** (a locked restore and a Release build of the lab project, through `heavy.py`). This follows kit B2532A line 123. X218, X227 and X228 each ran these in 1 s and 4 to 5 s (their STATUS files, RELAYED). The device run itself is not a heavy job (`lab_run_env2.py:26`).
- **Two new tools in `<d>/seat-tools/`, both pinned for Stamp S4:**
  - `prof2652.py` (sha256 `3c481355033a72ea9815db1ad92ba652a3a5dafcc14b0c986cef605e79f13e33`) builds the 11-row table from the saved lab output. Its selftest prints `SELFTEST: 10 of 10 PASS`.
  - `leak2652.py` (sha256 `37c37e5a4bcd4cb8ea98cd0328b057340dd5d18d4977fb6d2cd4303258a357e5`) counts, and never prints, the password and the M577's serial across every regular file the seat wrote. It plants a synthetic control value that must count 1. Its selftest uses a synthetic value only and prints `SELFTEST: 6 of 6 PASS`.
- **PREDICTED result:** no row's mark is predicted; what the M577 supports is UNMEASURED.
  - On a file shaped like the landed cell SP01's stub answer, the table tool printed `TABLE: scan 11 rows (10 supported, 0 not supported, 1 unmeasured); file profile Pdf Color Answered 200 applied Yes`. That checks the tool, not the printer.
  - Row 5 (original size = the printer's own default) is UNMEASURED by design: the profile lists sizes, not the default.
- **Main moved while I drafted.** It read `47a92982` at 19:27:53 and `2e356dc0c4570c70170fd4663e94a055497db1f0` at 19:39:58.
  - The compare shows ahead 1, behind 0, with 5 files, all under `src/Datasec.Suite.Panel/Apps/UniversalPrint/` and `tests/Datasec.Suite.Panel.UniversalPrint.Tests/`: PR 195 landed, and 0 open pull requests remain.
  - The kit builds whatever sha Stamp S2 names (`git switch --detach <S2>`). Step 3 checks D1's two file hashes, and they are unchanged by that commit (it touches neither file). **Either sha serves; S2 is your choice.** The kit's title and D1 name `47a92982`, so stamping S2 = `47a92982` keeps the text literal.
- `<d>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s421/d2652a/`.

## D-decisions (in the kit)
- **D1:** the landed verb with its usage line (`Oxpd1Command.cs:1278`) and gate B2650's quoted finding.
- **D2:** the credential by NAME through envsecret and the pipe. THE SECRET from kit B2532A applies word for word.
- **D3:** a `clone.py draft` clone, switched to S2, then two heavy jobs (one slot).
- **D4:** how each row is read.
  - Row 3 (original sides) is read from `plexModes`/`Simplex` (`scan.xsd:467`). X275's table pointed this row at `duplexFormats`, which is the binding list (`NotApplicable`, `Book`, `Flip`; `scan.xsd:1014`). That is a correction for the records pass, and the table records both lists.
  - Rows 7 to 10 use `Value<N>`, and each row also says whether `Value<N-1>` is listed.

## What I ran
- `date` (first: `Sat  5 Dec 2026 19:27:29 AEDT`).
- `gh api -X GET` under OXPd's `GH_CONFIG_DIR` only:
  - `commits/main` at 19:27:53 (`47a92982`, parent `c60fb985`) and at 19:39:58 (`2e356dc0`);
  - `pulls?state=open` (1, then 0);
  - the tarball of `47a92982` into `<d>/base`: 1385 entries, 0 naming `certificates`, `/keys/`, `.key` or `.pem` (control `src/` 697);
  - `compare/47a92982...2e356dc0`.
- Reads with `grep -n`, `sed -n`, `awk` and `shasum` over `<d>/base`, the commission, DRAFTER_RULES whole, and kits B2647A (whole), B2648A (lines 1 to 64, 174 to 183, 203 to 205, 222 to 246), B2532A (sections), B2547B (lines 1 to 40) and VERDICT B2650 (whole).
- X275's STATUS whole. C-293 by `awk` between its heading (3632) and C-294's (3658). BACKLOG items 299 and 348 by line.
- EXPIRING-GRANTS by `grep -n M577`, which returned rows 18 and 25 only. X227's and X228's STATUS by `grep`.
- The four runner tools' sources: `lab_run_env2.py`, `envsecret.py` and `clone.py` whole, `heavy.py` lines 1 to 60, and their sha256, all equal to kit B2532A's.
- Saved run files of other lanes, counts only: X62's `b2044/session/r04-agents-before/oxpd1-client.log` and `r02-probe/02-discovery-tree.txt`. Neither has `serial` (0; controls `DiscoveryTree` 1 and `Revision` 31), so the tree is not expected to carry the serial. X275's `sn-needle.x275`: 1 line, holding 1 match over X275's `r1-attrs.txt` (the control) and 0 over its STATUS and table. The value was never printed.
- `tmux list-panes -a` (19:30:52): `%0 main`, `%1533 main`, `%1519 tmux`, `%1520 tmux`, `%1534 tmux`, `%1535 kernel_task`. None is named for an OXPd kit.
- `<project>/.tools` names `x277|b2652` 0 times (control `b2647a-x275` 1). `heavy-slots` reads `2\n`, and there is no `wave1-heavy.lock.d*`. `<project>/.tools/dotnet/dotnet --version` printed 10.0.404. `LC_ALL=C uptime` at 19:35 showed load 1.24.
- Both tools' selftests. The table tool ran over `<d>/proto/s1-shape.out`, which is SP01's stub lists with the M577's address (30 `profile` lines, equal to SP01's own `25 + 1 + 4` assertion).
- `leak2652.py --selftest` ran against a COPY of `envsecret.py` in `<d>/proto/gate/`, with synthetic values only. It never called `password()` on the real file.
- `stamp_check.py --init`, the fill program, and `stamp_check.py` on the placed kit.

## What I did NOT run
- **Nothing on the printer:** no ping, IPP, OXPd, HTTP or EWS to `192.168.8.157`. The Step 5 run is NEVER RUN. Every PREDICTED device line comes from the landed cells' stub (an ASSUMPTION; gate B2650 says the same at `VERDICT.md:91`).
- No clone, no build, no `heavy.py`, no lock, no lab process.
- No `.env` was opened and no credential was read. `envsecret.py` was never run in `--shape` or real mode by me.
- No Azure, Jira, mail or board. No `decision_queue.sh`.

## Chain step inputs
| Step | Inputs | From |
|---|---|---|
| 0 | the kit, Stamp S1 to S6 | Tuesday's stamp |
| 1 | the three records; `<project>/.tools` | at BASE |
| 2 | the six tools; the credentials file by NAME (`--shape`) | `<src>` and the two runner folders; Tuesday's `.env` |
| 3 | origin at Stamp S2 (by `clone.py`); the project's dotnet; a heavy slot | GitHub; `<project>/.tools` |
| 4 | the network | the printer on (S6) |
| 5 | the dll and `<lane>/session` (Step 3, made at Step 5); the pins `<P>` | Step 3; X228's STATUS |
| 6 | `<lane>/logs/s1-scan-profile.out` | Step 5 (the runner saves it) |
| 7 | `<lane>`, STATUS, the BRIEF copy; X275's needle and `r1-attrs.txt` (read in place) | Steps 0 to 6; X275's lane |
No step needs a file that a later step makes.

## Questions for Tuesday (defaults assumed in the kit)
| Q | Topic | Default |
|---|---|---|
| **Q1 (STOP-CLASS)** | device contact | **a**: ONE scan-profile run (the tree GET with no password, then the 2 profile reads), pinned to X228's `<P>` (NEWPIN2). No first contact. Exit 4 means STOP before any password is sent. b: an `oxpd1 read` first contact first (two more TLS connections; nothing sent) |
| **Q2 (STOP-CLASS)** | credential path | **a**: by NAME through envsecret and lab_run_env2's pipe. `ps` shows the pipe path only. b: hold (no other path is landed) |
| **Q3 (STOP-CLASS)** | "neither value appears" | **a**: `leak2652.py` counts the PASSWORD (expected 0; the planted control must count 1) and the serial (expected 0; its control must count 1) across `<lane>` and the seat's Briefs files. The USER value is not counted: it must be the fixed word `admin` (exit 31 otherwise), which the kit and the code print. The tool imports `envsecret`, an exception to B2532A's "no program of your own" rule, pinned by S4. b: rely only on the runner's exit-30 guard over the lab output |
| Q4 | build source | `clone.py draft` then `switch --detach <S2>`. Alternative: the S2 tarball by `gh api` |
| Q5 | row reading | D4 (`plexModes` for row 3; `Value<N>` for rows 7 to 10, with `Value<N-1>` also printed) |
| Q6 | file profile pair | `Pdf`, `Color` |
| Q7 | addressing | `2004`, as X228's runs used. Alternative: 2005 (UNMEASURED here) |
| Q8 | gate | none |
| Q9 | names | `b2652a-x277`, pane `Datasec/OXPd2-X277`, label `s1-scan-profile` |
| Q10 | beside | any seat that does not call the M577; the heavy slot is shared through `heavy.py` |

## UNMEASURED
- Every scan row's mark on the M577.
- Whether the M577 answers either profile read at all, accepts the `admin` user for them, answers in the 2010_04_14 shape and not `BasicOptionsProfile2`/`3`, or answers with `--addressing 2004` on the Scan service.
- Whether `<P>` is still the certificate on both ports. It was last measured 2026-12-03 by X228.
- The printer's own default original size (row 5).
- How long the run takes. That the discovery tree carries no serial is inferred from X62's saved tree, not measured today.

## Outside the fences (disclosure)
- A hook refused one Bash call before it ran (an `======` separator). I re-issued it with `----`.
- A hook refused a recursive `grep` over `fleet/state` before it ran. I re-issued it with a named file.
- **I sent stderr to `/dev/null` once**, in a `grep -rl` over X62's `b2044/session` that listed the names of files holding `serialnumber`. It printed two names under `r03b-device-info-2004/`. I did not open those files.
- I read other lanes' saved files (X62's `b2044`, X275's `b2647a-x275`) by counts and names only. No serial value or credential was printed. Nothing in their lanes was written.
- Writes: everything under `<d>`, plus the kit and sidecar (each written once with `cp -n`) and this report (one new file).
  - I changed my own scratch programs in place three times with a small Python replace (`prof2652.py` twice, `leak2652.py` once, `fill_sidecar.py` twice), all before they were pinned or placed.
  - The fill program's step-0 check made `<d>/sc/step0-copy.md` with `cp -n`.
- **Nothing was deleted.** The selftests' folders are kept (`leak2652.py` uses `mkdtemp`, never a self-cleaning temp dir).

LAST READ: main 2e356dc0 (PR 195 landed onto 47a92982) at 19:39:58; kit placed just before the `date` that printed 19:39:53 AEDT Sat 2026-12-05
