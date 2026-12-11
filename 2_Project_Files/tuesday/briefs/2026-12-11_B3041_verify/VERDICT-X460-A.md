# VERDICT X460 reader A (B3041, G1 round 1, whole lane) - written Fri 11 Dec 2026 11:30:19 AEDT

Subject: datasecau/OXPd_2 branch b3039a/x460-oxpd-up-pick-page-row-print at ac44339bc5a65aef5ea8a8cf69d11d7315684fb1 over main e4f7ee50e4b795ec791e9f508ab205379f5f7a85.
Model: Opus. Read only; no dotnet run by this reader (every test figure below is RELAYED from the seat's STATUS and its logs).

## Re-reads (instrument)
- gh GET branches: branch head ac44339bc5a65aef5ea8a8cf69d11d7315684fb1; main e4f7ee50e4b795ec791e9f508ab205379f5f7a85 (not moved).
- gh GET compare e4f7ee50...ac44339b: ahead 1, behind 0; 6 files, all modified: HeldJobsPage.cs 13/11, README.md 19/13, UniversalPrintLayout.cs 11/6, UniversalPrintPaths.cs 4/4, PageScan.cs (UP) 4/3, UniversalPrintPageTests.cs 92/15. Equals the kit's OWNED PATHS exactly.
- Clone HEAD ac44339bc5a65aef5ea8a8cf69d11d7315684fb1; one parent e4f7ee50; author = committer = the repo's configured identity.
- Open PRs on the branch: 0. Check-runs on ac44339b by GET: linux, windows, rules, secret-scan all completed/success.

## 1. Diff against the kit's RULES and frozen texts
- Program check (python, exact block match at ac44339b): T1, T2, T3, T4 in UniversalPrintLayout.cs (UL:26-27, UL:30-35, UL:40); T5 in HeldJobsPage.cs (HJ:8-15); T6 (HJ:68); T7 in UniversalPrintPaths.cs (UPP:17-20); T8 in PageScan.cs (UPS:9-11): all 8 EQUAL.
- R1-R4 (whitespace-normalised, since wrapping is the seat's): all 5 lines present in README.md (URM:16-20, URM:63, URM:70-78, URM:92-94). README added lines: 0 over 120 chars (the over-120 lines 53, 54, 100, 101, 103, 119 are untouched BASE lines).
- Commit message equals M1-M11 exactly (program compare); gate file sha256 14440fa337d2240c... as stamped.
- Rule 2 mechanics: HJ:61 is the bare pad div; HJ:65 Row(job, k, print); T6 inserted before Print selected (HJ:68); Row signature (HJ:150) and call (HJ:157) as ruled; ReadRelease unchanged. UPS:25 ends "class", "id", "form",. No class, CSS or script added; PanelAssets.cs untouched.
- Changes the kit did not name word for word (Info, all inside the named cells): five private static Regex fields (UPT:24-28) and helpers Attributes and Values beside the named model Sent; U07's summary rewritten to match its new name. Each is the cell's own implementation; none touches product code.
- Added bytes: non-ASCII 0; seat-id regex 0 (control _X460_ fires); seat ids, B-numbers, person names in added lines and message: 0.

## 2. Changed comments and README sentences true at ac44339b
- UL:26 (PickForm names the ticked-jobs form): true, HJ:68 writes id=PickForm; UL:40 writes form=PickForm on the tick box.
- UL:30-35: true. The tick box is outside every form and names up-pick; each row's Print is its own POST form with hidden key and job and an unnamed button; key and handle are PanelHtml.Handle values (HJ:37, HJ:157).
- HJ:8-15: true (rows, then the form of the ticked jobs; "with no job ... no form is written": HJ:55-58).
- UPP:17-20: true against ReadRelease (HJ:96-105: one job wins, else picks).
- UPS:9-11: true. Common, Hub and Panel copies of PageScan.cs keep blob bb616c8576 (unchanged); the four app copies keep 99fdd32a15 (unchanged); only the UP copy moved (7dbc2a4d94).
- URM:16-20, 63, 70-78, 92-94: true. A grep of Apps/UniversalPrint finds no button with a name; the three other forms (pull dialog PullPromptPage.cs:21, confirmation AutoReleaseConfirmPage.cs:30) each carry the key; PanelAssets.cs:24-27 disables only the sent form's buttons.
- MINOR m1 (stale, untouched comment): HJ:83 "Reads what the pick page's one release form posted" and HJ:85 "the job whose own Print button was pressed" are no longer true: the page now has one form per row plus the form of the ticked jobs, and the job comes from a hidden field. The kit froze ReadRelease unchanged (Rule 2), so this is not a seat deviation; owed text for a later lane. Same staleness, outside this seat: tests/Datasec.Suite.Server.Tests/PanelUniversalPrintCellTests.cs:1144 "read from each row's own Print button" (UP2's file; the regex at :38 still matches the hidden input, hosted green). And src/Datasec.Suite.Panel/README.md:59 "each equal in its four" (owed, as STATUS says).

## 3. Cells
- U05 (UPT:100-113): calls HeldJobsPage.Render; the row literal equals the kit's prediction (form="up-pick" after value J1; row form with key K1, job J1, unnamed Print).
- U07 (UPT:128-154): renamed as ruled; counts equal the kit (form 3; plain release form 2; up-pick form 1; hidden key 3; job J1 1, J2 1; form="up-pick" 2; name="pick" 2, each outside every form; no named button; EndsWith kept).
- U43 (UPT:656-679, after U42 at UPT:640): premise asserts on PanelAssets.Script (1, 1, 0); calls Render over Held(3) Standard K1 and ReadRelease; expected lines equal the kit: key=K1 job=J2 -> J2; pick=J1 pick=J3 key=K1 -> J1 J3; key=K1 -> null; control key=K1 pick=J1 with no job. The model Sent (UPT:688-708) follows the kit's description.
- INFO: the control's hand-written BASE rows carry only the ck and ra spans of BASE's UL:35 (the parts that matter: the unnamed-in-form tick box and the named button), not the whole row. The product-calling control is the red-first run at BASE (STATUS: row 2 sends pick=J1, no job).
- Red/mutants (RELAYED, read from logs s3-*-test.log): red-first total 60 failed 3 = U05, U07, U43; mNamedButton, mNoFormAttr, mRowNoKey each total 60 failed 3 = U05, U07, U43; green 60/0; UP project 89/0 (BASE 88, +1), 0 warnings.
- Q1 (a) confirmed: id and form joined ONLY the UP copy; the other seven copies' blobs are equal at e4f7ee50 and ac44339b.

## 4. BACKLOG
- 472 (BACKLOG.md:3778): "this item stays open until a row's Print sends its job with the script on and a cell pins it as the number match's cells do". MET in markup at ac44339b: each row's Print sends key and job from hidden fields with an unnamed button, and U43 pins it by a model of a browser with the script on (calls the product, red without the fix and under each mutant). Fix shape matches ("one form per row ... and a button with no name"). The printer's handling of the form attribute (which only Print selected relies on) is UNMEASURED: device test.
- 303 m2 (BACKLOG.md:2397, "the list's error state says the jobs stay held"): records only; UniversalPrintStrings.cs:190 reads "No print job is released from this page.", pinned (now UPT:222). m1 moot: a row's Print no longer posts ticks. Layout and Enter points stay for the device run; 303 stays open.
- 314 (BACKLOG.md:2493): left out; the kit's reason ("the item names no wording": its owed On text is "the On behaviour is built or its text changed") holds. Untouched by the diff.

## Hosted (RELAYED from STATUS and logs/hosted3.out; check-runs re-read by GET)
linux total 6286 skipped 4 guard 48; windows total 6286 skipped 21 guard 49; unit 168 floor 168; rules 1217; attempt 1 on all four jobs. 6286 = T 6285 + 1, as predicted.

## Other notes (Info)
- STATUS "Open 1" (a tap on another form is no longer blocked by the script once one form is sent) is real by reading PanelAssets.cs:23-37; same job cannot release twice per STATUS. For Reader B / the device run; not a 472 regression.
- PanelStyle.cs has no form rule; the row form sits in span.ra (absolute, nowrap; PanelStyle.cs:178-181). Content-model nit (form in span) and layout are DERIVED, UNMEASURED; the README px arithmetic (URM:66-69) is unaffected in text.
- Kit S5 ran the seat on Sonnet; the project CLAUDE.md says every agent runs on the newest Opus. Process note for the coordinator, not a code finding.

## Findings summary
Blocker 0. Major 0. Minor 1 (m1, stale ReadRelease summary HJ:83-85, frozen by the kit). Info as above.

## PR BODY

Universal Print pick page: each row's Print posts its job in a form of its own

What changed
- A row's Print carried its job as a named submit button inside the one release form. The panel script disables every button of a form once it is sent, so the job was never posted: with no tick the release answered 400, with ticks it released the ticked jobs instead of the row's.
- Each row's Print is now a POST form of its own with the form key and the job as hidden fields and a button with no name (UniversalPrintLayout.Row). The tick boxes sit outside every form and name the form of the ticked jobs by its id (up-pick) through the HTML form attribute; that form, after the rows, holds the form key and Print selected (HeldJobsPage.Render).
- The host is unchanged: it already reads job alone or pick alone through HeldJobsPage.ReadRelease, and checks the key and each handle against the session.
- The Universal Print copy of the test page scanner allows the attributes id and form; the other seven copies are unchanged.
- Summaries of the layout, the page and the release path, and the folder README, say the new shape.

Cells
- U05 pins the new row markup (tick box naming up-pick, the row form with key and job, the unnamed Print).
- U07 (renamed) pins three forms for two rows, the hidden key in each, one job field per row form, both tick boxes outside every form, and no named button.
- U43 (new) sends the page as a browser with the script on: row 2's Print with J1 and J3 ticked sends key and J2 and releases J2; Print selected sends J1 and J3 and the key; with no tick only the key, which releases nothing. Its control, the old one-form markup, sends no job.

Mutants (measured on the build)
- The row's job back on a named button: U05, U07, U43 red.
- The tick box's form attribute removed: U05, U07, U43 red.
- The row form's hidden key removed: U05, U07, U43 red.
- Red first with the cells and scanner only: U05, U07, U43 red, nothing else. Green: the class 60 of 60; the Universal Print test project 89 (was 88), 0 failed, 0 warnings.

Hosted
- linux and windows total 6286 (main 6285, plus one); skipped linux 4, windows 21; guard linux 48, windows 49; unit tests 168, floor 168; repository rules clean, 1217 files; secret scan pass.

NOT RUN
- No device, no browser, no render of the page on a printer. Whether the printer's browser sends a tick box by its form attribute (Print selected depends on it; a row's Print does not), which button Enter presses, and the layout of the row form inside its cell are UNMEASURED: the device test checks them.
- No local whole-solution run; the hosted run is the whole run.

Records
- Backlog 472: met in markup (cell U43); the printer's support of the form attribute is unmeasured. Backlog 303: its m2 was met earlier (the list error text), its m1 is moot (a row's Print no longer posts ticks), its layout and Enter points stay for the device run. Backlog 314: not touched. Owed text: the panel README's scanner sentence ("each equal in its four") is one attribute pair short, and the ReadRelease summary still speaks of one release form.

VERDICT B3041A: GO
