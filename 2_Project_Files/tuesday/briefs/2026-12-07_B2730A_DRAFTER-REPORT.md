STARTABLE: YES - after the stamp, once X309, X313 and X316 have landed on main
Read list: 37871 bytes before the stamp text (kit 18372)

# B2730 lane A, drafter report: seat X314, the test server to the new main

**In short.** The kit and its deploy tool are ready to stamp. The deploy is an image swap and carries nothing else: nothing the image build or the server's start reads has changed since the image now running. Three Azure writes, each once. No az line of the tool has run on Azure.

## Files
| File | What |
|---|---|
| `briefs/2026-12-07_B2730A_SEAT-X314_oxpd2-test-server-new-main.md` | the kit; `.measured` beside it |
| `<d>/seat-tools/vm2729.py` | the deploy tool, sha256 `32feab07ed88123bbc91f7fc904f9d44aa6d2ca96f56dc8495048b1fdba52dac` |
| `<d>/seat-tools/dep2339.py` | its login part, unchanged, `d6b09c23fa1fef67ad180ae355ef1367a418074d0c78b4326b1e28a4a5ad4c40` |
| `<d>/seat-tools/stamp_x314.py` | yours at the stamp, GitHub reads only, `9b38a10910b3c3ed2f770a0b5dd0fdbca6fbe8a3a9af4a758e2ae96c00f59bd9` |
| `<d>/vm2717_to_vm2729.diff`, `<d>/hunks.txt` | the difference from X307's tool, and its 217 hunks numbered |

`<d>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s461/d2730a`. `clone.py` and `heavy.py` come from X307's lane: `6dc8394528ea9f94f14a3fe15e738f7ae3e7c6d46b196d07b902750a3b688f62`, `df9add82469efad09634dafcb6ae4c57f72999e909fce03799d3c2b121249c28`.

## What you do at the stamp, in order
`<t>` = `<d>/seat-tools/stamp_x314.py`. `<BASE>` = main after X309, X313 and X316 landed, 40 characters.
1. `python3 -I -B <t> boot <BASE>`: must end `BOOT: PASS`.
2. `python3 -I -B <t> packaging <BASE>`: must end `PACKAGING: PASS`.
3. `python3 -I -B <t> inputs <BASE>`: must end `INPUTS: 0 changed, 0 setting lines`. **This is the check that lane C added no setting.** It lists every added C# line that reads a setting and every added source line, READMEs included, that names a `Suite:` key. A line that only rewords a README is not a new setting: read it. A setting the server must be given is a STOP, because this tool adds none.
4. Take the two texts from the landed code: `start_text` is `HubText.StartHeading` in `src/Datasec.Suite.Panel/Hub/HubStrings.cs`; `again_text` is `PanelText.ErrorSignInAgain` in `src/Datasec.Suite.Panel/PanelStrings.cs`. Today, not landed: "Sign-in does not start on this page" (X309's head `d679bce5`) and "You need to sign in to use the apps." (X313's frozen text).
5. `python3 -I -B <t> write <BASE> '<start_text>' '<again_text>' <d>/stamp/stamp2729.json`: must end `STAMP: PASS <path> sha256 <hash>`. It repeats 1 and 2, checks that `<BASE>` is main now, and checks that each text is on one line of its file at `<BASE>` and on none at `89f9a3b5`. So it refuses until X309 and X313 have landed.
6. `python3 -I -B <t> x316 <BASE>`: must end `X316: PASS`. It checks that both printer callers name 2004/08, which is lane C's default design (its Q-1 a). If you choose its Q-1 b or c, this check does not fit: read the landed callers instead.
7. Copy `vm2729.py`, `dep2339.py` and the new `stamp2729.json` into one new folder; run `--selftest` and `list` there for S8. Use that json, never the made-up one in `<d>/seat-tools/`, which exists for the selftest.

Expected from 7 (MEASURED with a stand-in stamp on `bd6f12b1`): `SELFTEST: 317 of 317 PASS`, and `LIST: 39 entries, 5 write entries (up-img, upd, restart, back, restart-back), 1 probe, 19 refused entries, 0 entries off their form, 7 of 7 read scripts on their pins, 2 of 2 write templates on their pins`.

## What you change in kit B2729B (X315) at its stamp
X314's STATUS path: `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/1_Project_Definition/Briefs/2026-12-07_B2730A_X314_STATUS.md`.

| Line | Now | Change to |
|---|---|---|
| 104 (REFUSE) | `READY B2729A-X314:` | `READY B2730A-X314:`. Without this X315 refuses to start. |
| 120 (S2) | `<B>/2026-12-07_B2729A_X314_STATUS.md` | the path above |
| 62 (read C) | PREDICTED: the printer refuses the sign-out call, sent in 2005/08 | false once X316 is deployed. Say which version the call now uses and that its result on the M577 is UNMEASURED. |
| 114 (Q-2) | "although the sign-out call is PREDICTED to fail" | the same reason |

Also line 84 of X315's sheet, `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s460/d2729b/step_sheet_template.md`, tells him the sign-out message "uses a format this printer refused in an earlier test". Reword it before filling the sheet. Line 24 of X315's `.measured` file belongs to the literal on line 104; run `stamp_check.py` on that kit again after the change.

## The comparison since the running image (MEASURED, two whole trees, 1135 files each)
| From `89f9a3b5` to | Files changed | In `packaging/`, `deploy/`, the root, `ci.yml`, `release_guard.py`, csproj, lock files | Settings added |
|---|---|---|---|
| main `bd6f12b1` (GitHub, 07:56:39) | 8: 5 under `src` (Universal Print and two READMEs), 3 tests | 0 | 0 |
| X309's head `d679bce5` | 12 | 0 | 0 |

The control, the same read from the older `1dd593c6`, finds 7 setting lines, among them the panel key. X313 changes three files of `src/Datasec.Suite.Panel` and tests (its kit). X316's kit is written (B2730C, unstamped, no report yet when I finished). Its D1 says "No new setting; the device table is unchanged" and its owned paths exclude `packaging/`, `deploy/` and every csproj. Its alternative Q-1 b would add an optional setting whose default is 2004, so even that needs nothing from this deploy.

## The tool
`vm2717.py` could not do this job unchanged: its main, its before values and its settings write are fixed in its text, and its page check looks for the old page. The code hunks map to the commission like this (numbers as in `hunks.txt`):

| Commission B2729, lane A | Hunks |
|---|---|
| Seat, lane, pane and file names; B2730's `B2730A` | 1, 3 to 9, 15, 22, 23, 34, 40, 48, 55, 62, 66 to 69, 90, 95 |
| "takes one 40-character sha at the stamp ... a refusal on a mismatch" | 2, 10, 46, 47, 94 |
| "the same settings ... proved unchanged"; "no setting added" (the settings write taken out, `keepcheck` added) | 12, 13, 29, 36, 37, 41, 42, 45, 49, 50, 53, 54, 56 to 60, 63 to 65, 70 to 74, 87, 88, 92, 93, 96, 97, 215, 216 |
| "the same stored files" (one digest over the record files) | 16 to 18, 30, 32, 61, 76, 77 |
| "each show the new text ... no injected header" | 11, 14, 19 to 21, 31, 33, 51, 78 to 86, 91 |
| "A way back ... the exact entry ... the condition" | 24 to 28, 35, 38, 39, 43, 44, 52, 75, 89, 217 |
| "Its selftest passes whole, its mutants are killed" (the fake server, the dry runs, the cells) | 98 to 214 |

- **Selftest:** 317 of 317. **Dry runs against its own fake az:** fire 53 of 53 steps, refuse 299 of 299.
- **Mutants:** 45 of 45 killed on this exact file, control 317 of 317 (`<d>/mutants-2.out`).
- The first drafter's mutant run, read from its logs, had three survivors: a result without `keepcheck`, an upload without the pages' before read, and a store read without its digest. My own first run had two more: the way-back judge without its image check and without its health check. I added cells for all five. I also added a rule that shuts the way back for 20 minutes after the restart while no boot has been judged.

## Decisions the drafter made
- **The seat runs the way back itself only when the new image does not boot or does not serve.** The entries are `back`, then `restart-back`, to `datasec-suite-server:89f9a3b54745`. For any other FAIL the seat stops and asks, and stays logged in for 30 minutes, because the tool allows one login.
- **A main that moves after the stamp is not a STOP.** The seat builds the stamped sha. X307's kit stopped on it.
- **The pages are read before any write too,** and both new texts must be absent. So the check after the deploy is shown able to fail.
- **No header of curl's own** is sent to the two pages. The M577's `User-Agent` and `Accept` are UNMEASURED.

## Questions (2; one STOP-class)
- **Q-1 (STOP-class, S3 must answer):** the seat runs the way back itself in those two cases. Default yes; otherwise the test server may stay down until you answer.
- **Q-2:** no separate review gate, as for X307. Default yes.

## WAIT LINES
- `STOPPED: NEEDS TUESDAY` (after a `KEEP`, `STORE`, `PAGES` or `LISTENER` FAIL the seat looks for an ANSWER for 30 minutes)
- `STOPPED: NEEDS TUESDAY way back run,` (the old image was put back)
- `BLOCKED:`, `HANDOVER B2730A-X314:`, `READY B2730A-X314:`

## Checked
- `stamp_check.py`: 34 of 34, exit 0. Two of those lines say NOT run: the `merge-base` and `switch --detach` in the seat's clone, because I made no clone.
- STOP pairs (path and sha256) hashed by program in the last pass: **4 of 4** (`vm2729.py`, `dep2339.py`, `clone.py`, `heavy.py`). `stamp2729.json` is the fifth; it exists only at the stamp. Also equal: `vm2717.py` `789d9091...`, `boot.sh` at main, X307's image file.
- `stamp_x314.py`: `boot`, `packaging` and `inputs` PASS on `bd6f12b1`; `texts`, `x316` and `write` refuse there, as they must. The `x316` pattern fires on lane C's two frozen lines. The PASS side of `write` ran with X309's and X313's unlanded texts put in their place.

**Stamp checklist items:**
- **11, outside the frame:** "settings kept" covers `boot.env`, `compose.json` and the secret list. Not read: the secret values in the vault (the boot fetches them again), the database's content, and the Relay configuration. The pages read shows no button press, no cookie and no call to the printer; the kit says so.
- **13, rules against each other:** "each write once" against the way back: `back` and `restart-back` are separate entries. "Never repeat a write" against the second `SERVICES` read: reads only. "Log out before a STOP" against waiting for an ANSWER: the kit names that one exception.
- **14, REFUSE lines on a correct stamp:** on a mock-stamped copy the slot count is 0 and the last line passes. The pane rule fires today on X309 and X313, which are open, unless S4 names them.
- **15, other lanes and who else can call:** the kit owns no repository path, and opens no port and no new input.
- **16, moved main:** the kit's facts at `bd6f12b1` are marked with that sha. `WHAT CHANGED` speaks of main `bd6f12b1` and X309's head; S2 carries the later state.

## UNMEASURED
Every az line of this tool on Azure. Whether a restart leaves the three record files byte-equal: the code says so, and X307 compared names only. What the seat will take: X307 went from 14:52 to 15:09 for a similar deploy.

## Different from the commission
- The retest-hour card has a new default. In its words: "Update the test server with the fixes once they have landed and passed review, leave the button as it is, post here when it is ready, and reopen the path only when you name an hour." So the open point in B2729B's report, that the old default did not cover this deploy, is settled. The post on the board is yours.
- X307's READY line reads as relayed. Main is `bd6f12b1`, as relayed.

## Outside the fences
None that I know of. No az, ssh, docker, server or printer call; GitHub GETs only. Main's source was downloaded into my scratch. The first drafter's folder was read and copied, not changed. DRAFTER_RULES allows two files; the commission also asks for the sidecar and the tool, and I followed the commission.
