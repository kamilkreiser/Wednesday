STARTABLE: YES (kit X242, stamp_check exit 0, 97 of 97 claims measured; 9 stamp slots left as four underscores for Tuesday)

# B2581C drafter report: lane C, seat X242, sweep lane OX9 (release and CI), OXPd_2

Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-04_B2581C_SEAT-X242_oxpd2-release-guard-g3-formats.md` (+ `.measured`). Scratch: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s379/d2581C/` (the launch message's path; the commission names `s378/d2581C`, which holds the first drafter's partial scratch, read as unverified input and NOT written to). Drafter clocks: first `date` 15:57:12, last before the report 16:13:08 AEDT, Fri 4 Dec 2026.

## BLUF
- Lane OX9's four items re-measured at OXPd main `a1c8eadc` (pull request 165): **owed 11 and owed 23 are OPEN** (G3 does not see lzma-alone, zlib, an ISO 9660 image or a compressed .NET single-file host: `release_guard.py:61`-`:67` names them as not seen). **OXPD2-25 is OPEN for one part only** (R6's false refusals not named or pinned; H8 is closed at main by `repo_rules.py:62`-`:63` and cell K07). **Owed 27 is half DROPPED:** both `setup-dotnet` pins are `0f4a354d...` = tag `v6.1.0` = the newest release (GET of releases and tags; control `v6.0.0` -> `a98b5685...`); its `.pdb`/`web.config` half is a packaging decision (Q-C5).
- The kit: G3 also fires on lzma-alone, zlib outside plain text, ISO 9660 (three offsets) and a .NET bundle (marker with a non-zero offset); R6's five by-design refusals named in the Limits and pinned by K19. 4 files M, 0 added, 3 cells, FLOOR 149 -> 152, 13 mutants, no .NET, no heavy slot, ONE G1 gate (Opus).

## Facts re-measured (instrument; control)
1. main `a1c8eadc0483b162a71b898f8ccd27cb75885bd4` (`gh api -X GET git/ref/heads/main`); open PRs 0; last commit on `build/` and `.github/` `67fecf50` (PR 155) by `commits?path=`. Tarball 1099 files, key paths 0 (`grep -c -i -E`; control file count 1099).
2. BASE whole unittest `Ran 149 tests`, `OK` (11 s, no stall); census 149 = FLOOR (`grep -c -E '^[[:space:]]+def test_'` per file; column-1 0).
3. Main's push run 47265771367 (4 jobs success at attempt 1; logs by GET): total 4786 both legs, skipped 4/21, guards 48/49, edition 46/47, `RULES: clean (1099 files)`, `Ran 149 tests`.
4. Red first on the prototype: `Ran 152`, `FAILED (failures=3)` (floor, K17, K18); after the guard program and the rules program `failures=1` each; after FLOOR `Ran 152`, `OK`. `repo_rules.py` in scratch gits: BASE and prototype `RULES: clean (1099 files)`.
5. Mutants: `MUTANTS: 13 of 13 MATCH, 13 of 13 undone equal` (one whole suite per row); `mutants_c3.py --list` `LIST: 13 mutants, 1 suites, 6 cells`.
6. False-finding scan: BASE's and the prototype's guard over 358 real publish folders under `OXPd_2/.tools/*/out/` (incl. today's X234/X236 folders of main's 48/49/46/47 shape): `FOLDERS 358 SAME 358 DIFF 0`, all rc 0. Control: a copy with a planted lzma-alone file -> `DIFF`, `GUARD: G3 planted.bin`.
7. Bundle marker: the six .NET 10.0.15 host templates (linux, win, osx; apphost and singlefilehost) and three published hosts each hold it once, preceded by `0000000000000000` (`sig.py`). An earlier attempt with sha256(".net core bundle") as the marker found 0 in all: that guess is NOT the marker; the explicit 32 bytes are.
8. Added lines 126: `words.py` `WORDS: clean (1 files)` (control `CONTROL FIRED: 13 of 13`); B/X id scan 0 (control 2); sleep/subprocess/socket/urllib/requests 0; 40/64-hex 0 (control 1); non-ASCII 0; lines over 120 chars 0.
9. Kit text: underscore-aware name scan 0 (control 1); card-id shapes 0.

## What came from the first drafter (unverified input) and what was done with it
Its four apply programs and 11 mutant rows were copied (`cp -n`) and RE-RUN on a fresh tarball: each applied, each PREDICTED sha256 is this drafter's measurement. Its runner `run_mut_b2581c.py` was read whole and used. This drafter ADDED two R6 mutants (`mR6QuoteAnywhere`, `mR6KeyMarkerOff`), whose expected sets came from a probe run first, so K19 (a pin, green at BASE) has rows that turn it red. The five runners equal kit X221's THE TOOLS sha256 (compared).

## D-decisions (Tuesday's defaults, in the kit)
D1 owed 11 formats; D2 owed 23 bundle; D3 OXPD2-25 Limits sentence + K19 pin; FLOOR 152; drop owed 27's pin half.

## Q-questions for Tuesday (each with a default)
- Q-C1 one round for owed 11, 23 and OXPD2-25 (default yes).
- Q-C2 zlib in plain text stays clean; a UTF-8 text that starts with two zlib-valid bytes is G3 (default; named in the Limits).
- Q-C3 no real single-file publish (default; a heavy slot beside A and B otherwise).
- Q-C4 no local .NET run (default).
- Q-C5 owed 27 `.pdb`/`web.config`: not this lane (default).
- Q-C6 gate B2546-X221's M1-M3, I1, I2 on `test_oxpd1_edition.py` (still open at main: `PACKAGE_RUN` `-t \S+` at `:52`, `#` skip at `:171`): not this lane (default: to the records pass; no BACKLOG line holds them, since BACKLOG.md is unchanged since 3 Dec 02:10 per the sweep).
- Q-C7 ONE G1 gate, Opus (default). Q-C8 names X242 / `b2581c-x242` / `b2581c/x242-release-guard-formats` (default).

## NEEDS KAM
None. (Owed 27's `.pdb`/`web.config` ship question may become one when a packaging lane starts; not now.)

## UNMEASURED
A real bundle's header offset bytes (GENERAL KNOWLEDGE; no single-file publish run). `.private`/`.permissions.push` of the repository. `heavy-slots` (not read: no heavy job). The seat's Step 7 checks on a staged tree (NEVER RUN). `CLARIFICATIONS.md` (Step 0 reads it). Whether PR 142's gate findings beyond B2511's last line touch this lane (only its last line was read).

## Outside the fences (disclosure)
Read in Tuesday's tree: the commission B2581, the morning commission B2561, sweep B2580, DRAFTER_RULES, kit X221 whole, gate B2546-X221's verdict (lines 53-93), gate B2511's last line, and three in-flight kits by `grep` lines only (X239, X238, X237). Read in OXPd_2: `BACKLOG.md` items 11, 23, 27, 67, 129, `CLAUDE.md` lines 1-20 and 82, the `.tools/` listing, host template binaries and 358 publish folders (read-only, by `release_guard.py` and `sig.py`); Jira OXPD2-25 by GET. `tmux list-panes` read. No write in any project, no Jira write, no push, no az/ssh/docker, no host HTTP. The `.measured` sidecar marks 4 claims (`.private`, `.permissions.push`, `true`, `heavy-slots`) as NOT run by the drafter rather than as measured.
