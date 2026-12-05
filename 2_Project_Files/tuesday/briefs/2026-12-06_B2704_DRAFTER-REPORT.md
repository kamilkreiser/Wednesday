QUESTIONS: 5 for Kam, 10 Tuesday's

# Drafter report B2704 (commission B2704; Tuesday s447, 2026-12-06)

- **Clocks:** the first `date` read `Sun 6 Dec 2026 09:58:43 AEDT` and the last before this report read `10:07:37 AEDT`.
- **Main:** `5ba45756fabadd0c7a90c87860b88cab49102cb2`, read by `git ls-remote origin refs/heads/main` (it printed that sha). The local checkout is stale: HEAD is `6e2629bc`, origin/main is `7e1a01cf`, and `cat-file` cannot find 5ba45756 there. So I read the code from the tarball at that sha, fetched by `gh api -X GET .../tarball/5ba45756...` under OXPd_2's `GH_CONFIG_DIR`. It unpacked to 1132 files, the same count as B2701A's, with the certificate, key and pem patterns excluded at extraction. The tarball is under scratch `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s447/d2704/src/`.
- **Targets:** none existed at start. `ls briefs | grep -c -i B2704_OXPD-B2-QUESTIONS` printed 0, and the control `grep -c -i B2704` printed 1, which is the commission.
- **Kam's rulings today:** `kam_rulings_today.sh` printed 18 rows (rc 0) to `d2704/rulings_today.txt`. I pointed its read marker at scratch with `KAM_READ_MARKER`. Two rows bear on this work:
  - 08:34, the screen time-outs (C-323, owed 383). This is the source of Q4 and Q5.
  - 09:14, the sign-in path, option b. It concerns H5 after a sign-in, which is not in B2's question set, so I asked nothing on it.

## Differences from B2701A's "For B2" (my re-reads at source)

1. **C1 to C3: the device's report is NOT unmeasured.** Both halves were read on the M577 (OXPd 1.x):
   - The print half was read by IPP Get-Printer-Attributes (CLARIFICATIONS C-298, line 3690).
   - The scan half was read by GetBasicOptionsProfile and GetFileOptionsProfile with the device administrator credential (C-301, line 3716; owed 348 is ticked at BACKLOG line 2726). Ten of the eleven scan values are in that profile.
   - The host already reads each device's administrator password by its secret name (C-178, line 2356).
   - **What is still UNMEASURED:** a read by the HOST at run time (only the lab verb has read it), and the printer's original-size default (GetDefaultBasicOptions was not run).

   This makes C1 to C3 build work: Tuesday's (T5).
2. **U3's "keep auto release at all" is already ruled.** Your approval of the v2 screens covers the U3 screen and its auto release switch: C-207 (line 2742), and Panel_Screens_v2 `01_Panel_Screens_v2.md:178`. The architecture carries it as F17 and F53 (`02_architecture.md:81`, `:113`). So it is cited in the document, not asked. What is still open is the default (Q1), the administrator's control (Q2; the screen row says "open: the policy itself is the administrator's (OXPD2-81)") and the screen at an auto release (Q3).
3. **U4's console is ruled. Only its wording is open.**
   - Registration by an administrator's sign-in in the server admin console is RULED: C-14 (line 82), and the deviation register's DEV-06 (`DEVIATION-REGISTER_DRAFT.md:24`).
   - The console pages come in WP5.3, with the admin API (WP1.11) as the registration entry before then (`03_plan-of-attack-and-build.md:315`, `:361`).
   - The status lines' wording is therefore Tuesday's (T4).
4. **C4 to C6 are engineering choices.** The commission names which page links them as Tuesday's (T7, T8).
5. **States: 13 states, two choices of yours.**
   - `StateKind.cs` holds 14 members, ST-01 Loading at line 10 to SecureSignOut at line 49.
   - Only ServiceUnavailable has a caller outside `States/` (`HeldJobsPage.cs:132`). That census is `grep -rn StateKind.` over `src/` excluding `States/`, which printed 1. Its control, the files under `States/` that name `StateKind.`, printed 1.
   - The messages are the build's: design row C8, `01_Panel_Screens_v2.md:187`, "the real message texts are the build's (OXPD2-70)".
   - Only the time-out length and the outcome screens' wait are yours (C-323 says "NOT settled: which screens wait for the user, how long the others stay"): Q4 and Q5. The rest is T9.

## Kam's questions (5), each with its sources

- **Q1, the default of auto release:**
  - `A1_auth-manager-source.md:191` (`UPAR`, "default true").
  - `02_architecture.md:807` (the per-user properties are shared with Workpath, the same keys).
  - `UniversalPrintStrings.cs:195` and `:196` at main (the On and Off texts).
  - BACKLOG 314 (line 2456).
- **Q2, the administrator's control:**
  - Matrix `SCREEN-REQUIREMENTS-MATRIX_feedback-v1.1.md:110` (FB:287, "subject to approved administrative policy").
  - `01_Panel_Screens_v2.md:178`.
  - `AutoReleaseConfirmPage.cs:24`-`:27` and `:7`-`:9` at main.
  - UP README `:74`-`:77` and `:104`-`:107` at main.
  - **Workpath census.** Frame: the four analyses A1, A3, A6 and D1. Lines that name `UPAR|auto.?release`: 6, 6, 2 and 2. Of those, lines that also name `polic|admin`: 0, 2, 0 and 0. Both A3 hits are about something else (the pull sign-out timeout, and the drawer's switch). So I found no Workpath administrator lock. This is a frame-bounded absence, not proof.
- **Q3, the screen at an auto release:**
  - `A6_product-behaviour-spec-from-docs.md:275`.
  - `A3_onedrive-sharepoint-universalprint-source.md:227` (the admin-set pull timeout, default 10 s).
  - `02_architecture.md:119` (F59, which keeps the admin-set timeout) and `:563`.
  - C-143 answer 10 (line 2020) governs the prompt when auto release is Off. It is cited, not asked.
- **Q4, the idle limit:** C-323 (line 3922), BACKLOG 383 (line 2984), and StateKind TimeoutWarning `:22` and SessionExpired `:25`.
- **Q5, the outcome screens' wait:** C-323 (line 3922), BACKLOG 383 (line 2984), and the H6 and C4 pages (UP README `:25`-`:27`; Common README `:13`-`:18` at main).

## Tuesday's to decide (10), with my recommendation

- **T1, where auto release is stored:** the user's shared `UPAR` attribute, as Workpath stores it (`02_architecture.md:807`; A1:191). Recommended.
- **T2, how the administrator's policy is read:** a site setting on the server, set through the admin API until the console page exists. This is the DEV-16 pattern, app settings in the console (C-191, C-233 at line 3062). Recommended.
- **T3, owed 314 (BACKLOG line 2456):** the host's POST of the change checks the policy and the form key again and takes the current value from its own store (UP README `:74`-`:77`).
- **T4, U4's two status lines** (`UniversalPrintStrings.cs:210` and `:213`): name no page that does not exist yet. Proposed wording: "Status: not registered. Your administrator registers printers on the Datasec server; this panel cannot register it." The pending line follows the same pattern. The host draws U4 only when its registration read says not registered or not finished.
- **T5, C1 to C3:** the host hands the pages the device's report. Print comes from IPP Get-Printer-Attributes (C-298). Scan comes from the two profile reads, made with the device administrator credential the host already holds (C-301, C-178). Owed 324 (BACKLOG line 2535) stays open until then.
- **T6, the C2 links:**
  - Rescan, Remove and Cancel job ask to confirm on the message dialog. This follows Options README `:51`-`:54` and the design row C2 at `01_Panel_Screens_v2.md:181` ("Remove and Rescan confirm").
  - Reset and Add do not confirm, because they discard no data.
  - No typed value goes in a continue or cancel path (owed 324 I1 and I2).
- **T7, C4:** drawn by the OneDrive, SharePoint and Teams hosts when an upload ends (Common README `:42`). Done goes back to the app's start page.
- **T8, C5 and C6:** C5 is linked from each app's Information control in the header, and C6 from a Guide link on C5. The design's linking was not re-read: this is my recommendation only.
- **T9, the 13 states' messages and declared values:** written per operation by the build (design row C8). Rulings to cite:
  - BadgeUnknown goes to registration (C-227, line 2968).
  - LicenceUnavailable: 20-day grace, then new sign-ins stop at expiry (`02_architecture.md:823`, "ruled, C-20").
  - InternetUnavailable: "no Microsoft sign-in possible", stated on the panel (`02_architecture.md:146`).
  - RestrictedDocument: sensitivity labels are not in the rebuild (C-38, line 242), so it has no first-release caller.
  - TimeoutWarning, SessionExpired and SecureSignOut take their values from Q4 and Q5.
- **T10, owed 367 (BACKLOG line 2867):** I agree with B2701A: move the sweep to the lane that wires the real job source (`JobMap` sits in `src/Datasec.Suite.UniversalPrint`).

## Already ruled: cited in the document, not asked

- C-207, the v2 screens with U3.
- C-143 answer 10, decline means the apps, and nothing is released on a time-out.
- C-14 / DEV-06, registration in the console.
- C-227, an unknown card goes to registration.
- C-20, the licence grace and the stop at expiry.

Not cited in the document, but ruled and bearing on B2:

- C-143 answer 8, the administrator status screen C7 waits on his ruling. C7 is not in B2.
- C-233 and C-293, the default options are editable on the panel and in the console, provisional.

## UNMEASURED

- Whether our panel pages can keep a screen up longer than the M577's own inactivity time-out, and what that time-out is. This bears on Q4 and Q5.
- A HOST read of the scan profile and print attributes at run time. Only the lab and a test seat have read them.
- The M577's original-size default (GetDefaultBasicOptions was not run).
- Whether Workpath has any administrator lock on `UPAR` outside the four analyses I read.

## Open owner item NOT asked (adjacent, not B2-blocking)

F43 (`02_architecture.md:104`): who may change an app's default options on the panel, any signed-in user or an administrator after the check, "is not settled by the ruling". It belongs to the options lane, not to B2.

## Outputs (byte counts by `stat -f %z`)

- `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-06_B2704_OXPD-B2-QUESTIONS.md`: 5486 B.
- `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-06_B2704_OXPD-B2-QUESTIONS.docx`: 13622 B. Pandoc made it with a reference docx (Arial, navy headings). It holds 5 tables, each with a header row and one answer row at least 1100 twips tall, with blue borders. The program printed `tables 5 answer rows 5`; `unzip | grep` counted `<w:tr>` 10, `w:tblHeader` 5 and `w:trHeight` 5. Its first question by program: `Q1. When a user has never set auto release`.
- `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-06_B2704_OXPD-B2-QUESTIONS.pdf`: 76769 B. Rendered through pandoc, then headless Chrome with md2pdf's `report.css`, answer-box CSS added, and the Chrome profile in scratch. `pdfinfo` reads `Pages: 3`. `pdftotext` finds the first question at line 23: `Q1. When a user has never set auto release, should it start On or Off?`. I looked at page 1 at 60 dpi.

## Outside the fences

- No az, build, Jira, mail or board post, and no `decision_queue.sh`.
- Git in OXPd_2: `ls-remote`, `rev-parse` and `cat-file` only, with `--no-optional-locks`.
- `gh`: GETs only.
- I wrote only the three outputs, this report, and scratch under `fleet/state/s447/d2704/`. That includes the rulings tool's read marker, which `KAM_READ_MARKER` redirected there.
- One slow `grep -rl 'datasec style'` over `0_Brain/learnings` went to the background. It was read-only and its result was not used.
- I followed the commission's write list over DRAFTER_RULES' "two files". The commission asked for the docx and pdf, so the "no publish tool" fence holds: nothing was published.
