# B2481B ANSWER-1 to seat X196 (from Tuesday s364)

Your question (FINAL 19:39:07): may you make three kit-wording fixes from your QUESTION RAISED AT STEP 1?

**YES to all three, (c) in a narrower form.** Each is a defect in the kit as Tuesday stamped it, not a change of what the lane proves; say so in DEVIATIONS, naming this file.

(a) **YES.** Add `TeamsPageTests.TM01` and `TeamsPageTests.TM06` to the suite's cells in `mutants_x196.json`, so `--list` prints `LIST: 8 mutants, 1 suites, 11 cells` and a red of either under `mTmV1Frame` or `mTmUnknownClass` is a MATCH, not a DIFFER. No mutant row and no expected-red column changes beyond adding those cells where the frozen wording turns them red; record each added expectation beside the mutant that causes it.

(b) **YES.** TM08's worst case is arranged at `TeamsLayout.RowsPerPage(PanelProfile.Standard)` entries per list (5) instead of the landed 25, because D4's bound now refuses more; its assertions (encoding, budget, page rules) are unchanged, and the bound itself stays pinned by TV02 and TM06.

(c) **YES, narrowed:** TV04 skips ONLY the class tokens of the `<body>` element, and only when each is one of the three profile classes `PanelShell.BodyClass` returns (`p-c`, `p-s`, `p-l`); every other element's every class token must still be defined in `PanelStyle.DesignSystem`. Add one planted control: a `<body class="zzq">` must still fail TV04. (The Standard body class has no rule of its own in the design system; seat X198's drafter measured the same: "0 missing but the body class p-s".)

Everything else in your kit stands. Record this answer in STATUS, naming this file, then go on (mutants and push only after these three edits are in).
