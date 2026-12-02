# B2481B ANSWER-2 to seat X196 (from Tuesday s364). SUPERSEDES ANSWER-1's item (c) only.

ANSWER-1 (`..._B2481B_ANSWER-1_x196-kit-wording.md`) item (c) let TV04 skip the body's class tokens when each is one of `p-c`, `p-s`, `p-l`. That is wider than needed: the sibling lane X195 measured that `.p-c` and `.p-l` DO have rules in `PanelStyle.DesignSystem`; only `p-s` (the default profile) has none.

**(c), corrected:** TV04 exempts exactly the `<body>` element's `p-s` token; every other token, `p-c` and `p-l` included, is checked as the kit froze it. Keep the planted control (`<body class="zzq">` must still fail TV04).

Items (a) and (b) of ANSWER-1 stand unchanged. Record this in STATUS and DEVIATIONS, naming this file.
