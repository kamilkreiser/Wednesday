STARTABLE: Kit A NO (waits for X358 to land) | Kit B YES (after the stamp, not before 21:00 AEDT)

# B2822 drafter report (Tuesday s484, Tue 2026-12-08; drafter clocks by `date`: 19:49:47 first read, 19:58:09 last measure)

## BLUF
- **SCOPE CHANGE (Tuesday's mid-task message, applied):** the product owner wrote at 19:51:22 that the phone screens look dated and the number match is cramped, and asked for a UX/UI redesign (commission B2823, a separate design agent). **Kit A is now F1 only (the QR fits and scans on the 480x272 Compact panel), plus 242's merge of the main that holds X358 and the P09 change that merge owes.** F2 (the phone number's size), F3 (the phone button's label) and ANY look of a phone page or of the number-match page are OUT, moved to the redesign lane. Kit A carries a SCOPE section and a STOP for any change to how a phone page or the match page looks, and its OWNED PATHS hold `PhoneLinkPage.cs`, `PhoneLinkPageTests.cs`, `HubStrings.cs`, `HubPaths.cs` byte-equal to 29b3bcbf. The re-render PDF covers the Compact QR only (4 pages: before and after, fallback off and on).
- Kit B: unchanged by that message.

## Kit A: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-08_B2822A_SEAT-X362_oxpd2-screens-fix-round.md`
- **STARTABLE: NO.** It starts only when X358 has landed: main by GET is still f0daf636 at 19:55:09, and X358's STATUS read `WORKING: Step 4 (mutants) 19:58:17`. The kit REFUSES AT ONCE unless main has moved and holds `WaitLife`. S2 names that main and its hosted total and rules count.
- **Bytes:** 12762, sha256 8be227e5370eaaa7... It is about 2.7 KB over the 10 KB band, because it has a merge step, a render-and-PDF step, 4 mutants, and the stylesheet pins that force the design. Sidecar: 27 claims, 27 measured; `stamp_check.py` rc 0.
- **Read list:** about 64 KB (kit 12762, CLAUDE.md 12166, named ranges 30487 by program, gate headers about 9 KB).
- **Owned paths (11; `fleet/state/s484/d2822/kit-tools-a/owned_x362.txt`):** 242's 8 (2 A, 6 M) plus `src/Datasec.Suite.Panel/PanelStyle.cs`, `PanelAssets.cs` and `src/Datasec.Suite.Panel/README.md`.
- **Design (D1, the drafter's), MEASURED constraints:**
  - The stylesheet is pinned: DesignSystem by sha256 and length, Shell at 2 selectors, Legacy at 5 rules and last (`ShellFrameTests.cs:124-128`, `:170-177`).
  - The page scanner allows the `class` attribute but not `width`/`height`, and CSP forbids `style=`. So the only clean fix is a NEW part, `PanelStyle.SignIn`, between Shell and Legacy (every pin stays green, DERIVED). Every selector in it starts `.p-c ` and names the new class `lqr`, which only the link waiting page's img carries.
  - Pages whose look changes: ONLY the printer's link waiting page at Compact. At Standard and Large no rule names the class; the kit checks them pixel-equal before and after (a difference is a STOP).
- **F1 measured by the drafter:** CoreImage on B2819's Compact PNGs printed `NO QR FOUND` (fallback off and on); Standard decoded the exact link. The content area is 124 px high (DERIVED from `PanelStyle.cs:66`) and the QR is 270 px (`QrScale = 6`).
- **Gate findings folded (one line each):** Info-3 (`HubPageTests.cs:293` says 41 keys; it should say 65) and Info-4 (expected and actual are swapped at `PhoneSignInPageTests.cs:233,304,305`). Not folded: Info-1, 2, 5, 6.
- **Partition** (`fleet/state/s484/d2822/partition2822.py`, rc 0): 0 shared paths with X356, X357 (L3b), O3, O4 and O6 (from SWEEP-1940). It shares 3 paths with X358, which is ORDERED: X358 lands first and the merge brings it in. Control: planting `PhoneLink.cs` printed `SHARED 1`, rc 1, so it FIRED. The redesign lane (B2823) has not been drafted. It will touch the phone and match renderers and probably `PanelStyle.SignIn`, so it must follow this round.
- **Gate tier: G1.** The round adds a stylesheet part and one class; it adds no route, no parameter and no token path.
- **Model:** opus, row C2 (`fleet/specs/model-routing.md:92`).
- **Questions with defaults (all Tuesday's; none needs Kam unless he wants a real-phone check):**
  - Q1, how to bring in main: (a) a merge commit with no force push (squash-landing drops it). Commits of the branch and pushes stay fast-forward.
  - Q2, the Compact QR size: (a) 2 px a module (90 px) beside the steps. Whether a real phone scans it at that size is UNMEASURED; that is Kam's to ask for.
  - Q3: the typed-code page's Microsoft QR on Compact stays out of this round. Whether it clips is UNMEASURED; it is DERIVED likely, at 222 px.
  - Q4: fold Info-3 and Info-4: (a) yes.
- **Tools, S6 (sha256):**
  - clone.py 6dc83945...
  - commit-message-x362.txt 582fb39002ec9b8ebeabbfec75cea0be1d0c50395221b1dfc599bceead2d5ab6
  - heavy.py df9add82...
  - hosted3.py 969fe376...
  - mutants_c3.py 08e43be7...
  - owned_x362.txt e5b06fd24f7452cc2502ea05ecea5fa1ab6a559245b06fb4b3ea45b24bc22cd3
  - qrread.swift d5904118191c09c922bb32f9f65dad087172e8aae0c42f367d8e7914feb7400d
  - render-Program.cs a4a643ca7faf36f7ff2a01c79c17be1bec44c906a0aa2fa2fddd6be7f42ca533
  - render-RenderTool.csproj 7b56de38e4ace7724d55c54a7d08e4eac5e58aca61699ae76f994163f83492ff
  - words.py 1863886b...
  - The five .py files are `cp -n` copies of d2820's, equal by `cmp`. The commit message reads `WORDS: clean`, and the words.py control printed `CONTROL FIRED: 13 of 13`.
- **Never run:** any build, compile, test, mutant, render or PDF. The P10 and P11 texts, the CSS, and the 90 px decode are PREDICTED.

## Kit B: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-08_B2822B_SEAT-X363_oxpd2-signin-log-reread.md`
- **STARTABLE: YES after the stamp.** The kit's own START NOT BEFORE line is 21:00:00 AEDT: the seat waits in sleeps of at most 300 s and runs no az before then.
- **Bytes:** 8782, sha256 921cbedc2ad56d04... Sidecar: 12 claims, 12 measured; `stamp_check.py` rc 0.
- **Read list:** about 36 KB (kit, CLAUDE.md, and X355's STATUS whole).
- **Owned paths:** none in the repository. Its output folder is `<project>/.tools/b2822-x363` (absent, MEASURED) and its STATUS goes in Briefs.
- **Reads, each GET, each preceded by A (`az account show` = tenant ec01829b, userType user, domainOk true):**
  - R1: the v1.0 log by correlation id d0117d60.
  - R2: any row of the app (`$top=5`).
  - R3: any row of the tenant (`$top=3`), an added control. It tells "the log is empty or unreadable" from "nothing for this app". It is still the sign-in log, so it is inside the ruling's words.
  - R4: user 678329ce by id (accountEnabled, userType, createdDateTime).
  - R5: the beta log by correlation id with interactive and non-interactive event types. The filter syntax is the drafter's memory, UNMEASURED; R5b, the plain form, runs only if R5 returns 400.
  - Never selected: `authenticationProtocol`, `userPrincipalName`, an IP address. No write verb; no login or logout. A token scan with a firing control runs at the end.
- **Authority:** card `datasec-oxpd-signin-refusal-next-step-1208`, choice c, ruled at 19:48:57 (`decision_queue.sh show` into scratch). The kit quotes option a's detail verbatim. The re-test half of the ruling is named as NOT the seat's.
- **Partition:** no repository path; no az seat beside it. Gate tier: none (a read kit, like B2816). Model: opus.
- **Questions:** none open. Any fix the seat proposes is a NEW ruling for Kam.
- **Never run:** every az call; whether the stored sign-in still holds (it held at 18:52).

## D-decisions
- D1 (Kit A): the new stylesheet part, as above.
- D2 (Kit A): merge main into the branch, never rebase with a force push. The merge message is fixed so that `b2814`/`x354` never enter the branch history.
- D3 (Kit B): added the tenant-wide control read R3, and dropped the account's domain from the kit text, because it holds a person's first name (DRAFTER_RULES rule 7).

## Outside the fences
- **Written:**
  - the two kits, their `.measured` sidecars and this report;
  - scratch under `fleet/state/s484/d2822/`: a `draft` clone (push URL invalid), `at242/` file copies, `kit-tools-a/`, the partition program and its outputs, the two card prints, and the first Kit A sidecar, quarantined in `_quarantine/` after its regeneration.
- **Read only:** git read verbs in the scratch clone; `gh api -X GET` under OXPd's `GH_CONFIG_DIR`; `swift` on B2819's PNGs in s483 scratch.
- **Not run:** no az; no HTTP to any hosted host, Microsoft or a printer; no write in `!CODING`.
- Hooks refused three of my commands before they ran: a zsh `====` separator, an unquoted `$G`, and an unscoped `find`. Each was re-issued in the allowed form.
