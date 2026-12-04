# G1 GATE B2584 on X240 (B2581A), round 1 of 2: Universal Print settings and registration-required pages

Reviewer: read-only G1 gate, Opus 5.5. First `date` 16:47:31 AEDT 2026-12-04; last before writing 16:49:45 AEDT.
Head `0eefce7007699cf6af7b2698437e00d3ae70dfd1` on `b2581a/x240-up-settings-registration`, one parent
`a1c8eadc0483b162a71b898f8ccd27cb75885bd4`.

## Origin main
`gh api -X GET commits/main` at 16:47:48: `a1c8eadc0483b162a71b898f8ccd27cb75885bd4` (committed 04:19:50Z). **main has NOT
moved off a1c8eadc.** `compare a1c8eadc...0eefce70`: ahead 1, behind 0, 9 files. Open pull requests: 0.
`matching-refs/heads/b2581a`: one ref, the lane's branch at 0eefce70. Actions runs for the head: one, 47275304856 `ci`
push attempt 1 `completed success`; check-runs linux, windows, rules, secret-scan all `completed success`.

## Answers to the ask

1. **Policy-set setting offered for change? No.** `AutoReleasePage.cs:23` `string change = view.SetByPolicy ?
   string.Empty : ...` draws no link when the policy sets it; the profile only gates the impact line (`:21`), never the
   change, so Compact / Standard / Large behave the same. No form is written on the settings page. The confirmation
   throws `ArgumentException` (param `view`) when `view.SetByPolicy` (`AutoReleaseConfirmPage.cs:22-25`). Pinned by
   U24/U25 rows (T,T),(F,T), U26 (`<form` 0 at every profile), U29 (no `/panel/universalprint/auto-release` substring,
   which also covers `-save`, and no form, at every profile; the throw and its ParamName), and by
   `mChangeShownWhenSet` and `mConfirmPolicyAllowed`, both MATCH.
2. **Confirmation posts the value NOT held, key checked first? Yes.** Order in `AutoReleaseConfirmPage.cs:19-27`: null
   view, profile (`BodyClass`), `PanelHtml.Handle(key)` (`:21`), policy refusal (`:22`), then `turnOn = !view.On`
   (`:27`) and only then any markup. Field `auto` is `on` when turnOn. U27 pins both rows' whole content, U28 one POST
   form, 2 hidden fields, submit inside the form, no change link; U30 four bad keys -> `BadHandle`; U33 profile read
   before key (`"a b"` + bad profile -> `profile`). Every change is a confirmed POST: the only form in the three pages
   is the confirmation's; the settings change is an `<a>` to `/auto-release` (GET page that renders the confirmation);
   Back to your jobs, Cancel and Exit app are links.
3. **U4 able to register anything? No.** `RegistrationRequiredPage.cs` writes no form, button or input; its content
   holds no link; the footer's one link is `PanelPaths.Apps` (`:28`). U32 pins the whole href set to
   `/panel/apps`, `/panel/assets/panel.css`, `/panel/sign-out` at every profile and status, with `<form`, `<button`,
   `<input` 0, and a planted register link fires (4 values).
4. **Paths and labels.** `UniversalPrintPaths.cs` adds `/panel/universalprint/settings`, `/auto-release`,
   `/auto-release-save`, all lower-case under the folder prefix; U35 runs each through `StateRules.Href`, counts 6
   distinct constants, control `/panel/universalprint/Auto` throws. Labels: "Turn auto release off/on" -> the
   confirmation; "Back to your jobs" -> `UniversalPrintPaths.Held` (the pick page); "Cancel" -> `Settings`; "Exit app"
   -> `PanelPaths.Apps`; the form posts to `AutoReleaseSave`. Each matches its label. Classes written: `pad`, `card`,
   `sect`, `tx`, `mt`, `btn`, `btn-p`, `tag`, `tag-w`, `stp-n`: each has a `.<class>` rule in `PanelStyle.cs` at head
   (my `grep -c -E` counts 3,3,2,2,2,7,3,1,1,2; control `zzqq` 0). U34 runs the landed `Undefined` over 48 pages, 0,
   with the `zzq` control firing.
5. **D9 and the census.** `git diff -U1 a1c8eadc 0eefce70 -- T/UniversalPrintPageTests.cs`: 4 hunks at `:330`, `:335`,
   `:349`, `:371` (numstat 5/4; the 13-name array split into 2 lines, max line in file 159). Nothing else in the file
   moves. New public surface: `AutoReleaseView` (public ctor; `On`, `SetByPolicy` are `internal`, `UniversalPrintViews.cs`
   `:117`, `:120`), enum `RegistrationStatus`, three static page classes; no public property is added, so R07
   (`PageRuleTests.cs:113-117`, public instance/static properties of exported types) sees nothing new; Panel.Tests 167
   green in the seat's run and on the hosted run.
6. **Mutants real and red-first? Yes.** `mutants_x240.json` rows equal the kit's table token for token (name, file, OLD,
   NEW, expected). At head each OLD counts 1 and each NEW 0 in its file (my `git show` count). Each NEW changes product
   behaviour (profile gate, impact choice, policy gate, link targets, policy refusal, posted value, field value, key
   check, cancel target, pending text, status default arm, tag, exit target). `s5-mutants.out`: 14 `MUTANT ... MATCH |
   undone equal True` lines and `MUTANTS: 14 of 14 MATCH, 14 of 14 undone equal`; each `mt-<name>.log` ends `Total:
   65` with `Failed` 2,1,2,4,5,4,1,2,5,4,1,5,1,2 matching the STATUS rows. Compile pass: 14 built, 14 undone equal
   True, `COMPILE PASS: all built and undone`. Red proof (a): `s4-redproof.log` holds only `error CS0103` (40 lines =
   20 unique x 2), naming the three moved page types. New cells are red-first by (a) and by the 14 mutants.
7. **Texts.** The 23 appended keys and texts equal the kit's D2 list in order and in text (Python compare over head's
   `UniversalPrintStrings.cs`: 23 pairs, equal True); the landed 27 arms are unchanged; enum holds 50 keys; every new
   text is printable ASCII with none of `< > & " '`; no internal name (Microsoft, Azure, tenant, OXPd, token, secret,
   password, preview, override: 0 hits; control `Microsoft tenant` fires). Misleading sentences: see Info I-2 and I-3.
8. **The commit.** One commit, parent a1c8eadc; `diff --name-status --no-renames`: exactly the 9 paths (4 A, 5 M), all
   under `A/` or `T/`. Author and committer `kamil.kreiser@datasec.com.au`, equal to `<repo>`'s `user.email` and the
   clone's. Subject `OXPd panel: Universal Print settings page with the auto release setting, its confirmation form and
   the registration required page (rendering only)`; body the Co-Authored-By line only; 0 non-ASCII bytes; no
   B-number, seat id, `Tuesday`, `seat`, `brief`, `card`, `ruling` or Jira key (regex count 0). All nine files: 0
   non-ASCII bytes, 0 CR, end in LF. Secrets: hosted secret-scan success; the seat's gitleaks `no leaks found` with a
   firing planted control (RELAYED from STATUS).
9. **The `"""` line (ANSWER-1).** `UniversalPrintSettingsPageTests.cs:21` `new(@"\sclass=""([^""]*)""", ...)` is
   byte-equal to BASE `UniversalPrintPageTests.cs:21` (`cmp` of lines 20-22 equal). Inside `@"..."`, `""` is an
   escaped quote; the final `"""` is one escaped quote then the verbatim close. **Confirmed: a verbatim-string close,
   not a raw literal.** It is the only `"""` in either file. The copied helpers `Inner`, `Undefined`, `Count` are
   byte-equal in their bodies to BASE `:432-450`, `:468-505` (diff: one blank line where BASE has `Classes` between).

## Findings

- **I-1 Info** `src/Datasec.Suite.Panel/Apps/UniversalPrint/AutoReleaseConfirmPage.cs:21-27`: the policy refusal and the
  form-key check are render-side only; nothing posts yet (no route). The later host lane must re-read the policy and
  check the form key on `POST /panel/universalprint/auto-release-save`, and take the current value from its own store
  when rendering the confirmation (never from the request). Disposition: carried to the host lane (OUTSIDE THE FRAME
  (ii)); no change here.
- **I-2 Info** `src/Datasec.Suite.Panel/Apps/UniversalPrint/UniversalPrintStrings.cs:195`: "On: your waiting jobs print
  when you sign in, without asking." describes behaviour the landed product does not yet have (the landed pull dialog
  `PullPromptPage.cs:21` always asks). Not reachable today (no route). Disposition: the host lane that serves the
  settings page must make it true first (OUTSIDE THE FRAME (vi)).
- **I-3 Info** `src/Datasec.Suite.Panel/Apps/UniversalPrint/UniversalPrintStrings.cs:210`, `:213`: the status lines
  say administrators register (or finish) printers "in the server admin console". At this tree registration is a
  library (`src/Datasec.Suite.AdminApi/UniversalPrint/PrintRegistrationClient.cs`, referenced only inside AdminApi by
  `git grep -l`); I found no console page for it (UNMEASURED beyond that grep). The not-registered line is the approved
  screen's own wording; the pending line is the kit's. Disposition: keep; confirm the console flow exists before the
  host draws U4.
- **I-4 Info** `tests/.../UniversalPrintSettingsPageTests.cs:23`: `HrefValue` was rewritten after the mutant run; no
  mutant was re-run. Its only reader, U32, is no mutant's expected cell; the lane exe re-ran 65/0 and the hosted run is
  on the final commit. Disposition: accepted as recorded under DEVIATIONS.
- **I-5 Info** `mExitToSignOut` also reds U23 (sign-out counted twice): inside the suite's cells, MATCH by the tool's
  rule; not a defect.

Count: Blocker 0, Major 0, Minor 0, Info 5.

## FOUND / TESTED / HOW

- **FOUND:** the change does what the kit's D1-D9 freeze; the policy binds on every profile; the only form is the
  confirmation's POST, with the key checked before markup and the value not held; U4 holds no register affordance;
  the 14 mutants are real and matched; the commit is clean. Five Info items, all for the later host lane or record.
- **TESTED (by reading and by read-only commands):** origin main and the branch ref, compare, actions runs and
  check-runs (`gh api -X GET` under OXPd's `GH_CONFIG_DIR`, dir confirmed by `ls`); `git diff`, `git show`, `git log`,
  `git grep` over the lane clone (`--no-optional-locks`); the 9 files whole at head; the kit, STATUS and ANSWER-1
  whole; the mutant json, `s5-mutants.out`, all 14 `mt-*.log` (FAIL and Total counts), `s4-compile-pass.txt`,
  `s4-redproof.log`, the four hosted job logs (totals 4814 x2 on linux and windows, `RULES: clean (1103 files)`,
  CELL-WATCH 0) and `s8-hosted3.out` (`HOSTED 0eefce70...: PASS`); Python compares for D2, ASCII, headings, line
  lengths, message words; `grep -c` of each written class in `PanelStyle.cs` with a negative control.
- **NOT TESTED:** no build, test or mutant run of my own (none needed: every question settled by reading and the
  seat's logs); CodeQL (runs on the pull request, none open); any host route, device, browser or fit on a real panel;
  whether a server admin console page for registration exists beyond the grep in I-3.
- **HOW:** read-only; writes only in this folder and a scratch copy of two test files under the session scratchpad.

GATE B2584-X240: GO WITH FINDINGS
