# DRAFT COMMISSION B3080 (Tuesday s558, Fri 2026-12-11 evening): the NATIVE phone app for OXPd sign-in flow 2: architecture note + the FIRST build kit. Write only in Tuesday's briefs folder.

## The rulings this serves
- Product owner, live board 2026-12-11 19:43:20 view=tuesday, card `datasec-oxpd-phone-app-native-hold-1211`, choice b, label verbatim: "Start the native app now"; option detail (the card's): "You create the Apple and Google developer accounts and the app registration this weekend; a seat then starts the app."
- His 17:49:43 / 17:49:47 / 17:50:43 words (verbatim): "please build the second phone app (our oxpd path) proximity works. It has multiple levels. NFC is absolute, authentication is not bad alternative. Admin chooses whether to enforce one or the other." / "build it please" / "I agree. build it". His 17:25 message (verbatim whole in `/Volumes/Datasec_DEV/TUESDAY/0_Brain/reference/2026-12-11_kam-oxpd-three-flows/kam_1725_verbatim.txt`): flow 2 = our app registers a BLE card with Microsoft authentication the WorkPath way; "follow iOS and smartphone design UX best practice".
- Tuesday's reading (mine, his to correct): the app's CODE starts now, built and tested on simulators and fakes; store builds, signing and the Microsoft app registration wait for the accounts. Nothing here is published.

## Inputs
- The server half that LANDED: PR 307 (phone-badge core, `src/Datasec.Suite.SignIn/**`, main d8c60f40), kit `2026-12-11_B3065A_SEAT-X474_oxpd-flow2-phone-badge-core.md`, drafter report `2026-12-11_B3065_DRAFTER-REPORT.md` (Q1-Q10, the wiring lane Q4), analysis `2026-12-11_B3063_FLOWS-1-2-GAP-AND-LANES.md` and `2026-12-11_B3063_PHONE-DRIVES-PRINTER-FEASIBILITY.md` (all in `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/`).
- The project's design docs (read-only): `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/1_Project_Definition/Design/` (02 architecture: P12 phone apps), `CLARIFICATIONS.md` (C-27). The phone sign-in screens already approved by the product owner (Tuesday mails of 2026-12-08 and 2026-12-10, PDFs; find their sources under `0_Brain/reference/` or the briefs folder).
- What tools this Mac has: `xcodebuild -version`, `xcrun simctl list runtimes`, Android SDK / `gradle` presence (read only; say what is missing, never install).
- House kit shape: kit B3065A and B3068A.

## Do
1. `2026-12-11_B3080_NATIVE-APP-ARCHITECTURE.md`: platform choice with reasons (native SwiftUI + Kotlin/Compose vs one cross-platform code base), recommended with a default; where the code lives (a new top-level folder of the OXPd_2 repo, say which, checked against the repo's own rules file `build/repo_rules.py` and CLAUDE.md); how the app talks to the server half (the badge registration call PR 307 serves through a seam, the wiring lane's route still unbuilt: name it); NFC vs BLE vs phone approval levels and the admin's enforce setting; what needs the product owner's accounts (Apple Developer, Google Play, Entra app registration) and exactly when the build is blocked on each; what the agent-controllable grant could cover (the Entra registration in the emulated client environment: say "needs Tuesday's check", do not assume).
2. FIRST KIT `2026-12-11_B3080A_SEAT-X482_oxpd-native-app-scaffold.md`: the iOS app (or the chosen code base) scaffold that builds and runs its unit tests on THIS Mac with no account: screens per the approved phone sign-in design, a fake server client behind an interface, the proximity level model, cells. House kit sections, empty Stamp slots, `.measured` sidecar, partition vs every live kit (A X477, B X478, D X480, the B3079 kits, PR 309's files) with a planted control.
3. If the Android half needs its own kit and the toolchain is present, draft `..._B3080B_SEAT-X483_...`; else say what is missing.
4. Report `2026-12-11_B3080_DRAFTER-REPORT.md`: STARTABLE per kit, D-lines, FOR TUESDAY items, the exact list of things only the product owner can create (account name, URL, cost if published on the vendor's own page and read by you, else 'unmeasured').

## Never
Write in the OXPd_2 project folder; install software; create any account or app registration; post to any board, mail or pane. Read-only GitHub API.
Last line of the report exactly: `DRAFT B3080: DONE` | `DRAFT B3080: STOPPED <reason>`. Context at 70%: write what you have and stop with `STOPPED context`.
