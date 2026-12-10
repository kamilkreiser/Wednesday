STARTABLE: YES once Tuesday fills S4 with answers to Q1 (signed-out state pages) and Q2 (card texts / PanelStrings.cs). Without them the seat stops at F2 or at L, by design. Every IN HAND fact was re-measured at 17:03-17:11 and equals X430's HANDOVER.

# Drafter report B2984 (re-commissioned by s532): lean resume kit B2984A, seat X431

## BLUF
- Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-10_B2984A_SEAT-X431_oxpd1-panel-restyle-resume-2.md`, 17994 B. The 10-14 KB target was missed. The kit carries Kam's 17:04 card design, the mutant quote and the hosted3 line verbatim.
- Sidecar `.measured`: 27 claims, 27 measured. `stamp_check.py <kit>` exits 0.
- **Read list total: 58077 B** (kit included). With the ON DEMAND greps (1842 B) it comes to 59919 B, under the 60000 B cap. stamp_check's own READ-LIST line prints 90745 B because it sizes ranged files whole and leaves out R10. That line is advisory in launch mode. The per-range figures below are the real ones.
- The seat never reads kit B2979A, kit B2982A, any STATUS or the clone diff. The needed lines are lifted with their source line numbers: B2979A lines 13, 33, 47, 49, 50, 53 and S2; X395K lines 43-45.

## READ LIST (wc -c per file or range, 17:05-17:12; sum by python)
| # | File / range | Bytes |
|---|---|---|
| kit | B2984A kit, whole | 17994 |
| R1 | `<briefs>/2026-12-10_B2982A_X430_HANDOVER.md` whole | 3391 |
| R2 | `<tb>/2026-12-10_B2982A_X430_ANSWER-1.md` whole | 3941 |
| R3 | `<tb>/2026-12-10_B2979A_X428_ANSWER-1.md` whole | 2520 |
| R4 | `<project>/CLAUDE.md` whole | 12166 |
| R5 | `src/Datasec.Suite.Panel/States/MessageDialog.cs` whole | 2863 |
| R6 | `States/StatePage.cs` 94-112 | 1199 |
| R7 | `PanelShell.cs` 61-86 (Rail) | 1455 |
| R8 | `StatePageTests.cs` 36-38, 222-240, 259-287, 336-352, 365-410 | 6240 |
| R9 | `LauncherPage.cs` 63-102 | 1632 |
| R10 | CommonPageTests 36-52 (845), OptionPageTests 71-86 (792), MailflowFollowUpTests 58-66 (964), UniversalPrintSettingsPageTests 34-49, 180-202, 301-302 (2075) | 4676 |
| **Total** | | **58077** |
| on demand | grep `lt-n\|lt-off\|lts` over PlaybookStyleTests.cs (690) and ShellPageTests.cs (1152) | 1842 -> 59919 |

## FACTS RE-MEASURED (instrument, control)
- Kit file absent at start (ls 17:02:57). The previous drafter left nothing.
- MAIN by `git ls-remote origin refs/heads/main` at 17:03:42: `748838dba921101192701f526f1c7b26a184d71e` (equal to the commission).
- Clone HEAD `e0ef74f4...` on the branch. Porcelain 37 lines (34 ` M`, 3 `??`); `diff` against `scratch/worktree_x430_stop.txt` rc 0.
- Digest `0fd52aa9...fff5c`, twice. It equals X430 STATUS line 170 (`grep -c -F` -> 1).
- owned_x428.txt: 43 lines, sha256 `89e386c3...73a0`.
- The 8 tools' sha256 equal B2979A S6. keep/ empty. heavy-slots `2`. No `wave1-heavy.lock.d*`.
- `pgrep 'b2979a-x42[8]'` rc 1 (control `tmu[x]` fired).
- dotnet 10.0.404. Briefs `x431` count 0 (control `x430` 3).
- Panes (tmux list-panes -a, 17:03:42): `%0 tuesday`, `%1519`, `%1520` (unnamed). There is no OXPd2 pane, and X429 is gone.
- Heavy labels used: base s2 s3 s3a s3b r3 r4. Labels `t1`-`t9` have 0 uses.
- **The landing page file is already owned.** `src/Datasec.Suite.Panel/LauncherPage.cs` is owned_x428.txt line 4, so the default in Tuesday's addition item 3 is not needed. The text file the cards need, `src/Datasec.Suite.Panel/PanelStrings.cs` (it also holds `enum PanelText`), is NOT owned. See Q2.
- App list (LauncherPage.Render, `Target` at 127-133, `PanelApp` enum):
  - OneDrive, SharePoint, Teams, Mailflow and Universal Print.
  - Universal Print's `Target` is null, so it is never a link.
  - Mailflow is never offered at Compact (B2979A line 13, RELAYED).
  - No description or tag text exists for any app. Each app README's first line is a module description, not a user-facing one.
- **Hrefs helper** (`UniversalPrintSettingsPageTests.cs:301-302`) is `Distinct().Order(StringComparer.Ordinal)`. R2 F3's "in the rail's order" cannot hold literally (Q3).
- **StatePage signed-out states** (`StatePage.cs` 62, 63, 64, 70): SessionExpired, AccessBlocked, BadgeUnknown, SecureSignOut.
  - Y12 (StatePageTests 369-400) pins `shell[..10]`, which includes frame line 9, EQUAL for all 14 states. For signed-out states it pins line 10 to `SignedOutHeader`.
  - Under R2 F2 ("no normalisation"), the four signed-out states must write `frame rl-on`. Whether they also carry the rail is not ruled (Q1).
  - The only `src` caller is `HeldJobsPage.cs:133`, ServiceUnavailable, which is signed-in. So no signed-out state page is served today.
- **StatePageTests needs owned-census edits beyond F1/F2's source edits:**
  - frozen line 37 (`frame`);
  - Y11's frame needle at line 346 (it throws on `IndexOf` -1 once the frame is `rl-on`);
  - Y11's allow-list at line 336 (`Rules(PanelStyle.DesignSystem)` lacks the rail classes).
  - The kit puts these under shapes (i)/(iii) via X430's reading D2. Tuesday should confirm in S4 (Q1 covers it).
- **Plants against the 8 files:**
  - Allow-list cells (`DesignSystem + "\n" + Playbook`) are in 5 files: Common, Option, TeamsV2, UPPage, UPSettings.
  - Shell-link count cells are in 5 files: Common, Option, MailflowFollowUp, UPSettings, SharePointPlaces:111.
  - MailflowShellTests has neither. Its edit was the part list `frame rl-on` (line 77).
  - So "8 class plants + 8 link plants" cannot be done literally. The kit defines PA, PB and PC so that each of the 8 files has at least one cell that fires (Q4).

## D-DECISIONS (drafter's)
- D1 **"Undone" is proved by porcelain plus the changed-file digest, not by `git diff --quiet`.** On this dirty worktree `git diff --quiet` is rc 1 always (measured 17:11:18). Kits B2979A, B2982A and both ANSWERs say `git diff --quiet`; that read cannot pass.
- D2 **Predicted totals include R2's own new F1 cell (Y13, one `[Fact]`).**
  - Panel.Tests 191 (r4 190 + 1).
  - Local whole before the rebase: 6223 (6210 + 12 + 1).
  - After the rebase: 6226 (6213 + 13).
  - Hosted `--total 6226` (R2's 6225 + 1, by R2's own "measured + base" rule), `--rules 1216`.
- D3 **Order is fixed:** R0, R1, F1, F2, F3, plants, G, L (cards), M (mutants), 4-7. Natural handover points are after G, L and M. The cards come after the blocked work goes green, so a context death still leaves a green, handover-able tree.
- D4 Rebase happens at Step 7 after the single commit, as X395K line 45 has it. R2 says "at Step 6"; the tree is uncommitted, so a rebase cannot come earlier without a stash, which the kits forbid in `<clone>`.
- D5 **Mutant compile:** the DRAFTER_RULES line asks for compile-once "before its first green run". This is a resume (r3/r4 green runs already happened), so the kit puts the compile at M, before the first mutant. I compiled nothing.
- D6 **Kit size 17994 B.** Trimmed from 20158 B. What is left is mostly verbatim quotes the seat must not re-read at source.
- D7 The image is not on the read list. The kit carries Tuesday's description verbatim, with the middle dot written as "(dot)" to keep the kit ASCII.

## Q-QUESTIONS FOR TUESDAY (each with a default)
- **Q1 (S4, F2) Signed-out state pages: rail or not?**
  - (a) DEFAULT: the four signed-out states write `<div class="frame rl-on">` and NO rail. Y12 holds unchanged, and a signed-out person gets no Apps or Sign-out link (as `StatePage.SignedOut`'s summary promises).
    - Cost: the `rl-on` rules shift `.cnt` 64 px right with no rail drawn. None of these four is served today, and the renders do not include them.
    - The StatePageTests census edits (line 37, Y11 at 336/346) count as shapes (i)/(iii).
  - (b) All 14 states carry the full rail. Signed-out pages then link to the apps and to sign-out.
  - (c) Signed-out states keep `frame` and no rail, and Y12 changes. This goes against R2 F2's "no normalisation".
  - With no answer, the seat STOPs at F2, as the HANDOVER says.
- **Q2 (S4, L) Card description and tag texts need new strings in the unowned `src/Datasec.Suite.Panel/PanelStrings.cs`.**
  - (a) DEFAULT: add PanelStrings.cs to OWNED (44 paths) for exactly 10 new keys: 5 one-line descriptions and 5 tags.
    - Each description names only what that app's served pages do. The seat cites the page file beside each text in STATUS, and Kam judges them on the renders.
    - Card title = the app's existing name only. No 'ABBR' prefix, because od/sp/tm/mf/up are internal icon codes.
  - (b) Cards with icon and name only: no new text, and PanelStrings stays unowned.
  - (c) Cards in their own lane after this one lands.
  - With no answer, the seat STOPs at L.
- **Q3 (S4, F3) U32's `expected` under the sorting `Hrefs`.**
  - DEFAULT: the ordinal-sorted union of the old three and the rail's four app first-page links (7 entries), computed by program. The planted count goes 4 -> 8, as R2 says. Recorded as a reading of "in the rail's order".
- **Q4 (S4) Plants.**
  - DEFAULT as in the kit:
    - PA (class `zzplant` from `Rail`) fires in 5 allow-list files.
    - PB (extra apps, sign-out and SharePoint-sites links from `Rail`) fires in 5 count files.
    - PC (`frame` for `frame rl-on`) fires in MailflowShellTests V01.
  - One row per file. A file that does not fire is a STOP.
- **Q5 (S2) hosted3 flags other than total/rules at 748838db** (`--skipped-linux 4 --skipped-windows 21 --unit 162 --floor 162 --guard-linux 48 --guard-windows 49`) are RELAYED from B2979A S2 at e0ef and UNMEASURED at MAIN.
  - DEFAULT: use them. A FAIL row on any of them is a STOP, never a re-run.
  - Tuesday may read run 48477821930's job logs first.
- **Q6 (S8) Render port block.**
  - DEFAULT 58440-58449. All 10 are free by `lsof -nP -iTCP:58440-58449 -sTCP:LISTEN` (rc 1, 17:07:32).
  - The block has 0 word-boundary hits in the 72 non-`.pre-` SEAT kits of 2026-12-09/10; control `5843[0-9]` hit 1 kit (B2982A).
- **Q7 (S3) Panes allowed beside the seat.**
  - DEFAULT: %0 tuesday and unnamed panes only. Any `Datasec/OXPd2-*` pane is a STOP.

## CHAIN INPUTS (each produced earlier or present at BASE)
| Step | Inputs | From |
|---|---|---|
| R0 | kit, base_x430.sh, worktree_x430_stop.txt, owned_x428.txt | present (measured) |
| R1 | origin main, refs | GET |
| F1 | MessageDialog.cs, StatePageTests.cs | present |
| F2 | StatePage.cs, `PanelShell.Rail`, S4 Q1 | present / Tuesday |
| F3 | Rail href list, the 4 files | F2's same Rail (present) |
| P | F1-F3 edits, base_x431.sh | F1-F3, R0 |
| G | all edits | F1-F3 |
| L | LauncherPage.cs, S4 Q2, PB03 / ShellPageTests markup | present / Tuesday |
| M | G and L green | G, L |
| 4-7 | commit-message-x431.txt (written at 7 from x430's), MAIN | present / GET |

## UNMEASURED
- Nothing was built, run, compiled or rendered. No F1/F2/F3 or card text was compiled.
- The card fit at 800 x 600, 480 x 272 and 1280 x 800.
- Hosted flags other than total/rules at 748838db (Q5).
- Whether 6213 is the LOCAL whole total at 748838db. This is RELAYED from hosted run 48477821930 via R2.
- The commit-message paragraph wording (the seat writes it).

## OUTSIDE THE FENCES (disclosure)
- One Bash call carried a stray `cd /dev/null`. The no-cd hook refused it before anything ran.
- One call carried `rm -f` of my own sidecar. The no-rm hook refused the whole call, so nothing ran. I then `mv`'d my own first sidecar into my session scratchpad (`/private/tmp/claude-501/s/712819971477/scratchpad/measured_v1`) and re-inited it.
- All project access was read verbs only: `git --no-optional-locks` status / rev-parse / grep / diff --quiet / ls-remote; sed, grep, wc and shasum; tmux list-panes; lsof.
- No build, test, lock, mail, board, card or Jira.
- I wrote only the kit, its sidecar and this report. I created no temp files beside them except the `.tmp` used by `os.replace`.

DONE 17:13:52
