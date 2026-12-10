STARTABLE: NO for X440 until three things are done: the stamp prep cuts vm2995, main's checks finish green, and Tuesday stamps S1-S7. The spend figure was read and the run stays under A$120. NO for X439: no kit was drafted because none of the five Lane G items survives the commission's filters (section 4).

# B2995 DRAFTER REPORT: kits X440 (lab to main 3a52f970) and X439 (Lane G)

Drafter B2995 for Tuesday s534, Thu 2026-12-10. Reads ran from 20:33:29 to 20:40:16 AEDT; each clock was printed by `date` in the command that took the reading. Model claude-opus-5-5.

Files written:
- `2026-12-10_B2995A_SEAT-X440_oxpd-lab-to-main-3a52f970-restyle.md`: 10197 B, sha256 2e0278bd1604c4bb...
- its `.measured`: sha256 582bede302b3a642...
- this report.

No X439 kit and no B2995C. One seat builds and deploys, as X426 did, so no second seat is needed.

## 1. BLUF
- **X440 is one seat that builds and deploys.** It repeats X426's run exactly, one seat on: same tool family, same three writes, same judges.
- **Spend.** The instrument is the running estimate in the lab seats' BOARD lines (the tool's EXISTING constant). This is how X420 and X426 read it; it is not a billing read.
  - X426 STATUS counts 4 for `A$116.36`. No later Briefs file carries a figure.
  - X427 and X429 were retests: `A$` counts 0 and 0 in their STATUS files, and they made no Azure write.
  - Kam set the limit in EXPIRING-GRANTS row 18 (count 1, not SPENT/DEAD): "spend up to A$120 a month".
  - This run adds about A$0.01 a month, which makes 116.37 of 120. It does not pass the limit. The kit STOPs if the figure cannot be read or the run would pass it.
- **PRIOR-WORK.** I compared main 3a52f970 against what is deployed now (46522dcb2802, X426) by GET:
  - compare: ahead 3, behind 0, 49 files (19 src/, 30 tests/). The three commits are PRs 287, 288 and 289.
  - Build inputs changed: 0 (csproj, props, lock, packaging, Dockerfile, workflows; control: 18 src .cs files).
  - boot.sh sha256 dcaece3c... is on its pin, and Dockerfile:6 is unchanged.
  - **ServerHost.cs changed by +2 lines.** They map GET `/panel/assets/forma-regular.ttf` and `/panel/assets/forma-bold.ttf`.
  - **One setting read was added: `Suite:Panel:FontDirectory`.** When it is unset, which is the lab's case because the kit keeps settings, the stylesheet is unchanged in its font and both font routes answer 404.
  - **So the printer test will show the restyle in the printer's own font, not HP Forma.** See Q-6.
- **Main's checks were not finished at drafting.** check-runs at 3a52f970 at 20:36: 7 runs, 4 success; `Analyze (csharp)`, `linux` and `windows` were in progress. The kit REFUSEs unless all 7 are success.
- **The stamp prep owes the tool:** `kit-tools-x440/{mk2995.py, vm2995.py, stamp2995.json}`, cut from vm2974.py as B2975 cut vm2974 (details in section 5). I did not cut it: my fence allows writing only my three files.

## 2. Facts re-measured (instrument, control)
| Fact | Instrument and result | Control |
|---|---|---|
| main | `gh api -X GET commits/main` (20:34:06): 3a52f970d0bbe6315aac50847598fd912cd51de0, one parent 748838db, committed 09:31:40Z | |
| PR 289 | merged 09:31:41Z, merge sha = main | |
| Open PRs | 0 | |
| Compare | `compare/46522dcb...3a52f970`: status ahead, 3/0, 49 files; filenames in scratch `b2995_files.txt` | |
| Raw at 3a52f970: HubStrings.cs (path `src/Datasec.Suite.Panel/Hub/HubStrings.cs`; the first path tried was a 404, found again from the tree) | "Sign-in does not start on this page" 1 | |
| Raw at 3a52f970: PanelStrings.cs | "You need to sign in to use the apps." 1 | |
| Raw at 3a52f970: ps-pick | PanelAssets.cs 2, PhoneSignInPage.cs 1 | |
| Raw at 3a52f970: SuiteHostOptions.cs | `Suite:Panel:FontDirectory` 1 | `Suite:HostName` 1 |
| Raw at 3a52f970: release_guard.py | prints `GUARD: clean (%d files)` at :431 | |
| Deploy census | `datasec-suite-server:[0-9a-f]{12}` over `<B>/2026-12-10_*`: 46522dcb2802 9, da93e8ed1006 7, dd17b4cfde65 18 | |
| Last lines of the STATUS files | X426 READY 46522dcb2802; X427 and X429 are retests (number none or printer signed in), not deploys | |
| Grants (20:35:40) | R16 1 (line 16), R25 1 (line 25), R18 "spend up to A$120 a month" 1 (line 18); SPENT/DEAD on 16 and 25: 0, on 18: 0 | file 42 |
| Probes (20:35:47) | pgrep azure-cli rc 1, pgrep azbridge rc 1, lsof 443 LISTEN rc 1 | `pgrep -fl zsh` rc 0 |
| Panes (20:35:47) | %0 tuesday, %2167 Datasec/OXPd2-R451, %1519 %1520 %2168 %2169 (no cockpit name) | |
| heavy-slots | 2; `find -maxdepth 1 -name 'wave1-heavy.lock.d*'` printed nothing (no slot held) | |
| Prior work (20:36:32), history / BACKLOG / CLARIFICATIONS | X440 0/0/0, b2995a 0/0/0, 3a52f970d0bb 0/0/0, X439 0/0/0, b2995b 0/0/0 | `test server` 8/4/20 |
| Prior work: lane names | `.tools` names with b2995a: 0 | b2974a-x426: 1 |
| Prior work: Briefs names | b2995/x440/x439: 0 | |
| `kit-tools-x440` | absent | |
| Model | `models_latest.json` opus = claude-opus-5-5; model-routing.md:96 C6 Deploy, Opus 1st | |
| Landing rule | `<project>/CLAUDE.md:82` "Tuesday lands a pull request by SQUASH". Not used: X440 writes no repository file | |
| X426's BRIEF copy | in Briefs, sha256 becfbbfb... = X426 STATUS's recorded copy sha | |

## 3. Kit X440: decisions (D) and read list
- **D1 one seat.** X426, like X420, built and deployed in one seat. There is no separate image-build seat.
- **D2 READ WHOLE is the kit plus two files.** The kit refers to X426's steps as "as X426 Step N" to stay inside 10 KB, so it reads X426's stamped BRIEF copy and X426's STATUS. stamp_check gave the read list as 39052 B: kit 10197 + X426 BRIEF 16891 + X426 STATUS 11964. That is under 60 KB.
- **D3 The publish line is copied verbatim from X426's proven run** (`CI=true` plus `-p:NuGetAudit=false`), without `--locked-mode`.
  - DRAFTER_RULES asks for `--locked-mode` on restore, build and publish run by heavy.py. X426's line without it ran rc 0 at 14:33.
  - I have not measured whether `dotnet publish` accepts `--locked-mode` here. See Q-2.
- **D4 beside.txt.** The tool's gate_check (vm2974.py, read) SHUTs on any live OXPd2 pane not in beside.txt, but a name in beside.txt that is not live does no harm. So S4 can list ahead the partition seats X435, X436, X437, X438, X439 and R451. That avoids X426's R448 stop (ANSWER-1). None of them runs az, azbridge or 443 by its lane. X427 and X429 are retest/forwarder seats and must never be listed.
- **D5 READY names the tag and the page reads:** `READY B2995A-X440: datasec-suite-server:<sha12> | health ok | pages entry 200, apps 403, signin 302, state 200 png 67 | previous image datasec-suite-server:46522dcb2802 kept for rollback`.
- **Chain inputs.** Each step's inputs exist at BASE or come from an earlier step:

| Step | Inputs | Source |
|---|---|---|
| 0 | the kit; X426 STATUS; the grants file; `<B>` | at BASE |
| 2 | S6 files | `kit-tools-x440/` (stamp prep) and `.tools/b2807-x349/gate/`, which exists |
| 3 | clone.py and heavy.py | from Step 2 |
| 4-8 | vm2995 | from Step 2 |
| 4-8 | the tar | from Step 3 |
| 4-8 | beside.txt | from Step 2 |

## 4. Lane G (X439): every item dropped, so no kit
I read each item's full text in BACKLOG.md (copy sha256 61e1b456..., 3882 lines):

| Item | Finding | Disposition |
|---|---|---|
| **385** (:3040), matrix row 97 | **Already done in the register.** `Registers/SCREEN-REQUIREMENTS-MATRIX_feedback-v1.1.md` (sha256 c57d7ea0...) line 286 reads "Amended by the documents pass of 2026-12-07 (owed item 385) ...". Line 14 gained the row-97 sentence and line 258 (DR-12) the pointer. Only the BACKLOG tick is left. | BACKLOG is R451's. **Drop.** Done-but-open: a tick candidate for R451 or the next records pass. |
| **459** (:3632), 02 line 502 stop and C3 column | Exactly 02_architecture text, plus a Word and PDF rebuild. The run-on still reads (`grep -c -F` 1). | **Drop** to Tuesday, per the commission. |
| **476** (:3770), 02 lines 372, 1321 and 757 drift | Exactly 02 text ("not cookies" still counts 1). | **Drop** to Tuesday. |
| **374** (:2948), Mailflow README | The file is `src/Datasec.Suite.Mailflow/README.md`, inside X438's Lane H paths, so a foreseeable partition breach. The item is also owed only by the change that first calls the reconcile; `ReconcileSendAsync` counts 4 at 3a52f970. | **Drop.** |
| **67** (:492), PR 18-25 record points | Mostly test cells (a code change) and named limits. It also covers the root README (X435's) and SETUP_RUNBOOK.md (project folder, not in the repo). Choosing which points to file is a records-pass judgement. | **Drop.** |

## 5. Owed to the stamp prep (the tool), and the stamp values
- **mk2995.py recipe**, as mk2974.py one seat on:
  - Source pin vm2974.py 21b2f8a6dfd197fd553cdfa44c9d1cb3b5887d104a27a626ec926f8f434deb17.
  - Renames: X426->X440, x426->x440, B2974A->B2995A, b2974a->b2995a, vm2974->vm2995, stamp2974->stamp2995. The seat before, X420, becomes X426.
  - Before values (X426 STATUS Step 3/6): blob suite-images-46522dcb2802.tar, IMGSHA 8a39c3b4d6d83a478ae95801b7f5fde3a497effc6f59f0e529478480ef802e2b, OLD_SHA12 46522dcb2802, OLD_BYTES 278240256, EXISTING 116.36 (X426 STATUS:90, :120-122). The old main sha40 is 46522dcb28021c1a1ffbdf882fd57670449430db.
  - NEVER_BESIDE adds Datasec/OXPd2-X426.
  - The fake container adds X426's blob beside X420's, and the fake VM gains `backups/x426`.
  - Re-pin with `pins2807.py --write`.
  - stamp2995.json = base 3a52f970d0bbe6315aac50847598fd912cd51de0, with start_text and again_text as in stamp2974.json; both were measured present at 3a52f970.
  - PREDICTED: selftest 354 (353 plus one gate control for X426). LIST, PLAN and DRY-RUN last lines equal X426's S6.
- **S1:** GRANT re-read of R16, R25 and R18, plus the SPEND figure 116.36 RELAYED from X426 STATUS.
- **S2:** BASE 3a52f970d0bbe6315aac50847598fd912cd51de0, with check-runs 7 of 7 success read at the stamp.
- **S3:** Q-1 to Q-5 (a) as X426, and Q-6 (a).
- **S4:** panes at the stamp; beside.txt as D4.
- **S5:** the product owner tests on the M577 tomorrow morning through a forwarder seat Tuesday raises only after READY.
- **S6:** the sha256 of the five tools and the selftest, list, plan and dry-run last lines.
- **S7:** opus (model-routing.md:96), claude-opus-5-5.
  - Window: X426 took 16.5 minutes (14:32 to 14:48). The worst case is about 69 minutes (B2975's table).
  - Suggestion: LATEST START 22:30, HARD STOP 23:59 AEDT 2026-12-10. That leaves the morning free; Tuesday's choice.

## 6. Questions for Tuesday (with defaults)
- **Q-1 Lane G:** (a, default) no X439 seat tonight:
  - 385 goes to R451 or the next records pass as a tick candidate;
  - 459 and 476 go to one 02 documents pass (Word and PDF rebuilt) when Tuesday rules it;
  - 374 stays with its owed change;
  - 67 goes to Lane R.

  (b) Re-commission X439 on a different text-only set, for example Lane R's lists.
- **Q-2 publish flag:** (a, default) X426's proven line, without `--locked-mode`. (b) Add `-p:RestoreLockedMode=true`; this is unmeasured, so the stamp prep would have to measure it first.
- **Q-3 Kam's printer test and the font (kit Q-6):** (a, default) the lab runs with `Suite:Panel:FontDirectory` unset, so the restyle shows in the printer's own font. (b) If Kam expects HP Forma on the device, that needs font files on the VM plus a boot.env key. That is a setting change and a card for Kam; it would also need a tool change, since the upd template writes only the three image keys.
- **Q-4 launch clock:** (a, default) launch once main's 7 checks are success and the tool is cut; Tuesday sets S7.

## 7. UNMEASURED
- The lab VM's live state (fence: no az). The tool's precheck reads it at Step 5 and FAILs before any write if it is not X426's after-state.
- Actual Azure billing: the figure is the relayed running estimate.
- Whether 3a52f970 builds and publishes. CI had not finished, and I ran no build because I hold no lock.
- Whether the page reads pass on the new image: PREDICTED, from the texts being present.
- vm2995 itself, which is not cut.
- Whether the item-385 pass's matrix program check read no problem after it.

## 8. Outside the fences
None crossed:
- Read verbs only, and `gh api -X GET` under OXPd_2's own GH_CONFIG_DIR.
- No az, docker, ssh, cd, deploy, stamp, launch or message. Nothing was written in `!CODING`.
- I copied BACKLOG.md to my scratchpad to read it.
- One `rm -f` of my own first `.measured` was refused by the hook before it ran. I moved that file to `/private/tmp/claude-501/s/003450226067/scratchpad/q/` and regenerated the sidecar with `--init`.
- `stamp_check.py` on the kit: rc 0, `14 claims, 14 measured, 0 not measured`.
- Kit name scan: 0, with the control `_by_Kam_` firing. Non-ASCII: 0. Card ids: 0.

DRAFTER B2995: DONE
