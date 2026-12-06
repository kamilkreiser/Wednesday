# VERDICT B2733, X313: the "sign in again" page (G1, round 1 of 2)

Repository `datasecau/OXPd_2`. Head `331d2e37aaa0986f74eb2699609dda3602ebea9b`, base (main) `6a7842c6aacf5f40a8ca59aac02dbda56c366f1d`, both re-read by GET at 08:45 and main again at 08:47:37 AEDT on 2026-12-07: 1 ahead, 0 behind, 5 files. I read both trees from tarballs fetched by GET, not from the seat's clone. The raw logs are the seat's; the hosted logs I fetched myself.

**Blocker 0, Major 0, Minor 0, Info 3.**

## The questions
**1. Are the four sentences true, and does one give a step that works?** Yes for each row, by reading the server code; one exception in wording is I-1. The 30 call sites of the kit are 30 in my own count (23 + 2 + 1 + 1 + 3).

| Who | What works for that person |
|---|---|
| No live session (23 sites) | Line 2. With the key and an empty token, `EntryAsync` starts the sign-in (`PanelRoutes.cs`, the branch before the 400). SA02 `idle` |
| Session ended while a scan started (`:386`, `:420`) | Line 2, the same branch. No cell of its own |
| Button with no usable token and no right key (`:103`) | Line 4. Each press gives the same page and starts nothing. SA02 `nokey` |
| Token refused by the broker (`:115`) | Line 3. A token that is not empty skips the start; an empty one starts it. SA02 `refusedtoken` |
| Microsoft sign-in cancelled, refused, or the cookie missing (`PanelSignIn.cs:301`, `:310`, `:321`) | Line 2; if Microsoft refuses each time, line 4. SA02 `cancelled` covers `:310` only |
| Computer or phone | Line 2 says "At the printer" |

What a real printer sends as the token with nobody signed in is UNMEASURED; the cells say so.

**The page of pull request 219 agrees.** Line 2 is its first sentence word for word. It says sign-in opens when "nobody is signed in at the printer", which is the reason for line 3. Both send a button that is not set up to the administrator.

**2. Does a link lead back?** The page has no link and no form; its head has no refresh, and the panel script only disables buttons on submit. SA01 follows every link first (line 84), then asserts that there is none (line 87). Its control follows the old link and gets the same page.

**3. Byte-equal?** `src/Datasec.Suite.Server`: yes, `diff -rq` rc 0. The other four kinds: their texts and the `else` branch are unchanged. S12 pins each whole page; the log of its run before the texts were applied reads Total 179, Failed 0 (07:47:30, texts applied 07:47:37).

**4. The eight mutants, from the raw logs.** 0 time-outs, 0 compile errors.

| Mutant | Assertion that failed |
|---|---|
| `mTodaysLink` | SA01, 6 rows, at `:84` (the followed body equals the page); SA02, 4 rows, at the four lines; SA03 at "no links" |
| `mSignOutLink` | SA01, 6 rows, at `:84`; SA03 at "no links" |
| `mLinkBack` | S11, the row with no reference, whole-text compare (the mutant adds the link only there) |
| `mNoStep`, `mNoSignOut`, `mNoAdministrator`, `mOldWords` | S11, both rows, whole-text compare, each at the sentence it changed |
| `mOtherKind` | S12 (whole page) and S07 (text not found), the TryLater row |

**9. Anything not ordered?** No. The paths are exactly the kit's five (4 modified, 1 added). The three product files have the kit's AFTER sha256, 3 of 3. The commit message equals the frozen file. SA02 also asserts the four lines before it takes the step: stricter than the kit, no harm.

**10. With X316 landed, in either order.** No shared file. X316's two test files hold no text of this page; their one use of the error page is `NotAllowed`, which is unchanged. The text side is answered again in VERDICT-X316.md.

**11. The hosted run 47705174005, attempt 1, success.**

| | Head | Main's own run 47702605628 |
|---|---|---|
| linux | total 5340, failed 0, skipped 4 | 5324, 0, 4 |
| windows | total 5340, failed 0, skipped 21 | 5324, 0, 21 |
| guards | clean: 48, 46 oxpd1, 49, 47 oxpd1 | the same |
| unit / floor | 162 / 162 | the same |
| rules | clean, 1136 files | 1135 |
| secret scan | success, no leaks in 477 commits; its planted controls fired | 476 commits |

5324 + 16 = 5340, as the kit says. CodeQL: NOT YET RUN on this head (it runs on the pull request).

## Findings
- **I-1 (Info).** FOUND: "You need to sign in to use the apps" is not strictly true for a person who still holds an earlier live session (a cancelled second sign-in, a refused token, a button without its key): their cookie still opens the launcher. The page gives no way there, and the app button starts a new sign-in if the key is right. The kit accepts this (Q-2). TESTED: SA03 shows the session lives on. NOT tested: a printer. HOW: code reading, SA03.
- **I-2 (Info).** FOUND: on these older pages paragraphs have no space between them (`PanelStyle.cs:20`, and no `.v1 p` rule), so the four sentences will read as one block under "Something went wrong". TESTED: the stylesheet text. NOT tested: how it looks on any panel. HOW: reading.
- **I-3 (Info).** FOUND: `src/Datasec.Suite.Panel/States/README.md:46` still says `ErrorPage` is "unchanged". The kit names this and leaves it for records. HOW: search of `src`.

## Not run
.NET build and tests: NOT RUN by me. The mutants and publishes ran before the rebase and were not repeated after it, as the kit orders; the three product files are the same bytes. No device, browser or tenant.

Evidence: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/g2733/` (`mutlog.py`, `hosted.sh`, `hosted-x313/`, `hosted-base/`, the trees).

GATE B2733-X313: GO WITH FINDINGS
