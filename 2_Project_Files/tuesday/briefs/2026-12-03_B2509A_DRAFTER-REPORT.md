STARTABLE: YES

# B2509A drafter report: lane OA1 release, seat X208, OXPd_2 (`oxpd2-oa1-release`)

Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-03_B2509A_SEAT-X208_oxpd2-oa1-release.md` (sidecar `.measured` beside it; `stamp_check.py <kit>` printed `118 claims, 118 measured, 0 not measured`, rc 0, at 05:37:38). Scratch `<d>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s366/d2509A/`. Seat tools `<d>/seat-tools/` (11 files, sha256 in the kit's THE TOOLS; `heavy.py` is Tuesday's to place, S8). Drafter clocks by `date`: first `Thu  3 Dec 2026 05:21:23 AEDT`, last before this report `05:37:38 AEDT`.

## BLUF
- **One round, six items, Python and one workflow file, 0 .NET files.** The lane covers owed 274 (F1 the route boundary, E08 widened to every Server source, F2 the upload folder binding), owed 14 / OXPD2-24 (a new packaging case binding `docker build` to the folder its guard judged), owed 11 and the OXPD2-25 format list (lzip, xar, squashfs, WIM, OLE, a v7 tar by checksum; zlib named a limit), OXPD2-25's open H8 (R6 refuses a block indicator after an expression), and owed 27's pin half (`actions/setup-dotnet` v6.0.0 -> v6.1.0, both legs). Owed 23 is narrowed by nothing in this round: it stays OUTSIDE THE FRAME (Q-A8).
- **The drafter built and ran the whole change in scratch.** Four programs change the files of a copy of BASE. Run over that copy, Python `unittest` printed `Ran 140 tests` / `OK` and `repo_rules.py` printed `RULES: clean (1020 files)`. A red-first run gave `FAILED (failures=5)` (the floor test, K01, K02, K04 and K07), and all 8 mutant rows gave `MUTANTS: 8 of 8 MATCH`. The seat runs the same programs over its clone and checks each file's sha256 against the PREDICTED value. It types no code.
- **No release-mode line is written.** The deny-list has 0 fingerprints, and the product owner's card on the CA fingerprint is open. When the fingerprint lands, adding `--release` to the guard step before `container image` already satisfies the new K05/K06 cases.
- **Gate: ONE G1 gate** (the release guard is a security surface; precedent gate B2466 on lane X183). Model: Opus. Round 1 of 2.

## Model (quoted)
`<project>/CLAUDE.md:7`: "**Model:** every agent on this project runs on the newest Opus; Fable only where a need for it is flagged first (the product owner's word of 2026-11-21, C-56: ...)". The model id is `claude-opus-5-5` (`0_Brain/dashboard/data/models_latest.json:17`). The routing row is C2 (`fleet/specs/model-routing.md:92`), overridden by the project rule. The gate row is G1 (`:108`).

## Facts re-measured at source (instrument; control)
- OXPd `main` = `8221dd3265ab1e1dc7e5c85d62b3b07a00b9687c` (`gh api -X GET git/ref/heads/main`, 05:21:53). The open PRs are 141 only (head `3c052718`; PageScan files only). `matching-refs/heads/b2509` returned 0 (control: `heads/b25` returned 1).
- The BASE tarball (GET) holds 1019 files; `repo_rules.py` over it printed `RULES: clean (1019 files)` (an index made in scratch only). `unittest` at BASE: the per-file `def test_` census gives 4+12+7+43+54+13 = 133 = FLOOR.
- Owed 274 is open at source: `release_guard.py:112` `ADAPTER_ROUTE = b"/oxpd2/"` (`grep -n -F`), and E08 reads `ServerHost.cs` only (`test_oxpd1_edition.py:227`, Read).
- Owed 14 / OXPD2-24 remainder: `ci.yml:83` `docker build` packages `out/linux` (`Dockerfile:6` `COPY out/linux/ ./`) after a guard without `--release` (`ci.yml:81`). `--release` appears 0 times in `ci.yml` (control: `release_guard.py` appears 4 times).
- Deny-list: `grep -c -v -E '^#|^$'` returned 0 (control: comment lines 6).
- Owed 27: the pin is `a98b5685` = tag `v6.0.0` (GET `matching-refs/tags/v`). `v6.1.0` was published 2026-11-03 and points at `0f4a354d` (also tag `v6`). `actions/checkout@3d3c42e5` = `v7.0.1`, the newest release, so it is not moved. In X202's saved hosted logs the old pin's line `Download action repository 'actions/setup-dotnet@a98b...' (SHA:a98b...)` occurs 2 times. That gives the line form Step 8 checks with the new sha.
- OXPD2-25 (Jira GET): the two named shapes were closed by PR 19 (`repo_rules.py:313` to `:320`). H8 is still open at `:317`/`:318`/`:324` (K07 is red at red-first). "cpio binary in one byte order" is DROPPED, because both orders are at `release_guard.py:99`.
- Server sources: 24 `.cs` files, 20 of them outside `Oxpd2/` (`find`). Outside `Oxpd2/`, `oxpd2` occurs in `.cs` files only in `ServerHost.cs`, every time inside the switch (`grep -r -i -l`; K03 is green over BASE's files).
- `.tools/` holds 0 names matching `x208|b2509` (control: `x20` 3). `heavy-slots` reads `2\n` (`od -c`). The repo reports `.private` / `.permissions.push` as `true true`. `.tools/dotnet/dotnet --version` printed `10.0.404`. Load was `4.32 4.13 2.95` at 05:30.

## D-decisions (Tuesday's defaults; each one is a Q in the kit)
D1 G4 boundary `/oxpd2(?![a-z0-9])` plus the UTF-16LE form. D2 K03, every Server `.cs` outside `Oxpd2/`. D3 the upload binds its folder (E10's third plant gains `path: out/linux`). D4 the new packaging case. D5 the formats plus `is_tar_header`. D6 H8. D7 the pin, FLOOR 133 -> 140 and REVIEWED_WORKFLOW `0cb0af4f...` -> `d5706285...` (MEASURED by the file's own `workflow_sha256`; the rules and scan job fingerprints are unchanged, `True True`).

## Questions for Tuesday (each with its default; the kit carries Q-A0 to Q-A9, Q5 and Q6)
1. **Q-A2 G4 boundary.** Default: any byte that is not a letter or digit, or the end of the text (wider than owed 274's list).
2. **Q-A3 zlib.** Default: a named limit, because a text file starting `x^` passes zlib's mod-31 check (DERIVED).
3. **Q-A4 the pin bump.** Default: move both legs to v6.1.0.
4. **Q-A5 `.pdb` / `web.config`.** Default: not decided this round.
5. **Q-A6 owed 11, reading inside non-ZIP archives.** Default: fail closed is the design, and the records pass may record that after landing (Tuesday's call).
6. **Q-A7 the edition host start (274 F4).** Default: not in this lane; it needs a port block.
7. **Q-A8 owed 23.** Default: not in this lane. The single-file bundle marker is UNMEASURED.
8. **Q-A9.** Default: no local whole-solution run, since no .NET file changes. This saves heavy slots beside OA2 and X204 to X207.
9. **(report only) Carry the K03 fence into lane OA2's kit (X209), which is drafted concurrently.** Default: yes. The fence: "no text `oxpd2` (any case) in a Server `.cs` outside `Oxpd2/` unless inside `#if !SUITE_EDITION_OXPD1`". Without it, an OA2 comment such as `// OXPD2-75` in a Panel file would turn K03 red on the main that holds both lanes.
10. **(report only) OXPD2-25's leftovers.** These are owed 67's false refusals and the reviews' other mutant survivors. Default: records work, not this lane. Whether OXPD2-25 closes after H8 lands is the records pass's call.

## Chain inputs (rule 4: each input is produced by an earlier step or exists at BASE)
| Step | Inputs | Produced by or present at |
|---|---|---|
| 0 | kit, Stamp S1-S8 | Tuesday's stamp |
| 1 | `<src>` (11 files) and `heavy.py`; the origin; S2's numbers | drafter's scratch; Tuesday (S8); GitHub |
| 2 | the files at BASE | Step 1 clone |
| 3 | the four BASE publishes; `apply_guard_b2509a.py` | Step 1 (`<lane>/out`, `<lane>/gate`) |
| 4 | the clone at BASE; the four programs, the test file | Steps 1, 3 |
| 5 | the green tree; `mutants_x208.json` (Step 1 copy); empty `<lane>/keep` | Steps 1, 4, 5 |
| 6 | the green tree | Step 5 |
| 7 | the staged tree; `words.py`; the message file | Steps 6, 1; a file written before 7 |
| 8 | the commit; `origin/main`; `hosted3.py` | Steps 7, 1 |

## Checks of the kit run on a real output (DRAFTER_RULES: STOP-severity checks)
- Run by the drafter, with a PASS and the control fired: red-first (5 named failures; the control is the green run, `OK`). All 8 mutants MATCH, each `undone equal True` (the control is each row's red). `RULES: clean (1020 files)` (the control is BASE at 1019). The `apply_ci` printed fingerprint equals the value `test_the_whole_workflow_is_the_reviewed_text` accepts (green). The `stamp_check` sidecar exits 0.
- **NEVER RUN, and marked so in the kit:** Step 3, the new guard on real publish folders (no dotnet in a drafter). The pin's red proof in `<lane>/scratch/pin-red/`. Every check under Step 7 on a staged tree. `mutants_c3.py --list` (the tool was not invoked; its `LIST:` line is DERIVED from `:97`). `hosted3.py`. The hosted `Download action repository` line with the new sha.

## UNMEASURED
- Whether the new G4 boundary, the six new magic values or the v7-tar checksum fire on a real publish file. Step 3 measures this before any commit; a hit is a STOP.
- Local guard counts. X183's STATUS shows local 40/41/38/39, plus a 42 and an edition 40 in some runs, so a local count that differs is RECORDED, not a STOP.
- The format bytes against real lzip, squashfs, WIM and OLE files. They are DERIVED from the public format descriptions; the cells plant the same bytes. The hosted runner's Python version. Whether `actions/setup-dotnet` v6.1.0 installs SDK 10.0.404 from `global.json` as v6.0.0 does (the hosted legs prove it).

## Outside the fences: disclosure
- Writes are limited to this report, the kit, its `.measured`, and `<d>/**`: base and proto copies, red copy, `seat-tools/`, programs, Jira dumps, `measured.first-init` (moved there with `mv`, not deleted, after a text fix re-keyed the sidecar) and `stamp_check.out`. I ran `git init`/`git add` only inside `<d>/base` and `<d>/proto` (scratch copies, not a project repo) so that `repo_rules.py` could list files. I ran Python `unittest` in scratch only; no dotnet ran and no lock was taken.
- Reads outside Tuesday's tree, all read-only:
  - OXPd `BACKLOG.md` and `CLAUDE.md`.
  - `<project>/.tools/` listing and `heavy-slots`.
  - X202's saved hosted logs (`.tools/b2502-x202/logs/hosted/*`, one grep for the setup-dotnet line).
  - X183's STATUS and Step-0 kit in `1_Project_Definition/Briefs/` (a grep for guard lines).
  - Nothing under `Source_Documents/`, `3_Access_Keys/` or a key folder. `4_Credentials/.env` was read only in-process by `jq.py` for the Jira GETs; no token was printed.
- Network was GET only:
  - Jira: OXPD2-24, 25, 8 and 73.
  - GitHub (OXPd): main, pulls, matching-refs, repo, tarball.
  - Public `actions/setup-dotnet` and `actions/checkout`: releases, refs, the v6.1.0 release body.
- Three Bash calls were refused by hooks before they ran (an unquoted `======`, an `rm -rf` of a scratch `.git`, and a `git -C $VAR init` the hook could not resolve). None had an effect; each was redone in the allowed form. One command held a no-op subshell `( cd_unused=1 )` with no `cd`.
- The kit names no person and no card id. The report names no card id in the kit's sense: the open fingerprint card is described, not named.
