# VERDICT B2611: G1 gate of X253 (OXPd Panel common option pages C1 scan options, C2 scan preview, C3 print preview, C9 PDF protection; kit B2605A), round 1 of 2

Reviewer: read-only, Opus 5.5. Clocks by `date`: start 04:14:49 AEDT, last GET 04:23:17 AEDT, written 04:23:17 AEDT 2026-12-05.
Head `a49799dccb9667ffddfa9876d8e58a5a7e6b65cb`, one parent `413ca8e81631782d00caf99687d96a5aaf8c9d94` (= `commits/main` at 04:19:24);
pull request 180 open, head = a49799dc, base sha 413ca8e8, `mergeable` true, `mergeable_state` `blocked` (its PR checks running).
GH_CONFIG_DIR confirmed by `ls -d` only (no file in it read). The shared checkout `<repo>` does not hold either sha (`cat-file`
failed), so both tarballs were made with `git archive` (a read verb) from the lane clone (read-only to me) and unpacked under
`fleet/state/s395/d2611/{head,base}`. `diff -rq base head`: only `Apps/Common/Options/` (8 files), `Apps/Common/README.md` and
`OptionPageTests.cs`; `git diff --name-status --no-renames 413ca8e8 a49799dc`: nine `A`, one `M` (`Apps/Common/README.md`),
exactly the kit's THE OWNED PATHS; `--shortstat` 10 files, 1588 insertions, 3 deletions. Every file read whole at head.

## Context checks (the rebase)
- PR 179's landing `e5faf6b5..413ca8e8` touched five paths, all under `src/Datasec.Suite.UniversalPrint/` and
  `tests/Datasec.Suite.UniversalPrint.Tests/`. None of them differs between my base and head trees (`diff -rq` above lists none):
  the rebase took nothing of 179's paths, and the head's tree differs from 413ca8e8 in exactly the ten owned paths.
- The commit: author and committer `Kam Kreiser <kamil.kreiser@datasec.com.au>` = the clone's `user.email`; subject starts
  `Panel:`, body only the `Co-Authored-By` line; no seat id, B-number or person's name in the message.
- Both READMEs at head: `O/README.md` sha256 `420f7e62...a819a4`, `C/README.md` `fc2c1457...a6b210` = THE TOOLS (frozen). The
  `C/README.md` change is the Not built paragraph only (`:66`-`:68`), and it does not contain `password`.
- `T/PageScan.cs` at head: `cmp` with base rc 0, sha256 `af120ffc71e5bc08...` (= FACT 3). `CommonPageTests.cs`, csproj and
  lock file not in the diff.

## Answers

1. **No page holds a typed value and no view accepts one (B4). C9 meets this.**
   - `PdfProtectView` (`OptionViews.cs:414`-`:435`) has ONE constructor `(CommonApp app, string cancelHref, string continueAction)`
     (`:420`). Its only members are `internal` `App`, `CancelHref`, `ContinueAction`, and each href goes through
     `StateRules.Href` (`:423`-`:424`). O11 pins the parameter names and that it has no public property
     (`OptionPageTests.cs` O11, last three lines).
   - `PdfProtectPage.cs:19`-`:22` writes both fields as `<input class="fld fld-w" type="password" name="pdf">` and `name="again"`,
     masked and with NO `value` attribute. The one `value=` on the page is the hidden key (O10: `value=` once,
     `type="password"` twice, the submit inside the form).
   - No logging, console, file or HTTP call in any added `.cs` file (`/usr/bin/grep -i -E 'Log(ger|Information|Debug)|ILogger'`
     over `O/*.cs`: 0; the seat's check (5) gave 0 with a planted control that fired).
   - **No added type, member or parameter name holds token, secret, password or credential.** `/usr/bin/grep -n -i -E
     'token|secret|credential|password'` over `O/*.cs` and `O/README.md` finds 6 lines. Four are in `.cs` files:
     `OptionStrings.cs:172` "Password for this PDF", `:173` "Confirm password", and `PdfProtectPage.cs:20`, `:21` (the two
     `type="password"`). Two are in `O/README.md`: `:5` "holds no token" and `:65` (the Limits sentence about the rule).
     All six are string literals or prose, none an identifier.
   - **`password` per added src file:** OptionStrings.cs 2, PdfProtectPage.cs 2, O/README.md 1, every other file 0
     (`grep -i -c`). This equals the seat's check (9). **PageScan.cs is unchanged.**
   - Token custody: no page, view or form added here holds, accepts, logs or relays a token. C9's form posts a PDF password
     to a host path, and the host is not built. **Not a Blocker under the commission's custody rule.**
2. **Yes: O11's narrowing is exactly four occurrences and nothing wider.**
   - O11 runs at every profile. It asserts:
     - `PageScan.Secrets(html)` EQUALS `["secrets: password"]`;
     - `CountIgnoringCase(html, "password") == 4`;
     - once the first `type="password"` is taken out twice and each label taken out once (ordinal, and `WithoutFirst` asserts
       that each needle occurs), `PageScan.Secrets(rest)` is EMPTY;
     - control: `rest + "Bearer abc"` reads `["secrets: bearer"]`.
   - O12 removes ONE `secrets: password` entry from `PageScan.All`, on page index 4 (C9) only (`Assert.True(found.Remove(...))`),
     then asserts empty. The other 12 pages must be empty as they stand.
   - So a fifth `password`, any other secret word, or the same word on another page goes red. The narrowing lives in the
     test only: no rule file or shared helper changed.
3. **Yes: each form carries the key and posts to a host-given panel path. No route was added and no path was invented.**
   - The C2 Upload and C3 Print forms come from `OptionLayout.PostForm` (`OptionLayout.cs:143`-`:144`): `method="post"`, the
     hidden `key`, and the action passed in. C9's form is inline (`PdfProtectPage.cs:19`).
   - Each page checks the key with `PanelHtml.Handle(key)` before building any text: `ScanPreviewPage.cs:21`,
     `PrintPreviewPage.cs:21`, `PdfProtectPage.cs:18`. Each checks the profile before the key (`BodyClass`, `:20`/`:20`/`:17`).
   - Every action and link is a view value that went through `StateRules.Href`. Its regex (`States/StateAction.cs:22`-`:23`)
     allows only `/panel/` segments `[a-z-]` plus an optional query of `[A-Za-z0-9_-]` handle values, so no quote and no
     origin can get in.
   - The pages add only the kit's query words (`?group=`, `?setting=`, `?page=`, `&amp;page=`). They add them only to links
     that passed `OptionLayout.Base` (`:26`-`:35`, no `?` allowed).
   - The diff touches no `src/Datasec.Suite.Server/**` path, so no route was added.
4. **Yes: each refusal is what D1 says, checked line by line at source.**
   - (b) `ScanChoice`, `OptionViews.cs:56`-`:71`: an undefined setting is ArgumentOutOfRange(`setting`); a null value is
     ArgumentNull; an empty value is ArgumentException.
   - (c) `DeviceScanCapabilities`, `:91`-`:109`: a null report is ArgumentNull; an undefined key is ArgumentOutOfRange(`reported`);
     a null list is ArgumentNull; an empty list is ArgumentException; a null or empty value or a duplicate goes through
     `OptionLayout.Values` (`OptionLayout.cs:150`-`:167`, ordinal) as ArgumentException. The report is copied.
   - (d) `ScanOptionsView`, `:132`-`:181`, in D1's order: `ScanApp`; device and choices null; a null choice; the group;
     `ThrowIfLessThan(page, 1)`; then the three exact messages at `:155`, `:160`, `:165` and the group message at `:171`;
     `Base` x2 and `Href` x2; the choices copied in setting order (`OrderBy`, `:180`).
   - (e) `ScanPreviewView`, `:219`-`:242`: `shown` is ArgumentOutOfRange(`shown`) at `:229`-`:232`. `Base` is used for preview,
     rescan and remove; `Href` for add, cancel and upload.
   - (f) `DevicePrintCapabilities`, `:288`-`:294`.
   - (g) `PrintPreviewView`, `:316`-`:344`: copies outside 1 to 999 is ArgumentOutOfRange(`copies`) at `:330`. `Reported`
     (`:384`-`:407`) uses D1's three exact messages.
   - (h) `PdfProtectView`, as above.
   - D3 (a) `ScanApp` (`OptionLayout.cs:16`-`:20`) allows OneDrive, SharePoint and Teams only. D3 (b) `Base` uses D3's exact
     message. D4's `view.Page > pages` is ArgumentOutOfRange(`view`) (`ScanOptionsPage.cs:27`-`:30`).
   - The messages are not pinned by any cell (I3).
5. **No README or summary claims the host or the printer does anything. The PR title stretches one phrase (m1).**
   - `O/README.md:5`-`:6` "The host (not built yet for these pages) decides ..."; `:28` "each from the host, not built yet";
     `:53`-`:54` "The host, not built yet, is to ask ..."; `:56` "The host must not log, keep or show what is posted" (a duty,
     not a claim).
   - Limits `:62`-`:64`: the fit was measured on no device, it is provisional until the M577 is measured, and the keyboard
     clearance is UNMEASURED. Not built `:70`-`:73`: "whether the printer can encrypt a PDF", "the host routes ... and what
     the host does with each form".
   - `RowsPerPage`'s summary (`OptionLayout.cs:37`-`:45`) gives FACT 6's arithmetic and ends "Provisional until the M577 is
     measured".
   - The `C/README.md` change only points to `Options/`.
   - The user-facing note "Only the options this printer reports are shown." is frozen D2 text and is true only if the host
     hands over the real report (I8).
6. **Yes: the mutants are real.**
   - `mutants_x253.json` (copied, sha256 `63db7b04...74ab`, = STATUS) re-made in Python (`d2611/tools/mut.py`) over my head
     tree: **13 of 13** OLD texts occur once and are one contiguous span (12 one-line, `mShownUnbounded` three lines, D-6).
     Each "before" sha256 equals the head file's bytes and each "after" sha256 equals the `applied ... -> ...` line in
     `s5-mutants.out` (`REMADE 13 of 13`). So the mutated files are the head's own (the rebase changed none of them).
   - `s5-mutants.out`: 13 `MATCH` lines and `MUTANTS: 13 of 13 MATCH, 13 of 13 undone equal`.
   - Each red is the kit's expected cell, plus exactly ANSWER-1's three widenings and nothing more: `mGroupUnfiltered`
     +O03 O04 O15; `mUploadAsGet` +O08; `mPlaceNotEncoded` +O06. No landed `CommonPageTests` or `SkeletonTests` cell was red.
   - Build logs: each `mb-*.log` reads `Build succeeded`, `0 Warning(s)`, `0 Error(s)`, with both dll lines.
   - Test logs: `mt-mGroupUnfiltered.log` shows the mutant's own effect, which proves the tested dll held it. O03 expected 3
     rows and got 4. O04 found Next where none is allowed. O15 differs at pos 356. `Total: 61, Failed: 6`.
   - Compile pass: `s4-compile-pass.out` `COMPILE PASS: 13 of 13 built and undone equal`.
   - ANSWER-1's predictions came before the run: `reading.md` was written 03:39:34, the json 03:45:00, and the run output
     03:49 (`stat`). `reading.md:45`, `:46`, `:52` hold the three predictions.
   - **Classes:** the pages write 20 class tokens (`btn btn-d btn-p card fld fld-w m-f m-s mt pad pgt pv pv-n ra rm rn row
     sw-on tx ty`). Each matches `\.<token>[^A-Za-z0-9_-]` in `PanelStyle.cs` at least once (control `zzq` 0).
   - No `style`, font, hex colour, `<script>`, `<link>` or `<img>` in added `.cs` files. The grep's one hit is the word
     "stylesheet's" in a summary (`OptionLayout.cs:39`). O12 asserts `Undefined` is empty and `style=` appears 0 times on all
     15 pages.
   - The test file's helpers `Inner`, `Undefined`, `Count` and the three regexes are byte-equal to `CommonPageTests.cs`
     (Python). The 17 exact constants equal `exact_x253.json` (sha256 `e8cf4cba...` = THE TOOLS): `EXACT 17 of 17`, C2/C3/C9
     `ctx-r` null with no constant.
7. **PR 180's body: every sentence is true of the diff.**
   - The body is the compare link `413ca8e8...a49799dc` (true) and "Hosted run ...: `HOSTED a49799dc...: PASS` (total 4941,
     rules 1122)". That line is true by the lane's hosted record: run 47383046302, push, attempt 1, four jobs success. The
     linux and windows logs each show `total: 4941` twice, with `failed: 0` and `skipped: 4` / `21`, and
     `GUARD: clean (48|49 files)` plus `(46|47; edition oxpd1)`. The rules log shows `Ran 154 tests`,
     `UNIT-TEST FLOOR: ran 154, floor 154` and `RULES: clean (1122 files)`. The secret-scan log shows `no leaks found` x3.
   - The arithmetic holds: the new main's 4921 + 20 = 4941, and 1113 + 9 = 1122.
   - The title (= the commit subject) has one stretched phrase (m1).
   - **PR checks (GET `commits/a49799dc/check-runs` at 04:23:17):** the pull_request suite: linux, windows, rules and secret-scan all `completed success`. CodeQL: `Analyze (csharp)`, `Analyze (python)` and `Analyze (actions)` all success, and the `CodeQL` check `success`, "No new alerts in code changed by this pull request". At 04:17 the `CodeQL` check had read `neutral` "1 configuration not found" while csharp was still running. `code-scanning/alerts?ref=refs/pull/180/head&state=open`: 0. Earlier push suite 128136046730: four success. PR 180 `mergeable_state` `clean` at 04:23:17.

## Findings

**Blocker: 0. Major: 0.**

- **m1 (Minor): the title and commit subject say "drawing only the settings the printer reports".**
  - The diff reads no printer report. C1 and C3 draw only what a host-given `DeviceScanCapabilities` /
    `DevicePrintCapabilities` holds, and the host is not built (`O/README.md:5`, `:28`).
  - C3's copies are drawn with no report at all (`PrintPreviewPage.cs:22`).
  - The subject becomes the squash commit's subject on main.
  - Fix (Tuesday's, at landing, no seat round): e.g. "... drawing only the settings a given printer report holds ...". This
    is not a reason for NO GO.
- **m2 (Minor): password retention on the C9 page's client side is named nowhere.**
  - OXPD2-81's Done-when asks "the PDF password is masked and never logged or cached". The page cannot set `autocomplete`:
    it is off the page rules' attribute list (`T/PageScan.cs:21`-`:24`, FACT 3).
  - Page caching is the host's and is handled: `PanelRoutes.cs:118`, `:398`, `:507`, `:770` set `Cache-Control: no-store`.
  - But whether the device's embedded browser offers to save or autofill a `type="password"` field is UNMEASURED. It is not
    in the kit's OUTSIDE THE FRAME (v)/(vi), the STATUS, or `O/README.md` Limits.
  - Fix: FOR RECORDS / the device-check list (frozen README: not the seat's to edit). No round needed.

**Info**
- I1: C1's Reset and C2's Add, Rescan, Remove and Cancel job are GET links with no form key. This is the kit's D4/D5, built as
  frozen. `O/README.md:53`-`:54` gives the host the duty to confirm only the last three. Reset (C1) and Add are in no confirm
  list. Record for the host lane: a GET that changes a job should be a confirm page or a key-carrying POST.
- I2: D1 (h) holds for the type's shape, but `continueAction` and `cancelHref` may carry a handle-shaped query value
  (`StateAction.cs:23`, `[A-Za-z0-9_-]+`), which the page writes into its markup. The host must never put a typed value into
  these paths (host duty; also for the host lane's records).
- I3: no cell asserts a refusal's message. `Assert.Throws<ArgumentException>` checks the type only, so O03 cannot tell the
  unreported-setting refusal from the unreported-value one. The independence of the two checks (`OptionViews.cs:158`, D-6) is
  what keeps `mUnreportedSettingAllowed` red. Source matches D1 exactly (answer 4).
- I4: caller lists are enumerated more than once: `ScanOptionsView` checks at `:139`, `:151`, `:169` and copies at `:180`;
  `OptionLayout.Values` checks at `:153` and copies at `:166`. A caller's non-pure `IReadOnlyList` could pass validation with
  one set and be copied with another. Hardening only: validate a copy. The host is ours and not built.
- I5: the seat wrote ANSWER-1's three widenings into the json's expected column BEFORE the run. So the tool's
  `MATCH` was computed against seat-widened cells, although the kit calls that column FROZEN (kit `:114`, `:130`). The seat
  still stopped and asked, and ANSWER-1 accepted (STATUS `:108`-`:116`, D-3). Recorded, not graded.
- I6: PR 180's body names `seat X253, kit B2605A`. It is not repository text, and the squash keeps no PR body (413ca8e8 = PR
  179's landing holds only its subject and the trailer). The body leaves out the commit's body line (the Co-Authored-By
  trailer). No sentence of it is false.
- I7: the commission says "S1 to S9". The kit's stamp holds S1 to S8 (kit `:253`, `:254`-`:261`), and all eight were read.
- I8: the frozen D2 text "Only the options this printer reports are shown." (`OptionStrings.cs`, `OnlyReported`) is a
  customer-facing claim that is true only if the host hands over the device's real report (host duty; device report
  UNMEASURED).
- I9: Step 6's local publishes, guards and unittest ran on the pre-rebase tree (STATUS D-8). The hosted push run on the head
  covers them (answer 7).

## What a NO GO would need
Not applicable: neither m1 nor m2 needs a code round. m1 is a landing-subject edit for Tuesday. m2, I1, I2 and I8 belong to
the records and host-lane lists.

## FOUND / TESTED / HOW
- FOUND: 0 Blocker, 0 Major, 2 Minor, 9 Info.
- TESTED, by source and by the lane's logs:
  - B4 and the custody question;
  - O11/O12's narrowing;
  - the forms, the key order and the href rule;
  - every D1/D3/D4 refusal;
  - the README and summary wording;
  - all 13 mutants, re-made byte for byte, with their build and test logs and ANSWER-1's timing;
  - the class census;
  - the exact constants and copied helpers;
  - the rebase's path set;
  - the hosted record;
  - PR 180's title, body and check-runs.
- NOT TESTED: no build or test run of mine (no dotnet, by the commission). The pages' real markup at run time is proved only
  by the lane's runs and the hosted run. 
- HOW:
  - `git archive` of both shas from the lane clone into my copy, `diff -rq` and `diff -ruN`;
  - `cat -n` of every added file;
  - `python3 -I` over my copies only (`d2611/tools/check.py` exact and helper equality, `mut.py` mutant re-make, the class
    census);
  - `/usr/bin/grep -i` with positive controls;
  - `shasum -a 256`, `cmp`, `stat`;
  - `gh api -X GET` (`pulls/180`, `pulls/179`, `commits/<head>/check-runs`, `actions/runs?head_sha=`, `commits/main`,
    `code-scanning/alerts?ref=refs/pull/180/head`);
  - `git -C <lane clone> --no-optional-locks` `archive`/`diff`/`log`/`config --get`.
  - Nothing written in any project; no credential file opened.

GATE B2611-X253: GO WITH FINDINGS
