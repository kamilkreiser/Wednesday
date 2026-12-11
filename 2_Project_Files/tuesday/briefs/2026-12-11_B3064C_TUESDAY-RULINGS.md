# TUESDAY RULINGS for kit B3057C (X470, Universal Print pull release at sign-in), from FIX report B3064C. Rulings are Tuesday's (coordinator), not Kam's. They go into the kit's S4 slot at the stamp.

- Q1 Cancel: (a). A new seam IPanelPullCancel, not wired by the host; Cancel answers an honest 503 "could not be stopped, may still print". The screen must never say a job was cancelled when it was not. Real cancel is a follow-up lane (records ticket owed), not lane B's file in this round.
- Q4 pause: (a). Deployment key Suite:UniversalPrint:PullSignOutSeconds, default 10 s, range 10-30. Written as a design figure from design 02 F59, not Kam's word; Kam can change it at Sunday's test.
- Q6 device end: (a). Same rule as the POST: the device is asked only when the UI-context header comes. Whether the printer browser sends it stays UNMEASURED and is named in the lane's report for the Sunday device test.
- Note P7 (C-326 Q5 a beside Q3 a): the drafter's reading stands. Q5 a's own words say "A signed-in user is still signed out at the Q4 limit", so the release screen signing out after the pause does not contradict it.
- K11 limit "token in the signed-out URL": NOT accepted. No token, code or session value may appear in a URL the lane writes (query string or path). If the lane cannot avoid it, the seat writes STOPPED: NEEDS TUESDAY token-in-URL with the line it would need.
- K11 limit "mid-session auto-release on a late first launcher GET": accepted as a NAMED LIMIT for this lane only (the feature stays behind its lab switch, off by default). The seat adds a test that pins the current behaviour with a comment naming the limit, and its report lists it for a records ticket.

Source for "off by default": kit B3057C line 12 (switch read from Suite:UniversalPrint config) and line 20 (PU01 "switch absent: launcher 200, ListCalls 0"), read by Tuesday with grep.
