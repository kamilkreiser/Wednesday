GATE B2273: GO WITH FINDINGS @ e5939b4 on main 07afc5f

Gate G1, OXPd lane N3 round 1 of 2, the panel pages (kit B2261, seat X127; S4: Q1 "a" and Q2 "a" IN WORDS, Q3 to Q12
as stamped). One Opus reader (claude-opus-5-5), in-session, read-only, for Tuesday s343. Read whole: the commission,
the kit (330 lines), its drafter report, the seat's STATUS (251 lines, DEVIATIONS first), the B2267 form. Clock: first
`date` 00:38:37, last read of main and the branch 00:56:01 AEDT 2026-11-30; probe 2 ended 00:58:20 (its slot taken; the run printed before 00:58:43).

Head `e5939b4a12d76679985f242258aa1ea5de3d8ad4` on `b2261/x127-panel-pages` (matching-refs ONE row), ONE commit, one
parent `07afc5fc` (PR 85, = main at every gate read), tree `f4a8bd7e41addde63f794e3ab8ce5c2e6eac3a08` (gh api GET and
the gate clone agree; 883 files); 21 rows, 20 A and 1 M, all under the three panel folders; 2310 insertions, 1
deletion; message = the kit's `commit-message.txt` byte for byte (`git cat-file commit` body, cmp rc 0). compare
main...head: ahead 1, behind 0, 21 files. Open pull requests 0; open code-scanning alerts 0.

Measured 00:38 to 00:58 in scratch `fleet/state/s343/g2273/`: a `git clone --no-hardlinks` of the lane clone checked
out at the head, `cp -Rc` copies of the lane's `gate/`, `logs/` and `predictions.txt`. Every program ran from those
copies, unchanged (the nine tools hash to THE TOOLS and S8; the rows file to the seat's `1103e5d1...`). The probe ran
in a SECOND copy of the gate clone (`probe/clone`) with two probe files added there only, through the runner v3 copy
(its own lane folder `probe/lane`; six heavy jobs, one at a time, no slot held at the end). No write to the project
checkout, the seat's lane, GitHub or Jira; no az; no read of `4_Credentials/` contents; HTTP only `gh api -X GET`.
Nothing deleted (one move into `g2273/_quarantine/`). No mail.

## Re-measured by the gate (instrument named; outputs in evidence-runs.txt)

- **Diff** (`git diff --name-status 07afc5fc e5939b4a`): exactly THE OWNED PATHS, 20 A + 1 M. Projects, locks, props,
  slnx, global.json, NuGet.config, `.github`, `build`: `git diff --quiet` rc 0 (and check 2: 13 of 13 byte-equal).
  `AssemblyMarker.cs`: the one summary line, now the kit's frozen text.
- **Static checks** (`checks_n3.py` over the gate clone's index = the head): `CHECKS: 12 of 12 PASS`, every control
  FIRED (cells 38 of 38, PREDICTED cases 62 + 30; strings 31 of 31 once in `PanelStrings.cs` and nowhere else; frozen
  constants 12 of 12; asset lines 17 of 17; B-numbers, seat ids, lane names 0 over 2310 added lines; README needles 6
  of 6). The two `PageScan.cs` `cmp` equal.
- **The assets, whole and in order** (gate's `assets_check.py`, a stricter read than check 10's per-line census): the
  C# raw strings, dedented, equal THE ASSETS' 14 script and 5 stylesheet lines byte for byte (control: one planted line
  differs).
- **Words and secrets:** `words.py --control` 13 of 13; `words.py` over the added lines and the commit message `WORDS:
  clean (2 files)`; gitleaks control (two halves + random, never printed) rc 1, moved to `_quarantine/`; `gitleaks dir`
  of the gate clone `--ignore-gitleaks-allow` rc 0; `gitleaks git --log-opts 07afc5fc..e5939b4a` rc 0.
- **Mutants:** the 18 rows of `mutants_n3.json` (sha256 `1103e5d1...`, = STATUS): each OLD occurs exactly once in the
  head's file; `--list` `LIST: 18 mutants, 2 suites, 38 cells`. Each mutant's pre-edit sha256 in `mutants-run.out`
  equals the head's file (8 files), so the run judged the head's bytes. Every `mt-*.log` `Total:` line and FAIL count
  equal the run's verdict lines; `MUTANTS: 18 of 18 MATCH, 18 of 18 undone equal`. Not re-run by the gate (36 heavy
  jobs; the logs are read).
- **Hosted** (`hosted3.py`, gate run, GET only): `HOSTED e5939b4a...: PASS` at `--total 3408 --rules 883 --guard-linux
  30 --guard-windows 31` (run 46267669523, four jobs attempt 1; linux succeeded 3404 skipped 4, windows 3387 / 21; no
  other check run); both Panel test assemblies `passed` on both legs; control `--total 3409`: `FAIL 4`, rc 1. Main
  `07afc5fc`: PASS at 3316 / 863 / 30 / 31, its CodeQL analyses (csharp, python, actions) 0 results.
- **The welcome probe** (`probe/clone/tests/Datasec.Suite.Panel.OneDrive.Tests/GateProbe.cs`, the gate's copy only;
  `probe-build2` 0 warnings 0 errors; `probe-run` `Total: 32, Failed: 0`): every page kind rendered with 412 names (the
  five hostile names of O03, seven edge names: empty, `x`, 200 `"`, 81 `<`, 76 `a` + a pair + 3 `a`, 79 `a` + a lone
  high half, 80 `a` + a pair; and 400 names fuzzed from 53 pieces: the markup characters, controls, CR, NUL, U+0085,
  U+2028, U+FEFF, U+202E, lone and paired surrogates, U+FFFF, `<!--`, `]]>`, `</title>`, `<a href="//e.test">`, `&#60;`,
  `javascript:`...), as the folder name, as each of the four entry kinds and as name + `.pdf`, on browse, root, scan and
  print: 1650 pages. Parsed by the gate's `probe_parse.py` (Python `html.parser`, `convert_charrefs`): **0 pages with a
  finding** - every tag on D9's list, every attribute on D9's list, no `on...` attribute, no self-closing tag, no
  comment, CDATA or second declaration, exactly one script element with `src="/panel/assets/panel.js"` and no data,
  every decoded `href`/`action`/`src` a `/panel/` path with no `..` and no `//`, every `<` of the raw text a tag the
  parser saw, printable ASCII only, no secret word, CSP = D7, `ByteCount` = the file's bytes; **the tag and attribute
  sequence of every page equal to the same kind rendered with `x`** (a name cannot add, remove or change an element or
  attribute); the name present where THE MARKUP puts it, both as the D4 encoding (written again in Python from the
  kit's words) and as the parser's decoded text. Controls: 11 of 11 planted shapes fire (tag, attribute, handler,
  origin, `/panel/../`, second script, comment, raw `<`, non-ASCII, secret word, self-closing) and the benign page 0;
  the hostile names of rows 1 and 2 written raw into a real page add elements (21 and 7 findings, structure differs).
  **Handles:** 309 values (9 edge, 300 fuzzed over letters, `-_./%&`, space, quotes, LF, `!`, `:`) through all 11 places
  that take one (error reference, sign-out key, folder, up, next, entry, scan folder and key, print file, back folder
  and key): 3399 renders, 198 accepted - exactly those matching `[A-Za-z0-9_-]{1,128}` - and 3201 refused, each
  `BadHandle` with the message `The panel page was not rendered: BadHandle` (no value); every accepted page clean.
  **THE MARKUP** (gate's `markup_check.py`, written by hand from the kit's fragments for the name `x`): browse, root,
  scan, print, the launcher and the signed-out page byte-equal, 6 of 6 (control: one changed word differs).
- **The sub-rules no landed cell plants** (`GateProbe2.cs`, the gate's copy only): `probe-build3` 0 warnings 0 errors,
  `probe-run2` `Total: 33, Failed: 0`, its `rules.txt` whole in evidence-runs.txt. Each D9 sub-rule without a planted
  row fires on its shape: Es5 `await`, `yield`, `eval(`, `document.write`, `innerHTML`, a backtick (1 each), `for
  (const x of y)` (2); Secrets `refresh_token`, `id_token`, `client_secret`, `code_verifier`, `Password`, `BEARER`,
  `eyJ` (1 each); Tags `a < b`, a lone `<`, a comment, `<IMG`, an attribute off the list, `<br/>` (1 each); Scripts a
  second upper-case `<SCRIPT>` and a tag with a space before `>` (1 each), the frame's tag alone 0; Origins upper-case
  `HREF` to another host, single quotes, no quotes (1 each). **Silent (0):** `href="/panel/apps<LF>"`,
  `href="/panel/../admin"`, `href="/panel//e.test/x"`, a stylesheet link with `?a=b`, and in Tags a tag text ending
  in a line feed (`<a href="/panel/apps"<LF>>`) and a stray `>` in text. See M1 and I1.

## The code against the kit (THE CODE, THE MARKUP, D4-D13)

Read whole at the head (21 files). Every public type and member is THE CODE's and no other (FolderView's five values
are `internal` properties, the constructors of `RenderedPage` and `PanelRenderException` `internal`: the seat's
choices within the surface). `using` lines only `System...`, `Datasec.Suite.Panel...` and, in the tests, `Xunit`.

- **Every value reaches a page through `Text` or `Handle`:** names only as `Text(Shorten(...))` (BrowsePage:77, :100;
  ScanPage:19; PrintPage:32); every handle through `Handle` before any text (BrowsePage:23-30 for folder, up, next and
  each entry, again at :101; ScanPage:15-16; PrintPage:27-29; SignOutPage:11; ErrorPage:46); every shown string through
  `Text(PanelStrings.Get(...))`. The only other text written is markup literals and `PanelPaths` constants.
- **No `<` the code did not write, no attribute outside D9, no address outside `/panel/`, no second or inline script:**
  by reading (every literal is one of THE MARKUP's fragments; every address is a `PanelPaths` constant plus `?folder=`,
  `?file=`, `?page=` or `&amp;...=` and a checked handle) and by the probe (1650 + 198 pages).
- **The assets** equal THE ASSETS (above). **Strings** only through `PanelStrings` (check 8 and reading: no shown word
  is a literal outside it). **No type holds or renders a token:** no field or property of any type is a credential;
  R07's census is green; the module has no reference that could reach one.
- **PageScan against D9:** (i) Tags: a closed `OpenTag` form (`name` plus ` attr="value"` pairs, lower case), the two
  allow-lists exactly D9's, every `<` starts a tag text (so a `<` in text fires), the doctype allowed only as the first
  line; (ii) Origins: every `href`/`src`/`action` in a tag, any case, any quoting, must be double-quoted and match D9's
  pattern verbatim; (iii) Scripts: `<script` once (any case) and the frame's tag once; (iv) Secrets: D9's eight words,
  any case; (v) ASCII; (vi) Es5 over the script with comments and strings taken out, D9's ten rules and four raw
  words. Each scanner fires on its planted control (R01-R08, O04, O14 green at the head = each control fired).
- **D13:** `IsPrintable` is exactly D13's expression. **D11:** `MaxEntries` 25, `PageBudget` 65536. **D12:** exactly
  three POST forms, each with `name="key"`. **D7:** the CSP one literal, on every page (probe: 1650 of 1650).

## Security reading (adversarial)

- **Markup injection through a name:** none found. The encoder leaves no `<`, `>`, `"`, `'` or `&` unencoded and no
  byte outside printable ASCII; the probe's structure-equality holds for 412 names x 4 pages, among them `</title>`,
  `]]>`, `<!--`, raw CR/LF/NUL, U+2028 and lone surrogates. Element content and double-quoted attributes only (no name
  is written into an attribute at all).
- **Address injection through a handle:** none. A handle is `[A-Za-z0-9_-]{1,128}` by character (no regular
  expression, so no `$` before a final LF: the probe's `a\n` refused); `apps`, `..`, `%2F`, `/`, `.`, `&` refused or
  inert. A refusal renders nothing and its message carries no value.
- **Script:** one external ES5 script, no inline script, no handler attribute; `onsubmit` is set by the script, not
  the markup. **Origins:** none but the server's paths. **Secrets:** no token type, no reference.

## Findings

**Blocker:** none. **Major:** none.

**Minor**
- **M1 (the origin rule is wider than "a `/panel/` path of the server").** D9's frozen pattern, which `PageScan.Origin`
  copies verbatim, admits dot segments (`/panel/../admin` matches; a browser resolves it to `/admin`) and, because .NET's
  `$` also matches before a final line feed, a value ending in LF. Measured by the gate (probe 2): `/panel/apps<LF>`, `/panel/../admin` and `/panel//e.test/x` each 0 findings. The code cannot emit either (constants and
  the handle rule), so no page is affected; the TEST rule is weaker than the README's "every link ... a path of the
  server under `/panel/`". Fix in round 2 (a kit text, D9): segments `[a-z-]+` with a dot only in an asset's file name,
  and `\z` (or a character-by-character test as D5 does).

**Info**
- I1: `PageScan.Tags`' `OpenTag` also ends in `$`, so a tag text ending in a line feed passes (probe 2), and a stray
  `>` in text is not refused (D9 names only `<`). Neither can be written by the code (no frame literal holds one; `Text`
  encodes `>`). The sub-rules above that no landed row plants (five Es5 words, five secret words) fire when planted;
  round 2 may add rows for them.
- I2: `PrintPage.Render` refuses `NotPrintable` before it checks the handles (PrintPage:22 then :27-29), so a non-PDF with
  a bad handle reports `NotPrintable`; the kit froze no order. Nothing is rendered either way.
- I3: `Text` writes U+FFFE and U+FFFF as `&#65534;` / `&#65535;` (noncharacters); a reference to one is an HTML parse
  error that browsers still render (RELAYED: the HTML standard's numeric character reference rules; Python's own
  parser drops them). Harmless; round 2 may map them to `&#65533;`.
- I4: the probe's hostile rows 3 to 5 of O03 (`' onmouseover='x`, `&lt;b&gt;`, `javascript:alert(1)`) are inert even
  unencoded in element content; O03 catches them only through its `Text(name)` presence assert (so `mNameRaw` reds 4
  of 5 rows). A round-2 row with a name in an attribute would need a page that writes one; none does.
- I5: the seat's README re-wrap after check 12 failed (STATUS DEVIATIONS 2) is sound: `README.md` is no compile item
  (the project files are unchanged and name no item; the build output cannot change), the kit's "Steps 3 to 6 again"
  names checks 7 to 10, and every text gate ran again on the final bytes (Step 6, `repo_rules.py`, the neutral scan,
  then the hosted run of this head). The gate's own checks, words and gitleaks over the final head agree.
- I6: the seat's `cd` before a `shasum` in Step 1 (STATUS DEVIATIONS 1) was a read; its logs show no write from it.
  A process note only.
- I7: the two OUTSIDE THE FRAME corrections of the kit are right. The five-not-ready launcher is the larger page
  (OneDrive's not-ready line is longer than its link line; the seat's WEIGHT 748 vs the five-available 725, which the
  gate's probe rendered at 725 and THE MARKUP reproduces byte for byte), and R09 takes it as the worst case. An 80-unit
  name with a high half at index 79 keeps a LONE half (Shorten does not cut at 80), written `&#65533;` (probe edge
  name 6: parsed clean, U+FFFD where the half was).
- I8: two mutants red more than their frozen "at least" cells, both inherent to the property: `mAmpRaw` (a bare `&`
  also fails the origin rule in O03 and O13), `mPrintDocx` (O01's `b.docx` then gets a print link). Every other row
  breaks exactly its line's property; each NEW is a non-constant expression, so no warning masks a build.
- I9: the CSP is carried, not sent: until N7 sets the header the encoding and the allow-lists are the only controls
  (as D7 says). No `<meta http-equiv>`.
- I10: two entries with one handle render twice, and the same form key may sit on two pages: the host's to scope (the
  seat's OUTSIDE THE FRAME lines; FOR-RECORDS N7 list).

## Not run by the gate

The mutants' 36 heavy jobs (the seat's logs read instead), the whole-solution test and the publishes (the hosted run is
read). The pull request's run, its merge ref and CodeQL (landing.txt steps 2-3). Any device, panel browser, tenant or
Microsoft host: how the M577's WebKit draws the pages, runs the script and treats the CSP stays UNMEASURED.
