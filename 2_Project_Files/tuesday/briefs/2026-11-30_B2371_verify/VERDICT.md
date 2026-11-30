GATE B2371: GO WITH FINDINGS @ fd38f50 on main e5322eb

Tier G1, read-only Opus reviewer. Head `fd38f5013023d285c62ab58b555ad1598136f383` on `b2359/x156-panel-mailflow-pages`; main `e5322eb4ee287fb66f52ccc5c51237c2a09c2684`.

**A scratch build/test of my own WAS run**, only inside `scratch/` of this folder: a local clone of the seat's clone checked out at fd38f501, restore offline (`--source` an empty folder, `--locked-mode`, `CI=true`) against package copies (`cp -Rc`) in `scratch/nuget`, `HOME`/`DOTNET_CLI_HOME`/`TMPDIR` in `scratch/home`; Mailflow test project only; no lock, no port. **`scratch/` is 459 MB, untracked and NOT ignored in the TUESDAY repo (it holds a nested git clone and package copies): it must not be committed. Move it to quarantine or ignore it before the next wrap commit.**

## Findings (ranked)

1. **(LOW-MEDIUM) `PanelHtml.Shorten` is not tested on these pages at any single call site.** Measured with my own mutants (scratch build, Mailflow executable run whole):
   - `gShortenSubject` (MailListPage.cs:68 drop Shorten): `Total: 21, Errors: 0, Failed: 0` -> SURVIVES.
   - `gShortenSender` (MailListPage.cs:72): `Failed: 0` -> SURVIVES.
   - `gShortenRecipients` (MailMessagePage.cs:50): `Failed: 0` -> SURVIVES.
   - `gShortenAll` (all three): `Failed: 1`, red MF09 only (the inbox's 25 x 2 x 200 quotes then exceeds the 65536 budget).
   No cell asserts the cut (`...` at 77 units). The same gap gates B2367 and B2368 found on Teams and SharePoint. Not a security defect: `Text` still encodes every value; the loss would be page length only, and the budget cell catches the worst combined case.
2. **(LOW) The Cc bound is tested only through the To line.** MF03 builds 10 and 13 To recipients and no Cc. Mutant `gCcUnbounded` (MailMessagePage.cs:47/53 exempt only the Cc label from the bound): `Failed: 0` -> SURVIVES (MF09's 50 Cc stay inside the budget after Shorten). Today To and Cc share one function (`AppendRecipients`), so the bound holds for Cc by code reading; a cell cannot fail on a Cc-only divergence.
3. **(LOW) The message page's footer is unasserted.** Mutant `gMessageFooterDropped` (MailMessagePage.cs:35 removed): `Failed: 0` -> SURVIVES. MF02's expected block ends at the no-body line; the footer is asserted only on the inbox (MF01).
4. **(NOTE, owed to the host lane)** The handle rule (PanelHtml.cs:107-123: 1-128 of `[A-Za-z0-9_-]`) is what stops a message id or next-page address from reaching a page; a service id that happens to fit that rule would render. The README line 34 promise ("a message id ... is never rendered") is therefore the host's to keep with its handle table (already listed as owed).
5. **(NOTE, seat-reported)** MF09's `WEIGHT` lines are not printed in the executable's default output; page weights are unmeasured in the record (the cell's `InRange(1, 65536)` assertion is the check).

Controls that DID fire (my mutants, same build): `gComposeActionInbox` (form action -> inbox) red MF04; `gNotSentAsSent` red MF05 row NotSent; `gNextUnchecked` (cursor without `Handle`) red MF07 row next. My green control: `Total: 21, Errors: 0, Failed: 0`. Every mutant undone, sha256 equal; `git status --porcelain` of the scratch clone 0 lines after.

## The questions

- **Any view value without `PanelHtml.Text`/`Handle`?** No. By reading all 4 renderers: every `From`/`Subject`/recipient goes `Text(Shorten(..))` (MailListPage.cs:68,72; MailMessagePage.cs:50); times `Text(When(..))` (MailListPage.cs:48; MailMessagePage.cs:26); handles `Handle(..)` (MailListPage.cs:22,26,46; MailComposePage.cs:14); the title passes through `Subject()` (MailMessagePage.cs:36). Only raw appends are constants, field names and the pre-checked `next`/`k`. MF06 (5 hostile rows, both pages) and seat mutants mSubjectNotEncoded/mSenderNotEncoded red.
- **Any link/target/query leaving `/panel/` or non-handle?** No. Hrefs/actions are `MailflowPaths.*` (`/panel/mailflow/inbox|message|compose`, MailflowPaths.cs:11-17) or landed `PanelPaths.Apps`/`SignOut` (PanelPaths.cs:10,13); query values only `Handle(message.Handle)` and the `Handle`d `next`. CSP `form-action 'self'` (PanelFrame.cs:39), asserted MF09.
- **Service id or typed value reach a page?** No typed value: the four fields render `value=""` always (MailComposePage.cs:52; MF04 whole form; mFieldPrefilled red). Service id: only via the handle rule (finding 4).
- **Bounds at the edge?** Yes: 25 render 25 `<li>`, 26 `TooManyEntries` (MF08; mMessageBoundOff red); 10 To shown with no "more", 13 shows 10 + `and 3 more`, no r10 (MF03; mRecipientsUnbounded red). Cc via shared code (finding 2).
- **README states device/Microsoft behaviour as fact?** No. Count of `graph|microsoft|hp |device` in the whole diff: 0 (same-file control `mailflow` etc. 127). Printer lines 43-45 are marked UNMEASURED / "not known". The module facts it names exist at the head: `MailReader.ListAsync/ListMoreAsync/ReadAsync` (MailReader.cs:75,92,107), `DefaultPageSize = 25` (MailReader.cs:36), `MailComposeFailure.SendRefusedDraftDeleted/SendRefusedDraftKept/SendOutcomeUnknown` (MailComposeException.cs:16,19,22), `MailMessageSummary` To/Cc/marks (MailMessageSummary.cs:35-50); launcher "not available yet" (LauncherPage.cs:46, PanelStrings.cs:117).
- **Form to anything but compose; any non-Sent outcome reading as sent?** One form, `action="/panel/mailflow/compose"` (MailComposePage.cs:16; MF04 counts 1 `<form`; my gComposeActionInbox red). Outcome switch: only `Sent` -> "was sent"; `NotSent` -> not sent; every other value incl. 99 -> may have been sent (MailComposePage.cs:36-41; MF05 4 rows; mUnknownOutcomeNotSent and my gNotSentAsSent red).
- **Shorten tested?** No at any single site (finding 1).

## Records checked

- Committed bytes = frozen MANIFEST: **9 of 9** sha256 equal (raw blobs fetched by `gh api git/blobs`, `git hash-object` of one equals its compare sha; planted one-byte flip unequal); also equal to `panel_lane.py`'s `mailflow` MANIFEST lines 55-63; `panel_lane.py` 01b5c323..., `rows_mailflow.json` 6a8965b1... as the kit names. `PageScan.cs` blob 23d65900 = the landed OneDrive and Panel copies (D5).
- Compare e5322eb4...fd38f501: `ahead 1 behind 0`, merge base e5322eb4, 1 commit (one parent e5322eb4), 9 files all `added`, 1060 additions, 0 deletions; no landed file changed; `.github` diff rc 0. Branch ref and main read live at GitHub.
- Red first: `red-build.log` 14 `error CS` lines (`/usr/bin/grep -i -c`), `7 Error(s)`, `Build FAILED` 1 (CS0103 x6, CS0234 x2, CS0246 x6); green-build 0 `error CS`, `0 Warning(s)`, `0 Error(s)`.
- Mutants: `mutants.out` last line `MUTANTS: 11 of 11 MATCH, 11 of 11 undone equal`; 11 MUTANT lines each MATCH, undone equal True.
- Hosted: check runs at GitHub for fd38f501: 4 (linux, secret-scan, rules, windows), all `completed success`; workflow runs for the head 1: `46417361303` ci push success attempt 1. Seat's `hosted.out` last line `HOSTED fd38f5013023d285c62ab58b555ad1598136f383: PASS`. Open pull requests 0 (control: closed lists 97, 96, 95). CodeQL: no CodeQL workflow file at the head (`.github/workflows/` holds `ci.yml` only); the pull request's own run is the check.
- Commit text names no person or decision-maker (count of person/seat/card words in the diff 0, control 127); addresses only `@example.test`.

## FOR RECORDS

The Mailflow panel pages (inbox, message header without body, new-message form, page after a send) were reviewed at G1 and pass: the committed nine files equal the frozen bytes, the eleven planned mutants each turn their expected cells red, both hosted legs and the rules and secret-scan jobs are green, and no landed file changed. Three test gaps were measured with additional mutants and remain open for a later test line: the display-name shortening is not asserted at any single call site (only the page budget catches all three together), the Cc line's bound is exercised only through the shared To code, and the message page's footer is not asserted. Keeping service ids off these pages rests on the host's handle table, owed to the host lane.
