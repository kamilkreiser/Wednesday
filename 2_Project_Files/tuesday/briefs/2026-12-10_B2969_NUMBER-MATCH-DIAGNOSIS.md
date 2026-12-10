# B2969 — Number-match "did not match" on M577 at dd17b4cf: diagnosis

Reader: B2969 (read-only). Tree: `git archive dd17b4cf` from `OXPd_2/.tools/b2963a-x420/clone`, extracted to the scratchpad. Nothing built, run, or sent. No lab, Azure or network access.
Symptom: the right number was tapped (the 3rd button, twice). The printer drew "The number did not match. Nothing was signed in."

## (1) Causes, most likely first

### C1: the panel's shared script disables the tapped button inside `onsubmit`, so the POST carries no `pick` field and the server reads it as a mismatch. DERIVED (code plus the HTML form-submission spec). Very likely.

Chain, every link MEASURED in code at dd17b4cf:
- `src/Datasec.Suite.Panel/Hub/PhoneSignInPage.cs:285` and `:369-371`. The match form has three `<button type="submit" name="pick" value="0|1|2">`. The place is sent **only** as the submitter button's name and value. There is no hidden input.
- `src/Datasec.Suite.Panel/Hub/HubFrame.cs:43`. Every hub frame page loads `/panel/assets/panel.js`. `RenderMatch` keeps it (doc at `PhoneSignInPage.cs:276-277`: "The frame's script stays"). Only the waiting pages swap it for `phone.js`.
- `src/Datasec.Suite.Panel/PanelAssets.cs:16-30`. That script sets `forms[i].onsubmit = function(){ ...buttons[j].disabled = true; ... return true; }`. It disables **every** button in the form, including the one tapped.
- HTML spec: the submit event fires first, then the entry list is built, and that step skips disabled controls. The submitter button is now disabled, so `pick=<n>` is left out and the body is empty (`Content-Length: 0`). This is long-standing behaviour in WebKit, Blink and Gecko. (DERIVED: not measured on the M577. The M577 ran ES5 and loaded a local script in the lab, `PhoneSignInPage.cs:127`, so the handler does run.)
- `src/Datasec.Suite.Server/Oxpd1/PanelPhoneSignIn.cs:681`. `PanelRoutes.One(form, "pick")` returns null when the field is missing (`src/Datasec.Suite.Server/Panel/PanelRoutes.cs:809-810`).
- `src/Datasec.Suite.Server/Oxpd1/PhoneLink.cs:317`. `PlaceOf(null)` is -1. At `:287-296`, any place below 0 gives `EndAs(PhoneLinkState.Mismatch)`.
- `PanelPhoneSignIn.cs:184-187` returns `PhonePick.Ended` with state Mismatch. `:689-695` then draws `PhoneSignInEnd.Mismatch`, which is the string at `src/Datasec.Suite.Panel/Hub/HubStrings.cs:267`.
- The server's own test MEASURES this end-to-end. `tests/Datasec.Suite.Server.Tests/PanelPhoneMatchCellTests.cs:89,103` (M02 `"none"`, empty body) asserts exactly `MismatchText`.

This fits every observation:
- Any button fails, whichever one is tapped.
- The phone side completed. Without that the link would still be Linked or Away and the POST would have gone back to the page as 303 Waiting, not Mismatch.
- The binder cookie survived. Without it the answer would be 403 SignInAgain, which is different text.
- Tapping the 3rd button twice is a coincidence (1/3 chance each time) and plays no part.

### C2: the panel browser sends the button's label ("36") instead of its `value` ("2"). DERIVED. Possible, unmeasured.
Old IE-style engines did this. It ends the same way: `PlaceOf("36")` is -1 because of the length-1 rule (`PhoneLink.cs:317`), so the result is Mismatch. The C1 fix proposed below also fixes C2, because it stops depending on submit-button values.

### C3: a forwarder in front of the server (the X421 path) drops or rewrites the urlencoded body. DERIVED. Low.
An empty or altered form also gives `pick` = null, then Mismatch. The forwarder is not in this tree, so it was not checked. Only relevant if the printer reaches the server through it.

### Ruled out (MEASURED in code)
- **Choice order or index mismatch.** `Draw()` (`PhoneLink.cs:320-344`) fills `_choices` once. `TryLook` copies them in order (`PanelPhoneSignIn.cs:132`). `PageAsync` renders `Choices[0..2]` as Pick(0..2) (`:642`, `PhoneSignInPage.cs:285`). `Pick` compares `_choices[place] == _number` (`PhoneLink.cs:288`). The phone shows `link.Number` from the same link (`PhoneLinkRoutes.cs:154`). There is no second shuffle and no reordering CSS (`PanelStyle.cs:315-330`: inline-block, normal flow).
- **Type or format.** Ints are compared to ints. The place is a single character `'0'..'2'`. The number is never parsed from the form.
- **Lost binder cookie or stale entry.** These give 403 SignInAgain (`:683-685`), Waiting (`:686-688`) or Expired/Refused. None of them gives Mismatch.

## (2) Every path to "The number did not match. Nothing was signed in."
The only source is `HubStrings.cs:267` (`HubText.PhoneMismatch`). Its only use is `PhoneSignInPage.RenderEnded`, `PhoneSignInPage.cs:234`, for `PhoneSignInEnd.Mismatch`. The only producer of `PhoneLinkState.Mismatch` is `PhoneLink.Pick`, `PhoneLink.cs:296`. It is reached when:
  a. the pick is missing, empty, two values (`One` gives null), more than one character, or not 0-2; **this includes a missing `pick` field (C1)**;
  b. the pick is a valid place that is not the phone's number.

There are two renderers:
- P1: `MatchAsync` → `TryPick` → `PhonePick.Ended` with Mismatch (`PanelPhoneSignIn.cs:689-695`). This is the live path.
- P2: `PageAsync` default branch with `look.State == Mismatch` (`:646-654`). In practice it cannot be reached, because `TryPick` always ends and drops the entry after a mismatch (`:184-185`), so a later GET hits 403 SignInAgain.

The phone-side text at `HubStrings.cs:274` ("...If the printer says the number did not match...") is a warning on the phone, not this end.

## (3) Why the tests did not catch it
- The server cells (`PanelPhoneMatchCellTests` M01-M12) post raw bodies such as `"pick=" + RightPlace(...)` straight from HttpClient (e.g. `:68`). They never render the page, never run `panel.js`, and never build the form the way a browser does.
- The page test `tests/Datasec.Suite.Panel.Hub.Tests/PhoneSignInPageTests.cs:400-420` (P08) checks the button markup, but nothing checks what a browser would send from that markup with the frame script on the page.
- `panel.js` is only scanned for ES5 (`tests/Datasec.Suite.Panel.Tests/PageRuleTests.cs:63-64`). Its interaction with submitter-valued forms is untested.
- M02 `"none"` actually *asserts* that a pick-less POST is a Mismatch. That is the failure the printer hit, but it is labelled as a wrong pick.

## (4) Proposed fix (no code written)
Make the pick independent of the submitter's value. Preferred option:
- Render each choice as its **own** form: `<form method="post" action="/panel/hub/phone/match"><input type="hidden" name="pick" value="N"><button class="ps-num" type="submit">36</button></form>`, three times. Hidden inputs are never disabled by `panel.js`, so the value always arrives. This is also the pattern every other panel form already uses (`OptionLayout.cs:159,169`, `UploadResultPage.cs:64`). It fixes C1 and C2.

Alternatives:
- Change `panel.js` to disable buttons only after the entry list is built (for example `setTimeout(…,0)`), or to skip the submitter. This is weaker because it still depends on the browser sending the button value, so C2 remains.
- Optional server hardening: a POST with **no** `pick` field could be treated as "nothing picked" (back to the page, link kept) rather than Mismatch. That is a product and security call. It keeps one-try semantics for real picks and does not hand out a free retry for empty posts only if it is bounded. Owner to decide.

Cells that would prove it:
- RED now, GREEN after (page level, Hub.Tests): render `RenderMatch`, run a browser-faithful form serialiser on it (submit button with `panel.js` semantics applied: every `<button>` in the form disabled before the entry list is built), and assert the serialised body is exactly `pick=<place>` for each of the 3 buttons. At dd17b4cf it serialises to an empty body.
- RED now, GREEN after (server level, Server.Tests): GET the match page through the rig, parse the form, build the body the way a browser does from the tapped button's form (hidden inputs plus the submitter if not disabled, after applying `panel.js`), POST it for the right place, and expect 303 `/panel/apps`. At dd17b4cf this gives the Mismatch page.
- Update P08 to the new markup: 3 forms, 3 hidden `pick` inputs, no `name` on the buttons.
- Relabel M02 `"none"` as a "no pick field" case and keep it asserting whatever the owner picks for the optional hardening.
- If possible, a headless-browser cell (real WebKit) with the real `panel.js`, to measure C1 instead of deriving it.

Sibling defect, same mechanism (DERIVED): the Universal Print per-row Print button `<button type="submit" name="job" value=handle>` (`src/Datasec.Suite.Panel/Apps/UniversalPrint/UniversalPrintLayout.cs:35`). It is read at `src/Datasec.Suite.Server/Panel/UniversalPrintRoutes.cs:163`, and its pages load `panel.js` too. On a real browser that tap would send no `job`, giving 400 General when no checkbox is ticked. Worth one look before the fix lands.

## (5) What a lab read could confirm
- **The container log cannot.** `ServerHost.cs:78` sets `Microsoft.AspNetCore.Hosting.Diagnostics` to `LogLevel.None` (no "Request starting … <content-length>" line). The tree has no request logging. The pick is deliberately never logged (M12). One container log read will not decide C1 vs C2.
- What can decide it, in order of cost:
  a. **No lab needed.** Open the rendered match HTML (P08's string plus `panel.js`) as a local file in any desktop browser with devtools and tap a number. The Network tab will show an empty form body. That confirms the browser half of C1 on mainstream engines.
  b. If the X421 forwarder logs request sizes or bodies: the `Content-Length` of the two `POST /panel/hub/phone/match` at about 11:54 and 11:56 AEDT. 0 means C1. About 6 bytes (`pick=2`) means C1 is false and points at C2 or C3. More than 6 (`pick=36`) means C2.
  c. One-off lab page (approval-class, owner's call): the same three buttons posting to an echo endpoint, once with `panel.js` and once without, read on the M577 panel. This measures C1 and C2 on the real engine.

B2969: DONE
