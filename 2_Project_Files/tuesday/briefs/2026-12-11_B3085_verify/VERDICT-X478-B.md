# VERDICT X478 Reader B (security), commission B3085 (shape B3075), OXPd_2 kit B3068B, flow-1 card pages

Reader: B (security), in-session Agent, claude-opus-5-5. Read only; this file is the one write. Clock by `date` only: GETs at 2026-12-11 20:14:07 AEDT.

## Inputs read whole
Commission B3085; commission B3075 (shape, Reader B list, Rules); stamped kit B3068B (73 lines + stamp); its CHECK-RECEIPT (head read; it is the round-2 checker's receipt, no security content beyond the kit) and REBASE-RECEIPT (in the same output); rulings B3072 (lane B section: Q1-Q4 (a), texts DRAFTS, screens PDF to the product owner before any host serves the pages); drafter report B3068; STATUS `2026-12-11_B3068B_X478_STATUS.md` (READY 76695fcf); project `CLAUDE.md`. No `2026-12-11_B3068B_X478_ANSWER-*.md` exists in Tuesday's briefs folder (ls: 0).

## Subject (by GET and by git read verbs on the lane clone)
- `gh api -X GET .../compare/49ed8c93...b3068b/x478-oxpd-flow1-card-pages`: ahead 1, behind 0, 5 files, head 76695fcff0857796c3fdde3157a003014eaaa063. Main still 49ed8c934ea5d5fbfaf7dcc4f2cdd104847a8445.
- Files (`git diff --name-status --no-renames 49ed8c93 76695fcf`): A `src/Datasec.Suite.Panel/CardSignIn/CardSignInPage.cs`, A `.../CardSignIn/CardSignInStrings.cs`, A `.../CardSignIn/README.md`, M `src/Datasec.Suite.Panel/States/README.md`, A `tests/Datasec.Suite.Panel.Tests/CardSignInPageTests.cs`. Equal to the kit's OWNED PATHS; nothing else.
- Check-runs on 76695fcf by GET: windows, linux, secret-scan, rules: each completed success. No CodeQL run on a branch push (read on the PR, as the commission says).
- Commit identity: author and committer the repo's configured `kamil.kreiser@datasec.com.au` (no override visible); one parent 49ed8c93.

## Reader B checks (applied to this lane)

1. Values rendered from a card, device, user or directory: NONE. `CardSignInPage` has two public methods, `RenderLinked(PanelProfile)` and `RenderRefused(CardSignInRefusal, PanelProfile)` (CardSignInPage.cs:41, :63); no public member takes a string; every text is one of 21 compile-time constants in `CardSignInStrings.Get` (CardSignInStrings.cs:76-100). Encoding path, each checked at the head:
   - Linked page: titles and texts through `PanelHtml.Text` (`Text()` helper CardSignInPage.cs:84; sect line :47); step labels passed PLAIN to `HubFrame.Step`, which encodes them (HubFrame.cs:51), so no double or missing encoding; title passed encoded to `HubFrame.Render(encodedTitle)` as its contract says (HubFrame.cs:15,19).
   - Compact branch concatenates `done.Class` and `done.Word` raw (CardSignInPage.cs:46): both come from `StateRules.Tag(StateTag.Done)` = the constant `"tag tag-ok"` and an already encoded word (StateAction.cs:65). Same pattern as landed `LinkBadgePage.cs:18`. Safe.
   - Continue button: `StateRules.Button` encodes the label and passes the href through the `/panel/...` allow-list regex (StateAction.cs:22-23, 38-56); `PanelPaths.Apps` = `/panel/apps` (PanelPaths.cs:10).
   - Refusals: `StatePage.Render` encodes app name, message and the four declarations through `StateRules.Text` (StatePage.cs ~:89-94 at head) and buttons through `StateRules.Button`; Start again href `HubPaths.Prompt` = `/panel/hub/sign-in` (HubPaths.cs:15), allow-listed.
   - Both renderers return `RenderedPage(..., PanelFrame.ContentSecurityPolicy)` via the landed frames. No inline script; one external script `PanelPaths.Script` as on every hub page. CS01/CS02 run `PageScan.All` empty on all 21 page/profile cases (relayed from STATUS: green).
2. Secrets, tokens, card numbers, UIDs: none rendered, none logged. The folder has no logger, no exception message carrying a value (the only throws are `ArgumentOutOfRangeException(nameof(...))`, CardSignInPage.cs:76, CardSignInStrings.cs:99), no Identity or Secrets reference (README.md:5, confirmed: no `using` beyond Panel.Hub and Panel.States). CS05 asserts no public property named token/secret/password/credential.
3. Forms and links: no `<form>` on either page (CS01 asserts 0 on the linked page; the refusals are StatePage output, which writes no form). The only emitted links are two same-origin GET navigations (`/panel/apps`, `/panel/hub/sign-in`), both through the allow-list; no state change by link, so no anti-forgery key is needed here; no external host.
4. Off by default / unreachable: `git grep CardSignIn 76695fcf` outside the new folder and its test file hits ONLY `States/README.md:42` (prose). No reference from `src/Datasec.Suite.Server`, no route; no reflection-based type discovery in `src` (`GetTypes`/`GetExportedTypes`/`Assembly.Load` 0 hits). The default build serves exactly what main serves. Meets kit SPEC header and B3072 lane B.
5. Input validation: undefined refusal refused FIRST (switch default, before any profile read), undefined profile refused by `PanelShell.BodyClass` before anything is built (RenderLinked :43; RenderRefused via StatePage.Render). CS03 covers 0, 99, profile 99 on both, text 999 (relayed green).
6. Tests vs defects (relayed, not run by me): red-first 24 red / 1 green (CS05) as predicted; mutants mWrongState->CS02, mContinueHub->CS01, mCompactSteps->CS01, mTextTwice->CS04 (+CS02 x12 extra, recorded), mStringParam->CS05; each named cell red. Whole run 6458 failed 0; hosted PASS (total 6458 both legs, rules 1253). I ran no build or test.

## Findings
- Info I1: No cell would red on a removed encoding call in this folder, because all 21 texts are constants with nothing to encode (CS04 asserts exactly that). The safety rests on the landed helpers (`HubFrame.Step`, `StateRules.Text/Button`) and on no caller value being taken; the folder-level rule "no public member takes a string" IS tested (CS05, mStringParam). Acceptable for this lane; a lane that adds a caller value (for example a "signing in as" line, Q1) must add an encoding cell with a `<>&"'` value.
- Info I2 (for lane F, the wiring): the refusal texts distinguish `HeldByAnother` ("already linked to another account") from `AssociationInvalid`/`Ambiguous`. Once served, a person holding any badge at a panel can learn whether that badge is enrolled to some account. This is the product's chosen behaviour (Q4 (a), texts carry the cause) and the drafts are rewordable (Q3); recorded so lane F and the product owner's screens PDF review see it. Not a defect of this lane.
- Info I3 (for lane F): `RenderLinked` says "the linking signed the person in" and links to `/panel/apps`; the page itself grants nothing. Lane F must serve it only after a real linking with a session already established, never as a GET that implies sign-in; `/panel/apps` must keep its own session check.
- Info I4: the badge-unknown state is a signed-out state (StatePage SignedOut BadgeUnknown => true), so the refusal pages draw no rail and no sign-out link, matching the refusal (nobody signed in). Correct.

No Blocker, no Major, no Minor.

## NOT RUN (stated by the seat; not counted against this lane; a later lane must cover before the pages are served)
- Route: nothing serves these pages. Lane F (wiring) owns the outcome-to-page map and routes; it must keep I2 and I3 in view, and keep the B3072 condition: the rendered screens PDF of every page and state goes to the product owner before any host serves them.
- Browser render and CSP behaviour in the panel browser; fit on 480x272; wording on a device; printer run. Each to the wiring lane or a device session, before or at first serving.

VERDICT B3085B: GO
