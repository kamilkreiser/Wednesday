# VERDICT X460 reader B (adversarial), B3041, G1 round 1

Printed `date`: Fri 11 Dec 2026 11:27:47 AEDT (start).

## Subject as read
- Clone HEAD `ac44339bc5a65aef5ea8a8cf69d11d7315684fb1` (git --no-optional-locks rev-parse).
- gh GET compare e4f7ee50...ac44339b: status ahead, ahead_by 1, behind_by 0, merge_base e4f7ee50e4b795ec791e9f508ab205379f5f7a85; 6 files, all `modified`, exactly the six the commission names.
- gh GET branches: `b3039a/x460-oxpd-up-pick-page-row-print` = ac44339b; `main` = e4f7ee50e4b795ec791e9f508ab205379f5f7a85.
- No dotnet runs by this reader. Test counts, red-first and mutant results are RELAYED from the seat's STATUS, not measured here.

## B1. Does each row's Print post `job` (and `key`) on a real submit, with the script on?
Walk of the HTML at ac44339b (`UniversalPrintLayout.cs` Row, `HeldJobsPage.cs` Render):
- Page body: `<div class="pad">`, then per row `<div class="row ckx">` with the tick box in `<span class="ck">` (NOT inside any form, carries `form="up-pick"`), and in `<span class="ra">` a form of its own: `<form method="post" action="/panel/universalprint/release">` + hidden `key` + hidden `job` (the row's handle) + `<button class="btn" type="submit">Print</button>` (no name). After the rows: `<form id="up-pick" method="post" action=...>` + hidden `key` + Print selected button (no name) + `</form>`. The shell (`PanelShell.cs`) writes no form (grep -i form: 0 hits), so no form encloses another.
- Script (`PanelAssets.cs:20-40`): on submit, `this.getElementsByTagName('button')` are disabled. It touches only buttons, never inputs. Hidden inputs are still sent; the buttons now carry no name, so nothing the host reads is lost by disabling them.
- Host (`UniversalPrintRoutes.cs:156-177`) reads `key` (KeyMatches), `pick` and `job` (lines 162-163) and nothing else from the form. Row Print sends `key=K, job=Jn` exactly; `HeldJobsPage.ReadRelease` (HeldJobsPage.cs:92-105) returns that one handle. Print selected sends `key` + each ticked `pick` via the form attribute. Result: YES, each row's Print posts its own job and key on a real submit. U43 models exactly this (`Sent` helper, script on) including the BASE control (row 2's Print sends `pick=J1`, no job), red-first and mutants mNamedButton / mNoFormAttr / mRowNoKey relayed from STATUS.
- Residual (drafter's Q2, form attribute UNMEASURED on the M577): if the printer's browser ignores `form`, the tick boxes have NO form owner (no ancestor form exists), so: (i) a row's Print is unaffected (its job is a hidden field inside its own form, no dependence on the attribute); (ii) Print selected posts `key` only; ReadRelease returns null for no job and no pick (HeldJobsPage.cs:107-110), the route answers 400 with the General error page (UniversalPrintRoutes.cs:164-168, `ErrorAsync` renders `ErrorPage` at PanelRoutes.cs:897-898), nothing is released and no handle is spent. It can never post another row's job, because an ownerless tick box is not sent at all. Not silent, not the wrong job: **Minor** (a feature that fails loudly; it is the drafter's Q2, landed by Tuesday's S4 call, and Sunday's device test is named for it). U43's `none` case pins the key-only post reading as null.

## B2. Encoding, cross-row handles, authorisation
- Handles and key are emitted via `PanelHtml.Handle` (PanelHtml.cs:96-104, 107-125): only A-Z a-z 0-9 `_` `-`, 1..limit chars, else BadHandle before any text is built; such values need no HTML escaping, so the value attribute cannot be broken out of. The key `k` is the same `PanelHtml.Handle(key)` at HeldJobsPage.cs Render, reused in every row form. Encoded at output: yes, by whitelist.
- Duplicate ids: the only `id` on the page is `up-pick`, written once (after the rows). Row forms carry no id. Duplicate job handles are refused at render (ArgumentException). A row form contains only its own `job` hidden field; a tick box names only `up-pick`. No path for one row's form to post another row's handle.
- Authorisation, read in the route: `ReleaseAsync` checks live panel session (403 SignInAgain), form key against the session (`session.KeyMatches`, 403 NotAllowed), then `session.TryTakeRefs(handles, PanelRefKind.HeldJob, ...)` (PanelSessions.cs:321-351): every handle must be in THAT session's ref table as a HeldJob, all or none, else 404; taken handles are dropped so a replay is 404. Unchanged by this diff; still authorised against the signed-in session.

## B3. Widening the UP page scanner (id, form)
- Before: `AllowedAttributes` was a closed list; any attribute off it was refused. Its purpose (PageScan.cs Tags summary) is closed lists of tags and attributes, double-quoted values, and no inline handler (no `on...` attribute). The URL guard is a separate scanner (`Origins`, reading href/src/action) and is untouched.
- Adding `id` and `form` adds no URL-bearing attribute (`formaction`, `formmethod`, `style`, `on*` remain refused), so the origin and inline-script guards are not weakened. What it gives up: a test-page could now route an input or button to another form by `form=` without the scanner noticing, and the scanner does not check that `form=` names an existing id or that ids are unique. On this page that is pinned by U07 instead (3 forms, exactly 2 ` form="up-pick"`, one `id="up-pick"`, no tick inside any form, no named button). **Info.**
- Only the UP copy changed: md5 of the Panel, Hub and Common copies are equal to each other (ce13bda0...), the Mailflow/OneDrive/SharePoint/Teams copies equal to each other (7ccb0087...); `diff` Panel copy vs UP copy shows only the summary sentence and the two attributes. Compare lists no other PageScan.cs. The panel README's "each equal in its four" sentence is now one pair short: recorded by the seat as owed text (FOR RECORDS), not in this lane's paths. Info.

## B4. Hosted and hygiene
- gh GET check-runs on ac44339b: total_count 4; windows, rules, linux, secret-scan each `completed success`.
- STATUS hosted line (relayed): linux total 6286 skipped 4; windows total 6286 skipped 21; unit 168 floor 168; rules 1217; attempt 1 on all four. Matches the commission's expected 6286 (T+1), 4/21, 168, 1217.
- Commit message: no non-ASCII (LC_ALL=C grep for non-printables, 0 lines); no B-number, seat id, Tuesday, X460, or person name in the message (count 0). Added lines of the diff: non-ASCII 0; seat ids / B-numbers / names 0. Cell ids U05/U07/U43 and "Backlog 472" are product references, not seat ids. Git author metadata is the repo owner's identity (expected, not in text).

## Other findings (adversarial)
- **Minor (seat-raised, confirmed by reading):** the script disables only the buttons of the form being sent (PanelAssets.cs:23-27). At BASE the one form locked every release button; now another row's Print or Print selected can be tapped before the next page loads, so two different jobs can both be released while the browser shows only the second answer. The same job cannot release twice (TryTakeRefs drops handles). No wrong job and no silent loss of the intended job; job source not wired at this main. For Sunday's test once releases are wired, or a later PanelAssets lane.
- **Info:** a form inside `<span class="ra">` is outside HTML's content model; parsers keep it (no enclosing form, so the form-element pointer is clear each time). Layout DERIVED, not rendered (seat-raised).
- NOT RUN by this reader: dotnet build/test, browser render, device. All test numbers relayed.

## Severity tally
Blocker 0, Major 0, Minor 2 (form-attribute fallback answers 400 loudly; cross-form double tap), Info 3.

VERDICT B3041B: GO
