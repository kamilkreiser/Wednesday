STARTABLE: YES (after Q1)

# B3039A drafter report: lane UP1, seat X460 (Universal Print pick page)

## BLUF
- The kit is `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-11_B3039A_SEAT-X460_oxpd-up-pick-page-row-print.md` (20135 B; see Q4). Its sidecar `.measured` has 41 of 41 claims measured, and `stamp_check.py` exits 0.
- **Item 472, code.** Each row's Print becomes a POST form of its own, carrying a hidden `key`, a hidden `job` and a button with no name. The tick boxes leave the big form and name the form of the ticked jobs (`id="up-pick"`, which holds the key and Print selected) through the HTML `form` attribute. Four parts are untouched: the host, `PanelAssets.cs`, CSS and classes.
- **The scanner needs one call from Tuesday (Q1).** The page scanner (`PageScan.cs`) allows no `id` and no `form` attribute. Without those two attributes, the only layout-only fix is new CSS in `PanelStyle.cs`, which belongs to lane PH.
- **303 m2 is already met at source.** `UniversalPrintStrings.cs:190` reads "No print job is released from this page.", pinned at `UPT:211`. It goes in FOR RECORDS only.
- **314 is left out.** The item names no new wording, only "the On behaviour is built or its text changed".
- Light lane: UP test project only, 6 `M` paths, PREDICTED +1 test.

## Facts re-measured (instrument; frame = the scratch clone at bb19c12c, read only)
- main = `bb19c12c819a55b1ef045375f0ac84c43f59e1eb`. Read by `gh api -X GET repos/datasecau/OXPd_2/branches/main` under the project's `GH_CONFIG_DIR` at 10:28:24 (`date`). The scratch clone `/private/tmp/claude-501/s/612115903179/scratchpad/oxpd2main` HEAD equals it and its working tree is clean.
- Open PRs: 0. `matching-refs/heads/b3039a`: 0 (control `b2836`: 4). The lane dir is absent. `x460` names in Briefs: 0 (control `x453`: 2). dotnet is 10.0.404. The `<src>` tool sha256 values equal B3030A's S6.
- **The defect is confirmed at source:**
  - `UL:35` writes a named button.
  - The script disables the sent form's buttons (`PA:24`, `PA:27`), and touches no input (`'input'` 0; control `'button'` 2).
  - The host reads `pick` and `job` (`URT:162-164`).
- **Census of `tests/` (git grep -n -F):**
  - `name=\"job\"` is in UPT:104, 132 and 154, and in UPC:38 (the Server `JobButton` regex `name="job" value="(...)"`, used by `HandlesIn` at UPC:1145).
  - ` form=\"` is on 0 lines across src and tests (control `name=\"pick\"`: 17).
  - `HeldJobsPage.Render(` appears only in UPT (40 lines) and UPC (8 lines).
  - UPC:126 asserts no `<form` on the EMPTY page. That page is unchanged.
- **The Server cells are not broken by design.** The frozen hidden input keeps `name="job" value="H"` adjacent, so the UPC regex still finds one handle per row (prototype: J1, J2, J3).
- **Prototype (drafter's Python port, not C#):** `/private/tmp/claude-501/s/612115903179/scratchpad/b3039a/proto.py` gave these results:
  - Row 2 Print with ticks J1 and J3 sends `[key K1, job J2]`.
  - Print selected sends `[pick J1, pick J3, key K1]`; with no tick it sends `[key K1]`.
  - BASE markup sends `[key K1, pick J1]`, with no job: the defect.
  - Every tag passes UPS's OpenTag and attribute rules once `id` and `form` are added.
- **Frozen texts:**
  - `words.py` is clean on the message and on every T, R and M line plus the cell names. `--control` fired 13 of 13.
  - The seat-id regex finds 0 (control `a_X460_b`: 1).
  - Non-ASCII bytes: 0. Message lines are 78 characters or fewer. The message sha256 is 14440fa337d2240c….
- **Read list:** 46498 B with CLAUDE.md, by `sed | wc -c` of the ranges. With the kit that is about 66.6 KB. That is over the 60 KB read-list limit unless the kit itself is excluded, which is how the template counts it. `stamp_check` in STAMP mode (`STAMP_CHECK_REPO` = the scratch clone) passes on rule (a), RANGES.

## Chain inputs (each input is made by an earlier step or exists at BASE)
| Step | Input | From |
|---|---|---|
| 1 | M1-M11, tools, BASE | kit, `<src>`, S2 |
| 2 | T1-T8, R1-R4, cells | kit |
| 3 | BASE copies of UL, HJ, UPP, URM | `git restore --source=<BASE>` |
| 4-6 | owned list, message file | Step 1 |

## D-decisions (drafter's)
- **D1. Option "one form per row, ticks by `form`".** I rejected the other option, the rows kept in the big form with the row button `form=`-linked to hidden forms elsewhere. In that option the script disables no button of the sent row form, so a double tap posts the same job twice, and the second post answers 404 over the result page. In the chosen option each form's own button is disabled on its submit.
- **D2. The host is unchanged.** `ReadRelease` and `URT` already release one `job` alone.
- **D3. 303's Enter point.** The tick boxes now belong to the form whose only button is Print selected, so Enter should no longer release the first row's job. This is PREDICTED and device-unmeasured.

## Q-questions for Tuesday (each with a default)
- **Q1. May `id` and `form` join the UP copy of `PageScan.cs` only?** Default **(a) yes**.
  - The other 7 copies stay as they are, and no cell compares the copies (the "equal in each" sentence is a comment).
  - It leaves `src/Datasec.Suite.Panel/README.md` lines 57-61 ("each equal in its four") one attribute pair stale. That README is PH's; the kit puts it in FOR RECORDS.
  - (b) STOP the lane, and instead have PH add a CSS rule plus a no-`form`-attribute layout.
- **Q2. The printer browser's support of the HTML `form` attribute is UNMEASURED.** If it is missing, Print selected posts no ticks and the release answers 400; a row's Print still works.
  - Default: land it, and have Sunday's device test check Print selected explicitly.
  - Alternative: hold the lane until the device run.
- **Q3. Ordering with UP2.** UP2's Server cells read the page markup only through the regex, which still matches. Default: UP1 lands first, and UP2's kit names it as a moved-main base.
- **Q4. The kit is 20135 B, over the 6-14 KB figure** (that figure is stated in the commission's UP4 bullet). The size is the frozen texts: T4 is one long line, plus the README replacements. Default: accept it, as B3035A (21909 B) was. Alternative: drop R1-R4 and let the seat write the README from rules.
- **Q5. Model row.** Routing table `fleet/specs/model-routing.md` line 92 (C2, a multi-file build) puts Sonnet first: `claude-sonnet-5-5` (`models_latest.json`, checked 2026-12-11 10:19:39). Template B3030A ran on Opus. Default: Sonnet with `BRIEF_SEAT_LEVEL=sonnet`; Tuesday decides in S5.

## UNMEASURED
- Nothing was compiled or run in C#.
- The PREDICTED counts are: UP tests +1 and whole +1.
- Worst-case byte size with 6 row forms and a 128-character key: I estimate about 1.2 KB added, against a 65536 B budget. U18 measures it.
- Not measured on the printer:
  - the layout of the form inside `.ra`;
  - support for the `form` attribute;
  - Enter behaviour.
- The hosted S2 figures are Tuesday's.

## Outside the fences
- No write anywhere but these three files.
- Scratch files went in the session scratchpad: `/private/tmp/claude-501/s/612115903179/scratchpad/b3039a/{msg.txt,texts.txt,frozen.txt,proto.py}`.
- The census clone made by B3038 was read with read-only git verbs only.
- The `gh` calls were `-X GET` only. No Azure, tenant, Graph, device, board or human message.
- I tried one `rm` of my own `.measured` file. The hook refused it and nothing was deleted; the sidecar was rewritten in place.

DRAFTER B3039A: DONE
