# B2356: OXPd_2, the next lanes on main `ee89ecfd` (a refresh of plan B2258; not a kit)

Read-only planner for Tuesday s351, commission `tuesday/briefs/2026-11-30_B2356_OXPD-NEXT-LANES-REFRESH-AND-N7-KIT_COMMISSION.md` (read whole), `DRAFTER_RULES.md` read whole. Clocks by `date`: first GitHub read `Mon 30 Nov 2026 20:23:40 AEDT`; writing started `20:30:25 AEDT`. Scratch `fleet/state/s351/d2356/` (the pull list `pulls.tsv`, the compares `compares_88_89_90.txt`, the scratch clone `clone/` at `ee89ecfd`, the tree `tree_ee89ecfd.txt`, the disjointness program `disjoint.py` and its output `disjoint_out.txt`, BASE's hosted reads `hosted-base.out` and `hosted-base-ctl.out`). Nothing written in the project, GitHub, Jira, Azure, the board or mail. No dotnet, no test, no lock. `3_Access_Keys/` and `4_Credentials/` not opened (only `GH_CONFIG_DIR` pointed at, and `gh auth git-credential` used as the scratch clone's credential helper).

Marks: **MEASURED** (instrument named), **DERIVED** (reading or arithmetic), **RELAYED** (someone else's record), **UNMEASURED**, **PREDICTED** (a date or number not yet run).

## BLUF

1. **Main is `ee89ecfd3f93c1fcfafb577021ecc38691582871`** (PR 95), as Tuesday read it. 96 pull requests on the origin: 93 merged, **1 open (96)**, and **88 and 89 are already CLOSED, not merged** (closed 2026-11-29T17:15:45Z and 21:06:44Z). MEASURED: `gh api -X GET pulls?state=all` (`pulls.tsv`, 96 rows) and `pulls/88`, `pulls/89` (`merged=false`, `state=closed`).
2. **PRs 88 and 89 are superseded by 90, proven by ancestry.** PR 88's head `cb5c60e8` is the first commit of 89. PR 89's head `338f49e8` is the second commit of 90. PR 90's squash `b9f496d9` has the same tree (`ed61a374`) as 90's head and is on main. **Recommendation: nothing to close.** The two branch refs `b2259/x125-n1-signin-route` and `b2280/x131-n1-round2` are still on the origin; removing them is Tuesday's call. The evidence is in §2.
3. **Since B2258 these have landed:** N1 (sign-in), N2 (the server VM template, 2 rounds), N3 (panel pages), N4 (onboarding v1), N5 (Entra round 2), N6 (hygiene), Mailflow slice 2, Teams slice 3, the 1.x cancel case, the Relay lab rule, and the CI hang capture. **The library work for WC-0 is done. What is left is the host gluing it together (N7) and device and Azure work.**
4. **Startable NOW, path-disjoint from PR 96, X149, X150 and X151 and from one another:**
   - **W1**, the writer's record round. N1 left it owed (§3). It sits on the device chain, so it is **rank 1 to start**.
   - Three panel app-page lanes for SharePoint, Teams and Mailflow (each owns only its own `Apps/<App>` folder). They are off the WC-0 path.
   - The program printed `overlaps total: 0`, and all three of its controls fired (§3).
5. **N7 is too large for one round, so it is split.** This drafter wrote the kit for N7a. N7a mounts the pages, adds the session entry, browse, sign-out, and the scan receiver with the OneDrive upload. N7b adds print through `PrintJobSender`, the device registry, and the real scan start.
   - **N7a and X151 overlap.** Both own `src/Datasec.Suite.Server/**` and `tests/Datasec.Suite.Server.Tests/**` (the control printed 29 shared paths). They are **ordered: X151 lands first, then N7a starts on the new main.** Kit B2356's REFUSE checks enforce that order.
6. **The longest chain to WC-0** runs X151 → N7a → N7b → device runs (W1's record, onboarding onto the M577, L1d, the M577 reaching the Azure server). Its earliest date is **Tue 8 Dec (PREDICTED)**. That is ahead of B2154's M-d (Fri 18 Dec) and B2156's WC-0 (Mon 14 Dec). It holds only if the device and tenant cards in §6 are answered by Fri 4 Dec.

## 1. Plan B2258's table, re-done on `ee89ecfd` (built = a merged PR title names it, MEASURED from `pulls.tsv`; a "source line" is printed by `grep -n` over the scratch clone at `ee89ecfd`)

| Plan item | State on `ee89ecfd` | Evidence |
|---|---|---|
| L0, L1c, L1x, L1, L2, L3a, L5, AZ-1, AZ-1X | built | PRs 60 to 76 (B2258 §1, RELAYED; unchanged since) |
| L3b agent route + **N1 sign-in wired** | **built** (against fakes) | PR 90 (squash `b9f496d9`); Server `README.md:17` to `:19` list `POST /oxpd1/agents/authentication`, `GET /oxpd1/signin`, `GET /oxpd1/signin/callback` |
| N5 Entra round 2 (owed 170, 171) | built | PR 91 |
| N6 hygiene (owed 161, 163) | built | PR 92 |
| L6 1.x scan calls | built (round 1 + the cancel case) | PR 81, PR 84 |
| **N3 / L4 panel pages** | **half built**: renderers built, **not served** | PR 86; Panel `README.md:6` "These pages are not served by the host yet" |
| **N4 / L7 onboarding v1** | **half built**: the engine against fakes, **bound to no device** | PR 93 title "nothing is bound to a device" |
| **N2 / AZ-4 server VM** | **template built** (2 rounds), **not deployed** by a merged PR | PR 85, PR 87 ("nothing deployed"); the deploy and Relay lanes X142 to X150 are Azure-only (RELAYED from the brief list) |
| Relay lab path (C-102) | rule built | PR 94 |
| L8 card path | slice 1 only | PR 80; **slice 2 not built** (needs N7's routes) |
| SharePoint, Teams, Mailflow libraries | SharePoint s1 + r2, Teams s1 to s3, Mailflow s1 + s2 | PRs 67, 68, 70, 72, 74, 82, 83 |
| UP registration | rounds 1, 2 | PR 73, PR 79 (off the WC path) |
| **Host app routes (N7)** | **not built** | `ServerHost.cs:91` to `:96`: six `Map` lines (health, two OXPd 2, three OXPd 1.x), none under `/panel`; `Datasec.Suite.Server.csproj` holds no Panel reference (its 9 `ProjectReference` lines, read whole); Server `README.md:156` "The print sender is not wired" |
| **Writer record for a real device** (owed by N1) | **not built** | `Oxpd1Writer.cs:903` `enableSignoutNotification` `false`; no `initialPostQueryFormatString` and no network credential in `Oxpd1Writer.cs` (`grep -i -c` 0 for each; control `RegisterTopLevelButton` 14) |
| CI image publication | not built | B2258 §1 (RELAYED); PR 96 touches `ci.yml` now |
| AZ-CX connector, L0b | after WC (C-102) | B2258 (RELAYED) |

**BASE's push run, MEASURED** (`hosted3.py`, kit B2296's copy, sha256 `969fe376...`, at 20:28): `--total 3530 --rules 903 --skipped-linux 4 --skipped-windows 21 --unit 117 --floor 117 --hardened-scan --guard-linux 32 --guard-windows 33` printed `HOSTED ee89ecfd...: PASS`. Its control `--total 3531` printed `FAIL 4`.

## 2. PRs 88 and 89 against 90 (MEASURED, `compares_88_89_90.txt`, `gh api -X GET` at 20:24 to 20:25)

| Read | Result |
|---|---|
| `pulls/88`, `/89`, `/90` | 88 closed unmerged, head `cb5c60e8`, 1 commit. 89 closed unmerged, head `338f49e8`, 2 commits. 90 merged, head `4b82a6bb`, 3 commits. All three on base `ca735b72` |
| `pulls/90/commits` | `cb5c60e8` (parent `ca735b72`) → `338f49e8` (parent `cb5c60e8`) → `4b82a6bb` (parent `338f49e8`) |
| `compare 88head...89head` | `ahead 1 behind 0`, merge base `cb5c60e8`: 89 contains all of 88 |
| `compare 89head...90head` | `ahead 1 behind 0`, merge base `338f49e8`: 90 contains all of 89 |
| `compare 88head...90head` | `ahead 2 behind 0` |
| **control** `compare 90head...89head` | `behind 1 ahead 0`: the read can see a missing commit |
| 90's squash `b9f496d9` | tree `ed61a374...` = 90's head tree; `compare b9f496d9...main` `ahead 5 behind 0` (on main) |
| **control** 89's test merge `c2eedcba...main` | `diverged ahead 6 behind 3` (a commit that is not on main reads as such) |

**Recommendation:** close nothing, because 88 and 89 are already closed. Optionally delete the stale branch refs `b2259/x125-n1-signin-route` and `b2280/x131-n1-round2` (Tuesday's call: a ref write). Each head is an ancestor of 90's head, so no work is lost. No action was taken.

## 3. Lanes that can start NOW (program: `python3 -I disjoint.py tree_ee89ecfd.txt pr96_files.txt`, 20:29:47; frame: the 903 blob paths of `ee89ecfd` (`git/trees?recursive=1`, `truncated=false`) plus each lane's globs)

**In flight (frame):**
- PR 96 (4 files: `.github/workflows/ci.yml`, `build/tests/test_boot_azbridge.py`, `packaging/linux/README.md`, `packaging/linux/boot.sh`; MEASURED `pulls/96/files`).
- X149 and X150 (Azure or the lab only, no repository path; RELAYED from commissions B2349 and B2352).
- X151 (`tests/Datasec.Suite.Server.Tests/**` and possibly `src/Datasec.Suite.Server/**`; RELAYED from commission B2355; its kit is not written yet).

**Output:**
- Every new lane against every in-flight one: 0 overlaps.
- Against the shared files (slnx, props, `.github/**`, `build/**`, `contracts/**`): 0.
- The 10 new-lane pairs: 0.
- **`overlaps total: 0`** (N7a against X151 is excluded because it is ordered, not run side by side).
- **Controls, each fired:**
  - N7a against X151: **29**;
  - `.github/*` against PR 96: **1**;
  - Panel against PSP: **1**.

| Rank | Lane | Owned paths (closed by property; any other path: prove it or STOP) | Why | Gate | Start |
|---|---|---|---|---|---|
| **1** | **W1 the writer's record round** (owed by N1's FOR RECORDS) | `src/Datasec.Suite.Adapters.Oxpd1/**`, `tests/Datasec.Suite.Adapters.Oxpd1.Tests/**` (additive API only, so the Lab's callers compile unchanged) | A real device's agent calls are answered `401` until the record carries the network credential. The device sends no sign-out notification while `enableSignoutNotification` is `false` (`Oxpd1Writer.cs:903`). A home-screen button with no IPQFS cannot hand N7a the session (§4). Every device run of WC-0 needs all three | G1 (device-write design) | **NOW** |
| **2** | **N7a the host's panel routes and the scan receiver** | `src/Datasec.Suite.Server/**`, `tests/Datasec.Suite.Server.Tests/**` | WC-0's browse, scan and sign-out are not reachable on any host route today | G1 | **after X151 lands** (kit B2356 drafted) |
| 3 | **N7b print and device binding** | the same as N7a, plus `Datasec.Suite.Jobs.Transport` gaining a ProjectReference | WC-0's print. It runs after N7a, never beside it | G1 | after N7a |
| 4 | PSP SharePoint panel pages | `src/Datasec.Suite.Panel/Apps/SharePoint/**`, `tests/Datasec.Suite.Panel.SharePoint.Tests/**` | "All apps" (B2156); off WC-0 | G1 (renders names) | NOW, into an idle slot |
| 5 | PTM Teams panel pages | `.../Apps/Teams/**`, `tests/Datasec.Suite.Panel.Teams.Tests/**` | the same | G1 | NOW, idle slot |
| 6 | PMF Mailflow panel pages | `.../Apps/Mailflow/**`, `tests/Datasec.Suite.Panel.Mailflow.Tests/**` | the same; the mail body sanitiser is a separate question (B2156 C3 D8) | G1 | NOW, idle slot |

The three panel lanes must not edit `PanelStrings.cs` or `PanelPaths.cs` (both at the Panel root). Each keeps its strings and paths inside its own `Apps/<App>/` folder; otherwise they collide (DERIVED). **Held:** CI image publication (it shares `ci.yml` with PR 96, and the org rule says no `secrets.`); AZ-CX (after WC); L8 slice 2 (after N7a).

**How N7a and X151 avoid each other:** by order. **X151 lands, then N7a cuts its branch from the new main.** N7a's REFUSE AT ONCE includes "any OXPd2 pane of lane X151 live, or X151's branch open, or main not containing X151's squash (Stamp S2)". N7a's new cells also go into `Server.Tests`, the project that hangs, so they need X151's bound first.

## 4. N7 split (DERIVED from the code; the kit is B2356 SEAT-X152)

| Part | Owns | Builds | Why here |
|---|---|---|---|
| **N7a** | Server, Server.Tests | the panel session entry (`POST /panel/entry` from the button's IPQFS, `$AUTHUSER_OPAQUEAUTHNTOKEN$` + `$DEVICE_SERIAL_NUM$`, HP's 1.8.4.1 XML lines 33209 and 33073), a host-only cookie, the handle table and form key, the launcher, browse (25 per page), the scan page and scan POST (to a scan-start PORT, NOT wired to a device), the scan receiver `POST /jobs/scan/{job}/{secret}` with the OneDrive upload, sign-out, the assets, the routes table | needs no device address, no certificate pin, no registry |
| **N7b** | Server, Server.Tests | print (`MyDriveFiles.DownloadAsync` → `PrintJobSender` over `HttpIppTransport` with the printer's pin), the scan start through `Oxpd1ScanCaller`, a device table (address, pin, credential) | needs a per-device record: the registry is not wired ("no database start", Server `README.md:7`) |

## 5. The longest chain to a working copy, with dates (every date PREDICTED; the pace MEASURED)

**Pace (MEASURED from `pulls.tsv`, merges by AEDT day):** 10 on 28 Nov, 16 on 29 Nov, 8 on 30 Nov to 20:23. **One Server lane round:** N1's kit started writing at `21:04` on 29 Nov (its kit line 1, RELAYED), and PR 90 merged at `2026-11-29T21:14:28Z` (30 Nov 08:14 AEDT), with three rounds. That is about 11 hours (DERIVED).

| Step | Depends on | Earliest (PREDICTED) |
|---|---|---|
| X151 hang fix lands | its kit (B2355, drafting) | Tue 1 Dec |
| W1 writer round lands | nothing (start NOW) | Tue 1 Dec |
| N7a lands (1 round + 1 fix) | X151 | Wed 2 Dec |
| N7b lands | N7a; Q-N7b-1 (where a device's address, pin and credential live) | Fri 4 Dec |
| Server on Azure, reached by the M577 (S4 chain X142 to X150, the CA ceremony folder `.tools/ca-ceremony-20261201` exists, MEASURED by `ls`) | Kam's CA window, the Relay path | Tue 1 to Fri 4 Dec (RELAYED intent; UNMEASURED) |
| Onboarding v1 bound to the M577 + L1d (the sign-in agent and one button with IPQFS) | W1, N4 landed, **cards K6 and K7** | Mon 7 Dec |
| **WC-0 on the M577** (sign-in, browse, scan to a folder, print a PDF, sign out) | all of the above, the test user (K2) | **Tue 8 Dec** |
| WC-1 (card tap) | L8 slice 2 (after N7a), a reader (K3) | Fri 11 Dec |

**Against the Christmas plans:**
- B2154 C3: M-d WC-0 on **Fri 18 Dec**, M-e WC-1 on **Wed 23 Dec**, on one lock.
- B2156 D: WC-0 on **Mon 14 Dec**, WC-1 on **Wed 16 Dec**, with helpers.

This chain is ahead of both because L1 to L3 and L5 landed early. **The dates are as weak as their least-measured input:**
- how the M577 sends the IPQFS POST and keeps a cookie (UNMEASURED until a device run);
- the tenant pieces (K2);
- the device cards K6 and K7.

## 6. What needs Kam (card TEXTS with defaults; NOT posted; each checked against no card store: Tuesday checks `decision_queue.sh show` before posting)

1. **K6/K7 together: "May an agent register our sign-in agent and ONE OneDrive button on the M577 for test runs this week, each removed by its undo at the end of every session?"** Default: **yes, in your working hours, undo printed and run each session.** Why now: W1 and N7a make both usable. C-84 says "We ask again before any home-screen app is added" (RELAYED from B2154 K7).
2. **K2: "Is the test user (Authenticator) in datasec-rd.com ready, with the app registration's redirect `https://<server host>/oxpd1/signin/callback` and the delegated `User.Read` and `Files.ReadWrite` permissions consented?"** Default: **yes, by Fri 4 Dec**; without it WC-0 cannot sign in. The registration's redirect and `User.Read` are owed by N1's FOR RECORDS (RELAYED). `Files.ReadWrite` is DERIVED from the OneDrive upload; the exact scope Graph needs is UNMEASURED.
3. **K-date: "WC-0 on the M577 is now possible around Tue 8 Dec if 1 and 2 are answered by Fri 4 Dec. Shall we aim for that and keep 23 Dec for the card tap and the other apps?"** Default: **yes**.

## 7. UNMEASURED and disclosures

- **Device behaviour** is UNMEASURED: the IPQFS POST of a top-level button, cookie keeping across the panel browser's requests (HP's browser specification lines 332 to 342 say cookies are kept per user login session and deleted at logout), whether the M577 posts a scan to an HTTPS destination as one multipart request, and the `OXPd.UIContextId` header on a form POST.
- X151's real owned paths are RELAYED from its commission. Re-measure by `compare` when its branch is pushed.
- The scratch clone used `git clone` over HTTPS with `gh auth git-credential` as its helper under the project's `GH_CONFIG_DIR` (no token printed). It is a fetch into scratch, which the commission allows.
- No build or test ran. No port was bound (no listener of my own). The library copy of HP's documents on `/Volumes/DEV-Working/.../OXPd1-NET-Java/` was read with `sed`, `grep` and `shasum` (the browser and scan specifications and the 1.8.4.1 XML). No certificates or keys folder was listed.
- Not read whole: B2154 beyond lines 1 to 140; B2156 beyond lines 23 to 182; BACKLOG.md; CLARIFICATIONS.md (only its last three headings and sha256).
