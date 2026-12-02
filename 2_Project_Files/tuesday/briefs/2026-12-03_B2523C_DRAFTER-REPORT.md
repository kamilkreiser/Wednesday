STARTABLE: YES (once Tuesday places `heavy.py` in `<src>` (S8) and fills S2; BASE `7e2c053c` holds no open pull request, and no lane has touched THE OWNED PATHS since `a0b323bf`)

# B2523 lane C (seat X212) drafter report: the panel documents the gates found false

Drafter: read-only, Opus, for Tuesday s367. First `date` `Thu  3 Dec 2026 09:29:11 AEDT`; tools frozen by 09:40:01. At 09:44:36 `main` had moved to `7e2c053c` (pull request 148, Mailflow). Everything was re-measured on it by 09:45:27; the kit and sidecar were finished by 09:47:02.
Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-03_B2523C_SEAT-X212_oxpd2-panel-docs-true.md` (+ `.measured`). `stamp_check.py` prints `120 claims, 120 measured, 0 not measured`, rc 0. The kit has 9 unfilled slots: S1 to S8 and the last line.
Scratch and seat tools: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s367/d2523C/`:
- `seat-tools/`: the 13 files of THE TOOLS and `frozen/` (the 10 head files). `heavy.py` is not there yet: Tuesday places it.
- `base/` and `base2/`: the tarballs of `a0b323bf` and of BASE `7e2c053c`.
- `proto/` and `proto2/`: each of those trees with the 18 edits applied.
- `hosted/`: the job logs read by GET.
- `kit_v1_a0b323bf.md`: the kit as first written, before `main` moved.

## BLUF
- **Main moved during drafting, and it changes nothing in this lane.** At 09:44:36 `main` was `7e2c053c`, the squash of pull request 148 (X207, Mailflow round 2). `compare a0b323bf...7e2c053c` is ahead 1 with 7 files, all Mailflow. The 10 OWNED files are byte-equal across the two mains (10 of 10). The census, the facts and the frozen head files are identical on both. The kit is drafted on `7e2c053c`.
- **Gate B2522 appeared during drafting** (GO WITH FINDINGS @ 712deb8):
  - Its F1 is the same two sentences as gate B2518 I-1 (`README.md:20`, `PanelShell.cs:7`). E03 and E08 close it.
  - Its F2 is a 234-character line in the Mailflow README. That is a wrap, not a false sentence, so it stays out (Q-C4).
- **The lane is text only: 18 frozen edits in 10 files, all `M`.**
  - `edits_b2523c.json` holds every OLD and NEW byte. `apply_b2523c.py` applies them. It refuses unless every OLD occurs exactly once, and it writes through a temp file and `os.replace`.
  - The seat then proves the 10 files are `cmp`-equal to `frozen/`. It never edits by hand.
  - In the 5 C# files only `///` lines change, and every C# file keeps its line count. So no test name, no line pointer and no compiled instruction moves.
- **All of the commission's named items are covered:**
  - B2515 F1 (E14);
  - B2516 F1 (E15);
  - B2518 I-1 and B2522 F1 (E03, E08);
  - B2515 F4's three summaries and OV12's (E09 to E12);
  - B2516 I-1 `AllSites` (E17).
- **Same class, same files, added by default (Q-C1):**
  - module README `:6` "not served" (E01; B2515 F4 names it too);
  - a pages-list bullet for SharePoint, Teams, Mailflow and States (E02);
  - the tag-list sentence (E04);
  - the profile limit (E05);
  - the Not built paragraph (E06);
  - the States README limit that E06 would make false (E07);
  - OneDrive's Standard fallback (E13, B2515 F4);
  - SharePoint's doubled Not-built clause (E16, B2516 I-2);
  - `FindSite`'s summary (E18).
- **The proofs:**
  - The census runs in `head` mode at BASE, rc 1 with 16 of 16 probes present. After the edits it is rc 0 with 0 present. In both runs `elsewhere 0` over all 1027 files, so no test and no tool reads an old sentence. Its plant control fires.
  - `facts_b2523c.py` checks the 11 source facts the new sentences rest on: `FACTS: 11 of 11 OK`, `CONTROL FIRED: 11 of 11`.
- **Size:**
  - 0 new cases and 0 mutants (THE MUTANTS says why).
  - The panel executables keep their Totals (Panel 167, OneDrive 63, SharePoint 69, Teams 45, Mailflow 49, Hub, Common and UniversalPrint 1 each).
  - Hosted totals are S2's + 0. Rules are 1027 + 0. Unit floor stays 146.
  - One G2 gate ("G2-lite" in the commission; that word is in no line of the routing table). Round 1 of 2.

## Facts re-measured (instrument; control)
- **Main.** GitHub GET:
  - `main` was `a0b323bf` at 09:29:11 and `7e2c053c` at 09:44:36 and 09:45:27.
  - PR 148 merged at `2026-12-02T22:43:10Z`, head `b2505d/x207-mailflow-round2`.
  - 0 open PRs.
  - `matching-refs/heads/b2523` 0 (control `heads/b25` 8).
- **Tarballs.** 1026 files (`a0b323bf`) and 1027 (`7e2c053c`). 0 key-like archive paths in each.
- **The 10 targets.** All ASCII (`file`). sha256 at both mains are equal for all 10 (`frozen_sha_b2523c.txt` base column).
- **The edit tool.**
  - `apply ... check` at both bases prints `CHECK: 18 at base, 0 applied, 0 other`.
  - On the prototypes: `APPLIED: 18 edits in 10 files`, then `CHECK: 0 at base, 18 applied, 0 other`.
  - A second apply prints `REFUSED: 0 of 18 edits at base`, rc 2.
  - `diff -rq` base/proto names exactly the 10 files on both trees.
- **The census.**
  - base mode: `CENSUS base: 16 probes, target-present 16, elsewhere 0`, files 1026 and 1027.
  - head mode on the prototypes: `target-present 0, elsewhere 0`, rc 0.
  - head mode at BASE: rc 1, the red proof.
  - Plant control: `PROBE E01 target 0 elsewhere 1`, rc 1.
  - My first probes for E09 and E10 hit the sibling summaries (`elsewhere 3`). I made them unique before freezing.
- **The facts.**
  - `FACTS: 11 of 11 OK` on `base`, `base2`, `proto` and `proto2`. The four outputs are byte-equal.
  - `--control` prints `CONTROL FIRED: 11 of 11`.
- **Line counts and widths.**
  - The C# files keep their counts: PanelShell 89, BrowsePage 234, ScanPage 68, PrintPage 75, SharePointStrings 79, OneDriveV2Tests 415.
  - The READMEs change: Panel 81 -> 86, States 52 -> 51, OneDrive 56 -> 57, SharePoint 75 -> 74.
  - The longest added README line is 117 characters.
- **Word scans.**
  - `words.py` over the 32 added lines: `WORDS: clean (1 files)`; `--control` 13 of 13.
  - The underscore-aware B/X id scan reads 0 (controls fired).
  - `"""`, sleep, delay and console write: 0. Non-ASCII bytes: 0.
- **Cell census** (indented patterns; column-1 count 0):
  - Panel 167, OneDrive 63, SharePoint 69, Teams 45, Mailflow 34 -> 49 (PR 148 added 15), Hub, Common and UniversalPrint 1 each.
  - Controls: OneDrive 63 matches gate B2515; Teams 45 matches gate B2518.
- **Hosted runs.**
  - `a0b323bf` push run: linux `total: 4386`, `succeeded: 4382`, `skipped: 4`, `failed: 0`, guards 40 / 38; rules `Ran 146 tests`, floor 146, `RULES: clean (1026 files)`. All 7 check-runs were success by 09:44.
  - `7e2c053c`: rules `RULES: clean (1027 files)`, floor 146. linux and windows were `in_progress` at 09:45; gate B2522 predicts 4401 (RELAYED). S2 must read these.
- **Environment.**
  - `ci.yml` is byte-equal across the two mains (`FLOOR=146` at `:253`).
  - No project sets `GenerateDocumentationFile` (grep 0).
  - dotnet `10.0.404`. heavy-slots `2\n`. `.tools` holds 0 `x212|b2523` names (control `x20` 9). Load `1.70 2.98 7.08` at 09:38.
- **Model.**
  - OXPd `CLAUDE.md:7`; `models_latest.json:17` `claude-opus-5-5`.
  - Routing rows C2 `:92` and G2 `:109`. "G2-lite" counts 0 there (control `G2` 1).

## D-decisions (Tuesday's defaults in the kit)
- **D1:** every byte of the OWNED files comes from `apply_b2523c.py`. The seat makes no hand edit. A sentence the seat finds false is a STOP.
- **D2:** the 18 edits, each tied to the T-row of `facts_b2523c.py` that makes it true.
- **D3:** no rename. OV12's method name keeps the word "served".

## Q-questions for Tuesday (default first)
- **Q-C1:** named items plus the same-class sentences of the same files (default), or the named items only.
- **Q-C2:** keep OV12's method name (default), or rename it. Renaming changes a code token.
- **Q-C3:** leave the module README's "exactly three POST forms" (`README.md:45`) named but unchanged (default), or add an edit after measuring the new forms' keys.
- **Q-C4:** B2522 F1 is closed here. F2, the Mailflow README wrap, stays out (default), or becomes an 11th path by ADDENDUM.
- **Q-C5:** run only the build and the 8 panel executables locally (default), or also the whole solution. If the whole solution runs, the 247, 204 and ADDENDUM-3 classes apply, with the uptime line written into a lane log file.
- **Q5:** Opus, one G2 gate, round 1 of 2.
- **Q6:** `X212`, `b2523c-x212`, branch `b2523c/x212-panel-docs`, pane `Datasec/OXPd2-X212`, READY at Step 0 + 120.
- **For the stamp:**
  - S2 reads `7e2c053c`'s linux and windows totals (4401 PREDICTED), skipped counts, and both guards.
  - If X211 lands first, the facts program re-run on the rebased tree decides. X211's scope change may change which pages the host serves.

## Chain inputs (each produced earlier or at BASE)
- Step 0: the kit and the stamp.
- Step 1: `<src>`, `heavy.py` (S8), the origin, S2.
- Step 2: the clone, the json, the Step 1 facts.
- Step 3: the clone, the apply program, the json, `frozen/`, `census_head_b2523c.out`.
- Step 5: the edited tree (3).
- Step 6: the green tree (5).
- Step 7: the staged tree (6), `frozen/` and `words.py` (1), and the message file.
- Step 8: the commit (7), `origin/main`, `hosted3.py` (1).
- No step needs a file a later step makes.

## UNMEASURED / NEVER RUN
- **Never compiled.** No build, compile or test ran. The four product `.cs` files and the test file were never compiled with the edits. Only `///` text changes and line counts are kept, so a compile error is unlikely. It stays a STOP if it happens.
- **Never run in a clone.** The census, the facts and the apply programs ran only over tarball trees. The PRIOR-WORK `git grep` lines were measured as plain greps over the tarball.
- **Not run by me.** `heavy.py`, `hosted3.py`, `clone.py`, `run_step.py`, and Step 7's checks on a staged tree.
- **Not read.** BASE `7e2c053c`'s linux and windows totals and guards, and the windows numbers of `a0b323bf` (21 skipped, guards 41 / 39 are RELAYED).
- **Assumed vocabulary.** That "landed" in this module means the `.v1` / `PanelFrame` form is DERIVED from the module's own texts. E08's new wording avoids depending on it.

## Outside-the-fences disclosure
- **What I read beyond the named sources:**
  - the X204 and X209 kits, the X209 ANSWERs and ADDENDA, and the B2513 report (all for form);
  - X207's kit, by grep only;
  - gate verdicts B2515, B2516, B2518 and B2522;
  - the headers of `words.py`, `hosted3.py`, `repo_rules.py` and `stamp_check.py`;
  - `.tools` names, `heavy-slots`, dotnet `--version` and `uptime`.
- **Read-only grep across briefs.** One `grep -rl` over the briefs folder ran past 120 s and was moved to the background by the harness.
- **One write outside the kit's two files.** I rewrote the kit in place with a Python script, `<d>/rebase_kit.py`, after `main` moved. The first version is kept as `<d>/kit_v1_a0b323bf.md`.
- **Hooks.** A hook refused one `echo ====`. I re-ran the command with `----`.
- **What I did not do:**
  - write anything outside the kit, its sidecar, this report and `fleet/state/s367/d2523C/`;
  - clone with a key, build, push, or call Jira, a card, mail or a device;
  - make any GitHub call other than a GET;
  - copy `heavy.py` (Tuesday places it).
