# B3034 OXPd_2 lane sweep (read only; replaces B3010)

## BLUF
226 items are open. 20 have closed since B3010 and 4 are new (497 to 500). PRs 292 and 293 have landed, so the BLOCKED-IN-FLIGHT class from B3010 has gone. Commission these five lanes first, in parallel, with only one heavy:
1. **PH**, phone sign-in (HEAVY). It carries Kam's ruling of today, "Grey out Cancel once a number is tapped" (item 466).
2. **PA**, Panel app pages (light).
3. **A2**, Agents follow-ups (light).
4. **F**, build and CI python (no slot).
5. **R**, records (no slot). It writes the CLARIFICATIONS entry for the Cancel ruling.

After PH lands, the heavy lanes run one at a time: S (with 499 and the UP pick page), then I, H, C, E.

## Main and how it was read
- main = `bb19c12c819a55b1ef045375f0ac84c43f59e1eb` "Panel: the rail marks an app switched off for the session and links it no longer (#298)", committed 2026-12-10T21:53:55Z.
  - Read at 09:10:00 AEDT and again at 09:13:17 AEDT on Fri 11 Dec 2026.
  - HOW: `gh api -X GET repos/datasecau/OXPd_2/commits/main`, with the project's GH_CONFIG_DIR.
- Open PRs: 0 (HOW: `gh api -X GET pulls?state=open`, length 0, read at 09:13).
- Merged since 12-10 (HOW: closed pulls, `merged_at` >= 2026-12-10): 286, 287, 288, 289, 290, 291, 292, 293, 294, 295, 296, 297, 298.
- **The local clone is stale.** `2_Project_Files` is on branch `b1764/wp03-ci-skeleton` at 6e2629bc and its origin/main is 244ec064. `git cat-file -t bb19c12c` answered "fatal: could not get object info". So every source read in this sweep went through `gh api` at bb19c12c (the tree was read with `git/trees/bb19c12c?recursive=1`: 1479 entries, truncated false). Each lane needs its own fresh clone.
- BACKLOG: `<OXPd_2>/BACKLOG.md` is at the project root and is not in the repo. Its mtime is 11 Dec 08:58, which is after R456's write.
  - Counted with `/usr/bin/grep -i -E '^[0-9]+\. - \[ \]'`: **226 open**, 274 ticked, 500 numbered. Control: 226 + 274 = 500.
- CLARIFICATIONS.md: sha256 starts `45fd536852ae9667` (R456's value, unchanged). The newest entry is C-388.
  - "grey out cancel" was counted with `/usr/bin/grep -i -c`: **0**. Positive control: 'C-388' gave 1.
  - FOUND: Kam's Cancel ruling is not yet recorded in CLARIFICATIONS. It is owed to lane R.
- Item paths: every backticked repo path in the Where line of all 226 open items exists in the bb19c12c tree once the `:line` suffix is stripped.
  - HOW: a python check against `tree.txt`, then a re-check with grep.
  - Positive control: `src/Datasec.Suite.Server/README.md` gave 1.
  - Limit: line numbers were not re-checked, only the files.

## Delta since B3010 (FOUND: comm of the B3010 item set against the open set now)
- **Closed (20):** 202, 203, 205 (X442/PR 293); 433, 437, 438, 464 (PR 292); 364 (PR 297); 488 (PR 298); 489, 470 (lane P, PR 296); 461, 490 to 495 (lane A, PR 295); 459, 476 (lane G).
- **New (4):** 497 (PB11 summary), 498 (release guard ZIP time cap), 499 (refused certificate disposal cell), 500 (F11 summary).
- **B3010 was wrong on two items:**
  - **456 and 483 are not done.** The 12-11 records Notes say "its close is not met at source": no cell reads the parse, and the Security README still lacks the Envelope sentence. They are STARTABLE again, in lane A2.
  - **485 is DONE-BUT-OPEN.** The markup is met by PR 296 (StatePage.cs line 109, cell Y14). The render at each size is UNMEASURED (it needs the device or a browser run).
- **Lane F closed nothing** (PR 294 closed none of 14, 17, 20, 21, 27, 50, 130, 234, 274). All 9 are still open.

## Next lanes (disjoint by path; each from its own clone of bb19c12c)
Column key:
- "Heavy" means a Server.Tests or whole-solution run, which takes the one heavy slot (heavy.py).
- "Needs Kam?": **No** for every lane below. The written rules are:
  - C-386, the end of his approval: "Please go ahead with the build. Build as much of the apps, site and functionality as you can".
  - C-388: "keep going with the OXPd build as many agents as possible".
  - The standing rule in the pickup, line 14.
  - The OXPd_2 CLAUDE.md "Not covered by the word to build" list (HP, spend, Azure outside oxpd2-dev-rg, production, visibility). No lane below touches any of them.

| Lane | Items (title lines quoted; full lines in BACKLOG) | Owned paths | Heavy | Disjoint from | Needs Kam? |
|---|---|---|---|---|---|
| **PH** Phone sign-in, Cancel ruling first | **466** "Phone sign-in number match: a Cancel tapped while the matched number redeems the code can leave a signed-in panel session behind the sign-in prompt, or an aborted redeem spends the code with no session". Ruling card `datasec-oxpd-cancel-during-redeem-1210` = a, "Grey out Cancel once a number is tapped".<br>463 "Phone sign-in pick: the printer's pick reads the link's state and then picks in two acquisitions of the link's lock" (the code is met by PR 292; the cell is owed and needs a seam).<br>434 "The phone entry's look at a link reads its state and ends it in two separate steps".<br>496 "Phone sign-in: an expired phone link keeps its pending Entra sign-in, so the phone table can hold 32 started Microsoft sign-ins, not 16".<br>465 "Panel hub README: … no cell covers the 503 answers of `OpenAsync` after a matched pick" (the README half is met by PR 296; the cells are owed).<br>469 "Test browser model: `BrowserDisabled` reads a quoted value holding the word disabled …".<br>471 "Doc lines over 120 characters in the phone sign-in's files".<br>439 "Server README: the cross-site POST gap of the phone link's Sign in is not named in the Limits".<br>500 "Panel tests: the summary of cell F11 says a page links every app again …".<br>497 "Panel fit cell: PB11's summary says PB12 pins the stylesheet free of 'longhands and bounds on them' …" | src/Datasec.Suite.Server/Oxpd1/{PanelPhoneSignIn,PhoneLink,PhoneLinkRoutes}.cs; src/Datasec.Suite.Server/README.md; src/Datasec.Suite.Panel/{PanelAssets.cs,PanelStyle.cs,README.md}; src/Datasec.Suite.Panel/Hub/**; tests/Datasec.Suite.Panel.Hub.Tests/**; tests/Datasec.Suite.Panel.Tests/{ShellFrameTests.cs,PlaybookStyleTests.cs}; tests/Datasec.Suite.Server.Tests/{PanelPhone*,PhoneLink*}.cs | **YES** (Server.Tests) | PA, A2, F, R, X454 | No. 466 is ruled by Kam (pickup line 81); the rest are follow-ups under C-386/C-388 |
| **PA** Panel app pages | 238 "The landing of pull request 98 (the panel's Teams pages …): the name-shortening step pinned only on the scan page …"; 239 (SharePoint pages, same class); 242 (Mailflow pages, same class); 244 "cells for the name cut at thirteen places …"; 249 "cells for the display-name cut at the four places the OneDrive pages show a name …"; 222 "The landing of pull request 86 (the panel pages' first slice …)" (the record points only; the device half stays with the printer test); 324 "Panel common option pages (after pull request 180): three duties of the host …" (README/text half only) | src/Datasec.Suite.Panel/Apps/{Teams,SharePoint,Mailflow,OneDrive,Common}/**; src/Datasec.Suite.Panel/States/StateAction.cs; tests/Datasec.Suite.Panel.{Teams,SharePoint,Mailflow,OneDrive}.Tests/** | No (Panel projects; heavy only for a closing whole-solution test, if the kit asks for one) | PH (it does not own PanelAssets/PanelStyle/Hub/Panel README/the two Panel.Tests files), A2, F, R | No (C-386) |
| **A2** Agents follow-ups | 456 "Action route cells: no cell pins that the signature is verified before the body is parsed"; 483 "Security README: lines 40 to 43 name only the Body's nodes, while since pull request 287 the code also refuses `xmlns` in an Envelope or Body attribute value"; 270 "OXPd 1.x client (after pull request 124): the Agents folder's request readers do not apply the envelope-level text check …"; 196 "The landing of pull request 76 (the OXPd 1.x callback credential's first slice …)" | src/Datasec.Suite.Adapters.Oxpd1.Agents/**; tests/Datasec.Suite.Adapters.Oxpd1.Agents.Tests/**; src/Datasec.Suite.Adapters.Oxpd1/README.md (270's sentence only) | No (Agents projects) | PH, PA, F, R | No. C-376 allows cells and comments; no route wiring before the floor (Fri 18) |
| **F** Build and CI python | 14 "The release guard has no release mode"; 17 "The R5 hash half cannot run on a runner"; 20 "No script in the repository scans a squash message …"; 21 "The second scan's own checks, its planted count and its speed"; 27 "The published folders hold `.pdb` files and a `web.config`; `actions/setup-dotnet` is pinned to an older release"; 130 "The landing of pull request 49 (the release guard's certificate forms …)"; 234 "The landing of pull request 95 (the hosted linux test step bounded at 480 seconds …)"; 274 "Release guard and the OXPd 1.x edition (after pull request 127) …"; **498** "Release guard: the time per file is linear and not capped across a ZIP's members …" | build/{release_guard,repo_rules,squash_scan}.py; build/tests/**; .github/workflows/ci.yml | No (python; hosted CI after push) | all | No. The 1.9 release gate is in the build scope (C-386) |
| **R** Records | Kam's 4 cards of 09:06 to 09:07 that are OXPd's: the Cancel ruling (a new C-entry, verbatim) and the printer-test time card. Notes: 485 (DONE-BUT-OPEN: markup met, render UNMEASURED); 50 (the runbook line, `SETUP_RUNBOOK.md` line 75 at the project root, not in the repo: `/usr/bin/grep -c -x 'SETUP_RUNBOOK.md'` on the tree gave 0, control `README.md` 45). Then B3010's R list: 33, 34, 35, 36, 37, 39, 40, 41, 42, 43, 44, 46, 49, 56, 57, 67, 73, 76, 78, 86, 91, 97, 104, 123, 162, 165, 167, 174, 220, 233, 236 (all still open) | `<OXPd_2>/BACKLOG.md`, `<OXPd_2>/1_Project_Definition/CLARIFICATIONS.md`, `<OXPd_2>/SETUP_RUNBOOK.md`, Briefs STATUS (the only writer of these) | No | all | No (records of rulings given) |
| S (next heavy, after PH) | 403, 415, 261, 266 (point 3 met by N24; point 1 is device), 256, 252, 246, 200, 173, 314, 367, **499** "Server composition: no cell pins that a certificate refused at build is disposed …" (a seam may be owed, UNMEASURED), plus the UP pick page: 303, 472 "Universal Print pick page: a row's Print button carries its job as a named submit button …", 400 | src/Datasec.Suite.Server/{Panel,Composition}/**; src/Datasec.Suite.Panel/Apps/UniversalPrint/**; UniversalPrint/Release/JobMap.cs; tests/Datasec.Suite.Server.Tests (not PanelPhone*/PhoneLink*) | YES | PA, A2, F, R; **not PH** (Server.Tests slot) | No |
| I (heavy) | 85, 105, 125, 128, 139, 144, 147, 151, 154, 155, 158, 160, 172, 176, 183, 187, 194, 209, 217, 225, 243, 245, 251, 260 (all open; the device halves of 125, 144, 147, 172, 209 and 217 are excluded) | src/Datasec.Suite.Adapters.Oxpd1 (not README.md while A2 runs), src/Datasec.Suite.Lab, their tests | YES | light lanes only | No |
| H (heavy) | 171, 178, 180, 184, 189, 212, 213, 215, 227, 257, 264, 275, 277, 295, 302 + the X442 leftovers, now unblocked by PR 293: 72, 132, 169, 191, 193 | src/Datasec.Suite.{Mailflow,Teams,SharePoint,OneDrive,Identity,Identity.Entra,AdminApi/UniversalPrint} and their tests | YES | light lanes only | No |
| C (heavy) | 425, 429, 310, 432, 229, 250, 259 | src/Datasec.Suite.Server/Oxpd1/*Verb.cs; src/Datasec.Suite.Onboarding; tests Onboarding/Lab Print | YES (432 text only: no) | light lanes only | No |
| E (heavy, run alone, last) | 267, 289, 292, 247, 307, 326, 164, 248, 237, 228 (436 moved to HELD) | tests/Datasec.Suite.{Lab,Server}.Tests non-Phone | YES, load-sensitive | light lanes only | No |
| G (docs) | 374 "Mailflow README (seen at pull request 205, C-314): its Limits sentence … goes stale the day a caller wires it" | src/Datasec.Suite.Mailflow/README.md | No | all but H | No (ride with H) |

Lane PH facts (FOUND at bb19c12c by `gh api contents`):
- `PanelAssets.Script` disables the sent form's buttons and, for a `ps-pick` form, every `ps-num` button. **The Cancel button is not included.** It is `<button class="btn ps-sec">` in its own form (`Hub/PhoneSignInPage.cs` line 288).
- `PanelStyle.cs` has only two `[disabled]` rules, `.ps-num[disabled]` (line 320) and `.ph .ph-btn[disabled]` (line 393), with no rule for `.ps-sec`. So the "greyed" look needs its own style rule. Whether the M577 browser greys it by default is UNMEASURED.
- A script change moves the sha256 pin and byte count in `ShellFrameTests.cs` (lines 17 and 196, cited by item 468). That is why PH owns that file and takes 500 along.
- The server half of 466, the abort catch around the redeem (`PanelPhoneSignIn.cs`; fix shape from `UniversalPrintRoutes.cs` line 97), is what closes the item beyond the ruling.
- **OWED to Kam: `decision_queue.sh --delivered` only after PH lands.**

## HELD (with reasons and the rule)
- **OXPd2-only (scope ruling 12-09 15:36:51, "Lets focus on 1.8 and 1.9"; pickup line 13):** 159, 435, **436** (a Beta 11 contracts cell and Beta 11 clients; moved from B3010's lane E), 431 (also needs Kam's reading).
- **HP-facing or HP file:** 1, 2, 103 (the HP question was dropped by the same 12-09 ruling: "no HP question").
- **C-375, card tap only the 1.9 way:** 207, 255, 258, 265.
- **Coordinator's ruling, the UP tile stays off until a job source is wired:** 486. The 12-11 Note on 486 says "The tile stays off by the coordinator's ruling (a Note, not a tick)". Its cause is FOUND at `LauncherPage.cs` lines 54 and 150 (per the Note). It unblocks with 392, which is Kam's: the UP release store design.
- **The printer test window this morning (X454, the forwarder only; no repo paths, by its kit line 40):** 484, 487, and the render half of 485.
- **NEEDS-DEVICE (27, all still open, carried from B3010):** 5, 6, 8, 30, 32, 115, 166, 219, 223, 230, 231, 232, 235, 240, 241, 284, 316, 323, 335, 356, 358, 406, 430, 475, 482, 484, 487.
- **NEEDS-RULING (45, all still open; none answered since C-388, the newest entry):** 10, 12, 13, 15, 16, 18, 24, 25, 26, 28, 29, 31, 38, 226, 283, 352, 357, 359, 360, 382, 383, 384, 389, 390, 392, 420, 421, 422, 423, 427, 431, 440 to 450, 467, 473, 474.
  - 467 (a tap-guard design) and 473 (the pick behaviour) sit next to PH's files, but they stay Kam's. PH must not change them.
- **Tuesday's pick (no written rule FOUND; precedent: items 10 and 12 put a new dependency to Tuesday):**
  - **468**: running the panel's JavaScript in CI needs a JS-engine test package.
  - **462**: the value half. The rest is "half-met" by PR 292. The open choice is a constant of 210 s from the lab read, or the device's own timeout read from a page. Default: fold it into PH as a constant with its source once Tuesday says yes.
- **After PH (shares PanelStyle.cs and PanelAssets.cs):** 280.
- **HPSM-POC: not swept** (the hold runs to 2027-01-15, pickup line 81).

## Commission FIRST, in parallel (one heavy)
1. **PH**, heavy. It holds Kam's ruling of today and the phone sign-in's open points, which are now unblocked by PR 292. Order inside the kit: 466 (Cancel disabled and greyed once a number is sent, then the redeem's cancellation caught, with a cell for each), then 469, 463, 434, 496, 465, 439, 471, 500, 497.
2. **PA**, light. App page cells for the Christmas apps (C-386).
3. **A2**, light. 456 and 483 were wrongly marked done in B3010.
4. **F**, no slot. 498 is new, and the release gate comes before a 1.9 build.
5. **R**, no slot. The CLARIFICATIONS entry for the Cancel ruling, so that PH's gate can cite it.

Next in the heavy slot after PH: **S**, which includes 499 and the UP pick page.

SWEEP B3034: DONE
