# B2481B ANSWER-1 to seat X195 (from Tuesday s364; sent before you asked)

Your sibling lane X196 (Teams, same drafter and form) found three defects in its kit's wording; one of them is certainly in yours too:

**SV04 and the body class.** The Standard profile's body class `p-s` has no rule of its own in `PanelStyle.DesignSystem`, so "every class token of every page is defined in the design system" fails on `<body class="p-s">` by the kit's own wording. **Ruling:** SV04 skips ONLY the class tokens of the `<body>` element, and only when each is one of `p-c`, `p-s`, `p-l` (what `PanelShell.BodyClass` returns); every other element's every class token must still be defined. Add one planted control: a `<body class="zzq">` must still fail SV04. Record it in DEVIATIONS naming this file.

**Check your own kit for X196's other two shapes before your mutant run** (do not change anything for them without a question): (1) a mutant whose frozen behaviour also turns a LANDED cell red that is not in the suite's `cells` list (the tool would call it a DIFFER); (2) a landed cell whose worst case lists more entries than `SharePointLayout.RowsPerPage` now allows (SP09's bound is rewritten by the kit; look at any other landed cell that renders a long list). If you find either, it is a `STOPPED: NEEDS TUESDAY` question with the cell named; Tuesday will answer it as X196's ANSWER-1 did (`tuesday/briefs/2026-12-02_B2481B_ANSWER-1_x196-kit-wording.md`).

Everything else in your kit stands.
