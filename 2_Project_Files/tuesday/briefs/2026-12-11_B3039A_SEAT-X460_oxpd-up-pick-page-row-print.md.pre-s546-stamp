From Tuesday, Datasec / OXPd_2. **STATUS is the channel**; a question: last line `STOPPED: NEEDS TUESDAY <q>`. **Seat X460 (kit B3039A, lane UP1, LIGHT): BACKLOG 472 (code); 303 m2 FOR RECORDS only (met at source); 314 left out (the item names no wording).** One commit, gate **G1**. Drafter built nothing and compiled nothing: a failure traced to this text is a STOP q.

## WHY (MEASURED by drafter B3039A at bb19c12c)
`UL` = `src/Datasec.Suite.Panel/Apps/UniversalPrint/UniversalPrintLayout.cs`, `HJ` = `src/Datasec.Suite.Panel/Apps/UniversalPrint/HeldJobsPage.cs`, `UPP` = `src/Datasec.Suite.Panel/Apps/UniversalPrint/UniversalPrintPaths.cs`, `URM` = `src/Datasec.Suite.Panel/Apps/UniversalPrint/README.md`, `UPT` = `tests/Datasec.Suite.Panel.UniversalPrint.Tests/UniversalPrintPageTests.cs`, `UPS` = `tests/Datasec.Suite.Panel.UniversalPrint.Tests/PageScan.cs`; READ ONLY: `PA` = `src/Datasec.Suite.Panel/PanelAssets.cs`, `URT` = `src/Datasec.Suite.Server/Panel/UniversalPrintRoutes.cs`, `UPC` = `tests/Datasec.Suite.Server.Tests/PanelUniversalPrintCellTests.cs`, `PRM` = `src/Datasec.Suite.Panel/README.md`.
- **472** `UL:35` draws a row's Print as `<button ... name="job" value="<handle>">` inside the ONE form `HJ:60`. The script disables every button of the form being sent (`PA:23-27`), so `job` is never posted; the host reads `job` and `pick` (`URT:162-164`). The number match had the same defect, fixed by a form of its own per number with a hidden field (main 46522dcb).
- **Fix (layout only, `PA` untouched):** each row's Print becomes a POST form of its own (hidden `key`, hidden `job`, a button with no name); the rows leave the big form; the tick boxes name the form of the ticked jobs by the HTML `form` attribute; that form (id `up-pick`) holds the key and Print selected. Host unchanged: it already reads `job` alone or `pick` alone (`HJ:90-123`).
- **Scanner:** `UPS:22-25` allows no `id` and no `form` attribute; the UP copy gains both (Q1). No cell compares the copies (drafter's `git grep` over `tests/`: the sentence "equal in each" is a comment only).
- **303 m2** met at source: `JobsStayHeld` reads "No print job is released from this page." (`UniversalPrintStrings.cs:190`, pinned `UPT:211`). Nothing to build.

## RULES (CLOSED; else a STOP question)
1. `UL`: T1, T2 after `UL:24` (a blank line before); the summary body `UL:27-30` (between the tags at 26 and 31) becomes T3; `UL:32` signature gains `string key` after `handle`; `UL:35` becomes T4.
2. `HJ`: summary `HJ:8-14` becomes T5; `HJ:60` becomes `b.Append("<div class=\"pad\">\n");`; `HJ:64` passes `k`: `b.Append(Row(job, k, print));`; before `HJ:67` insert T6; `HJ:148` becomes `private static string Row(HeldJobView job, string key, string print)`; `HJ:154` passes `key` after the handle. `ReadRelease` unchanged.
3. `UPP:17-20` summary body becomes T7. `UPS:24` ends `"class", "id", "form",`; `UPS:9-10` (the comment from "projects hold this copy") becomes T8.
4. `URM`: R1 replaces the U1 bullet's words from "one POST form" to "after the rows;" (`URM:16-18`); R2 replaces "`job` (one row's Print)" (`URM:61`); R3 replaces the two bullets `URM:67-74`; R4 replaces `URM:88`. Wrap at 120 characters or fewer; the words are frozen.
Every value written is a handle or encoded (`k` and the handle are `PanelHtml.Handle` values). No class, no CSS, no script.
```
T1     /// <summary>The id of the pick page's form of the ticked jobs, which each row's tick box names as its form.</summary>
T2     internal const string PickForm = "up-pick";
T3     /// One held job's row: its tick box (the form field <c>pick</c> with the job's handle, in the form of the ticked jobs by
T3     /// its id <see cref="PickForm"/>), its kind, its name, its metadata and time for the narrow and wide forms, its time and
T3     /// pages columns, and its own Print in a POST form of its own that carries the form key and the job's handle as hidden
T3     /// fields (<c>key</c> and <c>job</c>) and a button with no name, so the page's script, which disables the buttons of a
T3     /// form being sent, never drops the job. The handle and the key are values <see cref="PanelHtml.Handle"/> returned; every
T3     /// other value is already encoded.
T4         return "<div class=\"row ckx\"><span class=\"ck\"><input class=\"cb\" type=\"checkbox\" name=\"pick\" value=\"" + handle + "\" form=\"" + PickForm + "\"></span><span class=\"ty\">" + kind + "</span><span class=\"rn\">" + encodedName + "</span><span class=\"rm\"><span class=\"m-f\">" + encodedMeta + "</span><span class=\"m-s\">" + encodedWhen + "</span></span><span class=\"rcol c1\">" + encodedWhen + "</span><span class=\"rcol c2\">" + encodedPages + "</span><span class=\"ra\"><form method=\"post\" action=\"" + UniversalPrintPaths.Release + "\"><input type=\"hidden\" name=\"key\" value=\"" + key + "\"><input type=\"hidden\" name=\"job\" value=\"" + handle + "\"><button class=\"btn\" type=\"submit\">" + encodedPrint + "</button></form></span></div>\n";
T5 /// The Secure pick page of the user's held jobs (the design's page U1), in the shell at a profile: one row per job (a tick
T5 /// box, the kind, the name, the metadata and the job's own Print, a POST form of its own with the form key and the job),
T5 /// then the POST form of the ticked jobs (id <see cref="UniversalPrintLayout.PickForm"/>: the form key and the Print
T5 /// selected button), which every tick box names as its form; Refresh in the header, then the link to the user's settings
T5 /// page and the links to Universal Print's information page and guide (each hidden on Compact), and the More button of the
T5 /// next page's cursor in the footer's left place. With no job, one card says so and no form is written. A failed read of
T5 /// the list has its own state page (<see cref="RenderListUnavailable"/>). A row's Print posts its job alone and Print
T5 /// selected posts the ticked jobs; <see cref="ReadRelease"/> reads what was posted.
T6             b.Append("<form id=\"" + UniversalPrintLayout.PickForm + "\" method=\"post\" action=\"" + UniversalPrintPaths.Release + "\">\n<input type=\"hidden\" name=\"key\" value=\"" + k + "\">\n");
T7     /// The release of the jobs the user picked (a POST): the form field <c>job</c> (one job's handle, a hidden field of that
T7     /// row's own form), or the form field <c>pick</c> (zero or more, each a ticked job's handle, posted by the form of the
T7     /// ticked jobs), and the form key <c>key</c>. <see cref="HeldJobsPage.ReadRelease"/> reads the two fields; when both
T7     /// come, the <c>job</c> wins.
T8 /// projects hold this copy, equal in each but for the attributes id and form, which only the Universal Print copy allows
T8 /// (the pick page's form of the ticked jobs and its tick boxes); it allows two tags more, h3 and b, than the copy the
T8 /// Mailflow, OneDrive, SharePoint and Teams test projects hold.
R1 one row per held job (a tick box, the kind Job, the name, the pages and the time, and the job's own Print, a POST form of its own with the form key and the job as hidden fields) and, after the rows, the POST form of the ticked jobs with the form key and the Print selected button; each tick box names that form by its id (`form`);
R2 `job` (one row's Print, a hidden field of that row's form)
R3 - Forms, each a POST carrying the form key: on the pick page one per row (that row's Print: the field `job`) and one of the ticked jobs (the fields `pick`, which the tick boxes send by naming the form's id), the pull dialog's release and the confirmation's change of the auto release setting. No button carries a name: the page's script disables a form's buttons once it is sent, and a disabled button's value is never sent.
R3 - The pick page's release is read by `HeldJobsPage.ReadRelease`, which the host calls with the posted values: one `job` releases that job alone (and wins if `pick` also comes); with no `job` every ticked job is released, in the order posted. Nothing is released for two `job` values, a value that is not a handle, a job ticked twice, more ticked jobs than the Large page's rows, or no job at all. The form key, and whether each handle names a held job of the user, are the host's to check.
R4 - The release buttons sit in the content, each inside its form, because the shell writes its footer outside the content. Whether the printer's browser sends a tick box by its `form` attribute, and which button Enter presses there, are UNMEASURED: no page has been shown on a printer.
M1 Universal Print pick page: each row's Print posts its job in a form of its own
M2
M3 A row's Print carried its job as a named submit button, and the panel script
M4 disables every button of a form once it is sent, so the job was never posted:
M5 with no tick the release answered 400, with ticks it released the ticked jobs.
M6 Each row's Print is now a POST form of its own with the form key and the job
M7 as hidden fields and a button with no name; the tick boxes name the form of
M8 the ticked jobs by its id, which holds the form key and Print selected. The
M9 Universal Print page scanner allows the attributes id and form. Cell U43 sends
M10 the page as a browser with the script on; U05 and U07 pin the new markup.
M11 Backlog 472.
```
T and M lines: the text after the label and ONE space is the line, leading spaces included; M2 is the blank line. T3, T5, T7, T8 replace only `///` body lines between the existing `<summary>` tags.

## CELLS AND PREDICTION (`UPT`, class `public sealed class UniversalPrintPageTests`, `UPT:16`, not partial)
- **U05** (`UPT:95-107`): its `Row` literal gets ` form="up-pick"` after `value=\"J1\"` of the tick box, and its `ra` part becomes `<span class="ra"><form method="post" action="/panel/universalprint/release"><input type="hidden" name="key" value="K1"><input type="hidden" name="job" value="J1"><button class="btn" type="submit">Print</button></form></span></div>` (C# escaped).
- **U07** renamed `U07_each_row_posts_its_job_in_its_own_form_and_the_ticks_name_the_form_of_the_ticked_jobs`, over `Held(2)`, key K1: `<form` 3; `<form method="post" action="/panel/universalprint/release">` 2; `<form id="up-pick" method="post" action="/panel/universalprint/release">` 1; the hidden key input 3; `<input type="hidden" name="job" value="J1">` 1 and J2 1; ` form="up-pick"` 2; `name="pick"` 2, each outside every form; a `<button` with a ` name=` 0; the `EndsWith` of `UPT:141-142` kept.
- **U43** (new `[Fact]` after U42) `U43_with_the_script_on_a_rows_print_sends_its_job_and_print_selected_sends_the_ticks`. Premise: `PA.Script` holds `this.getElementsByTagName('button')` 1 and `buttons[j].disabled = true;` 1, and `'input'` 0. A private model `Sent(html, label, nth, ticks)`: the nth button whose text is `label`; the one `<form ...>...</form>` holding it; every `<input>` inside it with no `form` attribute, plus every `<input>` anywhere whose `form` equals that form's `id`, in page order; a hidden input is sent, a checkbox only when its value is in `ticks`; no button is sent (the script disabled it). Over `Held(3)`, Standard, K1: row 2's Print with ticks J1, J3 sends `key=K1, job=J2`; Print selected with ticks J1, J3 sends `pick=J1, pick=J3, key=K1`; with no tick, `key=K1` alone; `ReadRelease` of those gives J2, then J1 J3, then null. **Control:** BASE's markup (one form with the key, three rows as BASE's `UL:35` draws them, Print selected) tapped on row 2 with tick J1 sends `key=K1, pick=J1` and no `job` (the defect).
Drafter's prototype (a Python port of `Sent` over the frozen markup, not C#): new row 2 `[key K1, job J2]`; Print selected `[pick J1, pick J3, key K1]`; BASE control `[key K1, pick J1]`; every tag passes `UPS`'s tag and attribute rules with `id` and `form` added; `UPC:38`'s `JobButton` regex still finds J1, J2, J3 (one per row).
Red-first (the cells and `UPS` only; `UL`, `HJ`, `UPP`, `URM` at BASE, which compiles: the cells name no new member): **red = U05, U07, U43 only**.
Mutants (run, undone, `git diff --quiet`), filter the class above. Census of `tests/` at BASE: `name=\"job\"` on `UPT:104,132,154` and `UPC:38` (a regex, matched by the hidden input or a named button); ` form=\"` 0 lines in `tests/` and `src/` (control `name=\"pick\"` 17 lines); `HeldJobsPage.Render(` only in `UPT` and `UPC` (Server cells render the same page and compare, and are not run per mutant).
- **mNamedButton** T4's hidden `job` input deleted and the button given ` name=\"job\" value=\"" + handle + "\"`: reds **U05, U07, U43**.
- **mNoFormAttr** the tick box's ` form=` deleted: reds **U05, U07, U43**.
- **mRowNoKey** the row form's hidden `key` deleted: reds **U05, U07, U43**.
Any other red: STOP q. UP tests **+1**, whole **T+1** (PREDICTED, unmeasured); tracked files +0 (6 `M`, 0 `A`).

## PLACES
**BASE** = S2's main. `<project>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2`; `<lane>` = `<project>/.tools/b3039a-x460`; `<clone>` = `<lane>/clone`; `<src>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s487/d2830/kit-tools-a` (READ-ONLY; S6's four tools); `<briefs>` = `<project>/1_Project_Definition/Briefs`. Branch `b3039a/x460-oxpd-up-pick-page-row-print` (push only it); launch name `Datasec/OXPd2-X460`; never `cd`. dotnet `<project>/.tools/dotnet/dotnet` (10.0.404, printed at drafting), `DOTNET_ROOT` its folder, first on `PATH`.
**OWNED PATHS** (`<lane>/gate/owned_x460.txt`; `diff --name-status --no-renames <BASE>`) exactly `M` of `UL`, `HJ`, `UPP`, `URM`, `UPT`, `UPS`. **Any other: STOP** (`PA`, `PRM`, every `PanelStyle.cs`, every other `PageScan.cs` copy, every Server file).
**PARTITION** (breach = STOP), both sides. This seat owns the 6 above. **STOP list:** PH `src/Datasec.Suite.Server/Oxpd1/{PanelPhoneSignIn,PhoneLink,PhoneLinkRoutes}.cs`, `src/Datasec.Suite.Server/README.md`, `src/Datasec.Suite.Panel/{PanelAssets.cs,PanelStyle.cs,README.md}`, `src/Datasec.Suite.Panel/Hub/**`, `tests/Datasec.Suite.Panel.Hub.Tests/**`, `tests/Datasec.Suite.Panel.Tests/{ShellFrameTests,PlaybookStyleTests}.cs`, `tests/Datasec.Suite.Server.Tests/{PanelPhone*,PhoneLink*}.cs`; PA `src/Datasec.Suite.Panel/Apps/{Teams,SharePoint,Mailflow,OneDrive,Common}/**`, `src/Datasec.Suite.Panel/States/StateAction.cs`, `tests/Datasec.Suite.Panel.{Teams,SharePoint,Mailflow,OneDrive}.Tests/**`; A2 `src/Datasec.Suite.Adapters.Oxpd1.Agents/**`, its tests, `src/Datasec.Suite.Adapters.Oxpd1/README.md`; F (X458, LIVE) `build/release_guard.py`, `build/tests/test_release_guard.py`, `.github/workflows/ci.yml`; R `BACKLOG.md`, `CLARIFICATIONS.md`, `SETUP_RUNBOOK.md`, Briefs STATUS of others; X459 `src/Datasec.Suite.Server/Panel/**`, `src/Datasec.Suite.Server/ServerHost.cs`, `src/Datasec.Suite.Panel/LauncherPage.cs`; UP2 (X461) `URT`, `src/Datasec.Suite.Server/Panel/{PanelHeldJobs,LabHeldJobs}.cs`, `UPC` and new Server cell files; UP4 (X462) `src/Datasec.Suite.UniversalPrint/{Registration,Ipp}/**`, `src/Datasec.Suite.Jobs.Transport/**`, their tests; lane S keeps nothing under `Apps/UniversalPrint/**`. 0 shared.

## REFUSE AT ONCE (Step 0, before `<lane>` exists)
A Stamp slot unfilled or last line not `READ-WHOLE-BY-TUESDAY: DONE`; a `<src>` sha256 not S6's; `<lane>` exists; `matching-refs/heads/b3039a` not 0 (control `heads/b2836` 4 at drafting); dotnet not 10.0.404; an `x460` name in `<briefs>` but this seat's; a pane S3 refuses; BASE blobs not UL `a62d0cf841`, HJ `6cc4cacf93`, UPP `20abb5d658`, URM `1903aa3c9d`, UPT `889a838fb8`, UPS `bb616c8576` (a moved READ ONLY file is no refuse: re-print its WHY lines and the census).

## THE WORK
0. FIRST line of `<briefs>/2026-12-11_B3039A_X460_STATUS.md`: `PROGRESS B3039A-X460: PENDING` in 5 min; REFUSE AT ONCE; `cp -n` kit to `<briefs>`, `cmp`. Each step appends `WORKING: Step <n> <what> <clock>`, the clock printed by `date` in the same command.
1. **Setup**: `<lane>/{logs,scratch,_quarantine/locks,dotnet-home,gate,keep}`, tools, owned list; `<lane>/gate/commit-message-x460.txt` = M1-M11 without labels, M2 empty, LF, final newline; sha256 begins `14440fa337d2240c` (else STOP q), in STATUS; `python3 -I <lane>/clone.py '<clone>' seat`; `switch -c` at S2. **PRIOR WORK** (`gh api -X GET`): an open PR or branch on an owned path: STOP. Re-print WHY's lines with `grep -n` (mismatch: STOP q). dotnet only via `heavy.py` (`CI=true -p:NuGetAudit=false`, restore `--locked-mode`): build, then the UP test project whole; print its Total; 0: STOP.
2. **Compile the frozen texts first**: Rules 1-4 and the cells, build once; then each mutant's NEW text once (one at a time, undone after). A compile error is a STOP q, never a seat's own fix.
3. **Tests first.** `git restore --source=<BASE>` `UL`, `HJ`, `UPP`, `URM` (keep the cells and `UPS`, the frozen texts saved in `<lane>/keep`): filtered run red as predicted, else STOP. Re-apply: Failed 0; UP tests Total = Step 1's + 1; 0 warnings; then the three mutants, reds as predicted. Every filtered run prints its Total; 0 is a STOP.
4. **Chain:** `git add` the 6; OWNED PATHS by program (plant `PRM` in a scratch list: it fires; quarantine); lock files equal BASE; UP test project whole Failed 0; `python3 -I build/repo_rules.py .` clean at S2's count. No local whole-solution run (hosted CI is the whole run and runs `UPC`).
5. **CHECKS:** `words.py` on the message file and the added lines, exit 0; `(?<![A-Za-z])X4[0-9]{2}(?![0-9])` over both 0 (control `_X460_` fires); non-ASCII added bytes 0; README added lines at most 120 characters (awk).
6. **Commit, push, hosted.** ONE commit `-F`; configured identity only (no `git -c user.*`, no `GIT_AUTHOR_*`/`GIT_COMMITTER_*`; print `git log --format='%h %ae | %ce'`, equal to the repo's `user.email`); push; `python3 -I <lane>/hosted3.py <sha40> <lane>/logs --wait --total <T+1> --hardened-scan` plus `--rules --skipped-linux --skipped-windows --unit --floor --guard-linux --guard-windows`, each S2's value. **Main moved** (PH, PA, A2, F, X459 may land first; disjoint paths): rebase (owned conflict: STOP), Steps 1, 3, 4 again; `--total` = moved main's + 1, `--rules` moved main's. Hosted red: STOP, never re-run.
7. **CONTEXT:** ~70% no new step; ~75% `<briefs>/2026-12-11_B3039A_X460_HANDOVER.md`, last line `HANDOVER B3039A-X460: next <step> | done <steps>`.
8. STATUS: PRIOR WORK, red-first, mutant reds, NOT RUN (device, browser); FOR RECORDS at `<sha40>`: 472 met in markup (cell U43; the printer's support of the `form` attribute UNMEASURED, Sunday's device test); 303 m2 met earlier (`UniversalPrintStrings.cs:190`), its m1 moot (a row's Print no longer posts ticks), its layout and Enter points stay for the device run; owed text: `PRM`'s scanner sentence ("each equal in its four") is now one attribute pair short, for PH or a later lane. **LAST LINE:** `READY B3039A-X460: <sha40>` | `STOPPED: NEEDS TUESDAY <q>` | `BLOCKED: <why>` | HANDOVER.

## READ LIST, HEAVY, HOLDS
Whole: `<project>/CLAUDE.md` (12166 B). `awk` ranges at BASE: `UL` 1-37, `HJ` 1-80, 147-156, `UPP` 1-41, `URM` 11-20, 55-92, `UPT` 1-30, 95-160, 290-335, 405-440, 460-575, `UPS` 1-30, 80-125, `PA` 11-40, `UPC` 36-40, 1140-1150 (46498 B with CLAUDE.md, by `sed | wc -c`). HEAVY: light lane; every dotnet job queues in `heavy.py`, never a STOP. No device, tenant, Azure, Graph, HP or human message; nothing is sent to any Microsoft endpoint; no Jira write; quarantine, never delete; no seat id in repo text. **No history.md entry, even at wrap: STATUS only.** This phase builds no integration with HP tools.

## Questions with defaults
Q1 the attributes `id` and `form` join only the UP copy of the page scanner (the other seven copies unchanged): (a) yes, as Rule 3; (b) STOP q. Q2 unpredicted red: (a) STOP q; (b) go on. Q3 an analyzer warning: (a) STOP q naming it; (b) suppress. Known local classes 247 and 204 do not arise (no Server or Adapters run); every hosted red is a STOP.

## Stamp
- (S1) STAMP: ____
- (S2) BASE (main sha40; hosted Total T; guard counts; skipped; unit/floor; rules count): ____
- (S3) PANES AND SLOT: ____
- (S4) Q-ANSWERS: ____
- (S5) MODEL-AND-LEVEL: ____
- (S6) TOOLS-SHA (`<src>` files): ____
- (S7) HARD-STOP (start, push-by, READY-by, stop): ____

READ-WHOLE-BY-TUESDAY: ____
