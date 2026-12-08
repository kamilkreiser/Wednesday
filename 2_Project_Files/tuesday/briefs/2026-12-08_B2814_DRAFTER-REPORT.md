STARTABLE: YES, NOW: kit `2026-12-08_B2814_SEAT-X354_oxpd2-phone-link-screens.md` (lane L2, the screens of the phone sign-in by link). It needs nothing from X352: the pages take the name and location as plain strings, so it does not depend on X352's `PanelDevices.cs`. It shares no path with X352 (control FIRED). It LANDS only after the product owner approves the screens.

# B2814 drafter report (Tuesday s482, Tue 2026-12-08; drafter's clocks by `date`: 18:05:00 first, 18:17:33 last)

## BLUF
- Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-08_B2814_SEAT-X354_oxpd2-phone-link-screens.md`, 10199 bytes (`wc -c`). Its sidecar `.measured` reads "11 claims, 11 measured, 0 not measured" (`stamp_check.py`, rc 0).
- **Lane choice: L2, not L3.** This goes against the commission file's name ("ROW3-SERVER"). The commission says "the next lane in its order that can run BESIDE live seat X352". In design note section 6, the order is L1, then L2, then L3. L3 waits for L2 ("it draws L2's pages") and also needs X352's display name. X350 has landed (PR 240 = main 09642cbb), so L3 no longer shares paths with X350. Even so, L3 could only start after BOTH X352 and an L2 have landed. So L2 is the only lane that can run beside X352 now.
- What L2 builds: pure renderers in `src/Datasec.Suite.Panel/Hub/`, with no route. The frozen files are in `fleet/state/s482/d2814/after/` (8 files) and the tools in `.../d2814/kit-tools/` (8 files). The sha256 of all 16 is in `.../d2814/tools_sha256.txt` (copied to S6 below).

## Lane and owned paths (8; `owned_x354.txt`)
A `src/Datasec.Suite.Panel/Hub/PhoneLinkPage.cs`; M `Hub/PhoneSignInPage.cs`, `Hub/HubStrings.cs`, `Hub/HubPaths.cs`, `Hub/README.md`; M `tests/Datasec.Suite.Panel.Hub.Tests/PhoneSignInPageTests.cs`, `HubPageTests.cs`; A `PhoneLinkPageTests.cs`.
- `HubPageTests.cs` is added to the design's owned list because two cells there pin counts this lane changes: H16 keys 50 -> 65 and H17's exported types 11 -> 16. I checked other places with GitHub code search: the only other `GetExportedTypes` reader of the Panel assembly is `Panel.Tests/PageRuleTests.cs:152`, and it checks property names only. The new property names are ExpiresAt, CodeFallback, Least and Most; none carries token, secret, password or credential.
- Cells: +11 (P06 has three rows; P07, P08, P09; L01-L05). Hub Total = BASE + 11. Hosted is PREDICTED at 5813 + 11 = 5824. Rules are PREDICTED at 1167 + 2 = 1169.
- Mutants: 6 (`--list`: `LIST: 6 mutants, 1 suites, 5 cells`, rc 0). Each OLD text occurs once in its AFTER file (checked by program).

## Partition (firing control)
`d2814/disjoint2814.py` printed: "X354 rows 8 | X352 rows 2", "shared: none", "CONTROL (PanelDevices.cs planted): FIRED".
- X352 status (read between 18:16:17 and 18:17:33): step 3 done 18:12:11, step 4 (mutants) running. No `b2811` branch by GET.
- X353 (B2813) is an M577 window with no code.

## Security answer
- **New routes: none.** Nobody can call this lane's code with values they choose. The pages get values only from the host: the name and location come from its device table and are encoded (`PanelHtml.Text`, cell L03); the authorize origin comes from its settings, https only, with no user part (L02); the numbers come from its own draw (10-99, distinct, P08).
- **The printer's QR is drawn only for the host's own name and a `/p/` + 22-character base64url link** (P07: 14 lookalike, scheme, port, user, path, length, character, query and fragment cases are refused).
- **Token custody:** this lane touches no token, code or grant. Ruling `datasec-oxpd-token-custody-1204` = c, read by `show` into scratch (id hit 1).
- **CSP catch:** the link page's own policy is `form-action 'self' <authorize origin>`. The other phone pages keep the frame's policy.
- The new routes, their callers and the cookie binding belong to L3.

## Facts re-measured
- Main `09642cbb70b1854c6f9aeaafee9910fe411f7ac9` by GET at 18:05: PR 240, 0 open PRs, 7 of 7 check runs success.
- Push-run logs by GET (`--allow-escape-sequences`):
  - Linux and Windows: `total: 5813`; skipped 4 and 21; `GUARD: clean (48 files)` and `(49 files)`.
  - Rules job: `RULES: clean (1167 files)`; `Ran 162 tests`.
  - The tree has 1167 blobs, not truncated.
- 25 + 6 BASE blobs were fetched by `contents?ref=`, and every `git hash-object` equals its tree sha.
- dotnet 10.0.404. `heavy-slots` = `2\n`.
- `x354` appears in 0 OXPd Briefs names (control `x352`: 2).

## Chain inputs (rule 4)
| Step | Inputs | Made by |
|---|---|---|
| 1 | `<src>` (8 files), clone | drafter / Step 1 |
| 2 | 3 `HT` AFTER files, clone at BASE | drafter / Step 1 |
| 3 | 5 `HB` AFTER files, Step 2's tests, mutants json | drafter / Step 2 |
| 4 | Step 3's tree, json in scratch | Step 3 |
| 5-7 | Step 3's tree, `commit-message-x354.txt` | Step 3 / drafter |

## S6 for Tuesday (sha256)
- kit-tools:
  - clone.py 6dc8394528ea9f94f14a3fe15e738f7ae3e7c6d46b196d07b902750a3b688f62
  - commit-message-x354.txt cf709761a3af1832102bb2ee9df0cf6d0ae4610ff1419237089ed78a4faaa6fa
  - heavy.py df9add82469efad09634dafcb6ae4c57f72999e909fce03799d3c2b121249c28
  - hosted3.py 969fe376db2f8823f29610e3989e5b341fd0bae7df91209d203281f4acae44ce
  - mutants_c3.py 08e43be70cb1e3e83c400c181500df3e44407759872ed6009d4236b8f6f4ec27
  - mutants_x354_frozen.json f852e76211a455f32d18b467d6d1fe167ead4ff81bb52debb41e203f9b54e63a
  - owned_x354.txt afe35293275bf662fa68d08bca92550604f62bd2bdd80b8fc2bc8e4708cff091
  - words.py 1863886bb7e2a421b7cd05ad4d9caec05fda0f996d4c7054a9874866674217ea
- after:
  - HubPageTests.cs 69c57e27394a7004656cc46c6af1ce60ccee1cb642eb799dca42f57e49289c3d
  - HubPaths.cs 1dbbcea7dbf9c8f21e71b32859e650c5c97557eedc110cdea003c472558ca54e
  - HubStrings.cs 41e79c51c9832dce01ba9b6b471e3addc714367e275831d7adecb2c6bfaebd17
  - PhoneLinkPage.cs d62c8d3be683651fcf991f7b37dbee3309d428c547d464fe6f4be9d7c4f78739
  - PhoneLinkPageTests.cs c3f3bd4f1710a8767a11b704e5457f69a748adf832ab2a0b2c91ba264988d9ea
  - PhoneSignInPage.cs 9e11ae323306bb1c96d8b451a428a27ba414e3cd35ff701b081a5aab75b47f53
  - PhoneSignInPageTests.cs f61f33de70b84e936c104d7ec28c60171d3c5b5f7903fef3d046fc2c88014ab2
  - README.md 2ac150074ef596f34071eebb6e8bef6fc2194e7e406cba5a48fffb0d3edc26a5

The five copied tools equal d2811's byte for byte (`cmp`).

S2 pre-ruling suggestion: if main moved ONLY by X352's squash (its 2 files, none of this lane's), it is not a STOP. Use --total = that main's Linux total + 11 and --rules = its rules count + 2.

## D-decisions (the drafter's)
- D1 (Q3): the phone pages use the plain frame with its script taken out. They are not the hub frame, which is sized for panels.
- D2: the link page's form has NO action, so it posts to its own address. This also keeps the link out of the markup, and `PageScan.Origins` allows only `/panel/...` values.
- D3 (Q4): the match form carries no form key, as in the design (Lax binder cookie, one try).
- D4: Cancel on the match page is a POST to a new path `/panel/hub/phone/cancel`, not today's `/panel/hub/cancel` link. A state change is never a GET.
- D5 (Q5): the number uses the existing `sect` class. The mock-up's "very large" needs a stylesheet change, which is out of this lane.

## Questions (defaults)
- **Need Kam:**
  - The screen approval for P1-P3 and M1-M4 (blocks LANDING only).
  - Q1: 3 choices (default a, 1-in-3 blind guess). It was never answered at 14:26.
- **Tuesday's:**
  - Q2: the text says "5 minutes". It must equal L3's link life.
  - Q3, Q4, Q5: (a) each.
  - Stamp S2, S3 (allowed panes: X352, X353), S7.

## What was never run
- No build, compile or test. Not one of the 8 AFTER files or 6 mutant texts was compiled; Step 3 compiles them.
- Prototypes run by program:
  - H16's rules over the 65 texts: distinct, ASCII, no markup character.
  - Each test literal against the strings.
  - ASCII, tab and CR counts of the 8 files (0; the two `ü` were escaped after a first count of 2).
  - `words.py` over 759 added lines: clean; `--control` 13 of 13.
- How .NET `Uri` treats `%41`: UNMEASURED. P07's two cases with it are refused either way, by length.
- No HTTP to any hosted host and no az. GitHub was read by GET only, including code-search GETs.
- One card was read: `show` of the exact id.
- Read-only reads in OXPd: X352 STATUS tail, `CLAUDE.md`, `.tools/heavy-slots`.
- Writes: this report, the kit and its sidecar, and files under `fleet/state/s482/d2814/`.
