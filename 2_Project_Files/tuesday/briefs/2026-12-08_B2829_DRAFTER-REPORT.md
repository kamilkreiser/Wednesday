STARTABLE: YES, after the stamp. Pull request 244 landed while I drafted: GET at 21:44:51 printed merged `true`, merge commit 36cfa7e3cb2cbde91e35959dae5dc8c9e288d62f, and main by GET equals it. At 21:37:25 the same read printed `false`, with main at 082de15a.

# B2829 drafter report (Tuesday s487, Tue 2026-12-08; drafter clocks by `date`: 21:37:25 first read, 21:45:55 last measure)

## BLUF
- **Kit:** `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-08_B2829A_SEAT-X366_oxpd2-pr242-redesign-build.md`
  - 12857 bytes, sha256 5b37f90c7347506fb0a56fa812b6b67c372cfc006026f6144741b932114bca93.
  - Sidecar `.measured`: 21 claims, 21 measured; `stamp_check.py` rc 0.
  - It is ONE kit, not split. It is about 2.9 KB over the 10 KB band, because it carries six DESIGN CORRECTIONS that a seat could not start without. B2822A was over by about the same, for the same kind of reason.
- **Trial merge:** I merged 242 into 36cfa7e3 with `git merge-tree --write-tree`, in MY scratch clone only (never the project's checkout). It was clean, tree 293ad1a8. That tree is the same as the one from 242 merged with 244's head a9183589. `git diff pr/244 36cfa7e3` is empty: the squash kept 244's tree.
- **Main finding: DESIGN.md as written would fail four of the repo's own tests.** The kit corrects it with C1-C6, each MEASURED at the trial tree:
  - **C1, where the new part goes.** `ShellFrameTests.F06` pins `PanelStyle.Legacy` LAST in the stylesheet. So the new part goes between Shell and Legacy, not after Legacy as DESIGN G1 says. The new selectors still outrank `.v1 *` by specificity (DERIVED; the render check proves it).
  - **C2, `transparent`.** `PageRuleTests.R03` refuses the word `transparent` anywhere in the stylesheet (`StyleWords`, line 13). My Python port of `StyleFindings` on `redesign.css` found exactly 1 finding, `transparent`; the control fired with 2. Fix: `background: none` on `.ps-num`.
  - **C3, `svg` and `alt`.** `PageScan.Tags` allows neither `svg` nor `alt` (`PageScan.cs` lines 17-25). The mocks carry both: 1 each in m1, m2, m4 and the waiting page. Fix: the badges are drawn by CSS only.
  - **C4, the two phone texts.** `HubPageTests.H16` requires every text to be distinct, so P-W2's two "Start again at the printer." values become ONE new key. H16's count goes from 65 to 66.
  - **C5, the class checks.** Both `Undefined` helpers must also read the new part.
  - **C6, the live ended page.** `RenderEnded` is also the LIVE typed-code flow's ended page (Declined, Expired, Refused), called from `PanelPhoneSignIn.cs:499` and `:539` at 36cfa7e3 (grep -n). It is in scope by DESIGN G2. Server cells assert its words, not its markup (C06, `Assert.Contains(text, ...)`).
- **CSS reach, at 36cfa7e3:**
  - No rule in `PanelStyle.cs` uses a `.ps`/`.ph` class. The grep returned rc 1, and its control `\.(pad|card)` counted 6.
  - No `src` class attribute holds a `ps`/`ph` token. The grep returned rc 1, and the control with `pad` fired on 2 files.
  - **Pages whose look changes:** the seven sign-in screens. On the printer: `RenderLinkWaiting`, `RenderMatch` and `RenderEnded` with all 4 ends. On the phone: `RenderLink`, `RenderNumber`, `RenderEnded` and `RenderNotFinished`.
  - Nothing outside the phone sign-in set changes, so no STOP for Kam.

## Read list
About 139 KB, measured by `wc -c` on the files and named ranges at 293ad1a8:
- kit: 12857
- `CLAUDE.md`: 12166
- DESIGN.md: 19095
- repo ranges: 80487
- gate headers (lines 1-40 of five tools): 14724

This is under the 250 KB cap.

**Fit (DERIVED):** the two largest reads are the test files, 23 KB and 10 KB. The work is about the size of X354's own build of 242 (759 insertions). The kit carries the 70% and 75% context band and the HANDOVER form.

## Owned paths
11 paths, listed in `fleet/state/s487/d2829/kit-tools/owned_x366.txt` (2 A, 9 M):
- 242's eight paths;
- `PanelStyle.cs`, `PanelAssets.cs` and `src/Datasec.Suite.Panel/README.md`.

`PageScan.cs`, `ShellFrameTests.cs`, `PageRuleTests.cs`, `panel.js` and any Server file are a STOP. Known stale doc, not folded: F06's summary still says "three parts".

## Partition
Run with `fleet/state/s487/d2829/partition2829.py`; output in `partition2829.out`.
- **X357 (L3b):** 0 shared paths with its 7. X357 never edits a Panel file. rc 0.
- **PR 244:** 3 shared paths (`PhoneSignInPage.cs`, Hub `README.md`, `PhoneSignInPageTests.cs`). These are ORDERED, not a conflict: 244 has landed and the merge brings it in.
- **Control:** I planted `src/Datasec.Suite.Server/Oxpd1/PanelPhoneSignIn.cs`. It printed `SHARED 1`, rc 1, so it FIRED.
- **Note:** X357 starts only after L2 lands, so its route cells will be written against this round's markup (ordered).

## Gate tier
G1 code-only, with a render check (visual). The round adds a stylesheet part, classes and markup. It adds no route, no parameter and no token path. The look is the deliverable, so renders, the six DESIGN gate checks and a before/after PDF are required.

## READY line
`READY B2829A-X366: <sha40>`. It matches `"READY B"[0-9]*` in `tuesday/tools/status_watch.sh:56`.

## Questions with defaults (none needs Kam)
- **Q1:** bring main in with a merge commit, no force push (B2822A's recipe). The commission's word was "re-base".
- **Q2:** CSS-only badges. Widening `PageScan` to allow `svg` would be a new card for Kam.
- **Q3:** the typed-code ended pages take the new look, per DESIGN G2 and the approval as drawn.
- **Q4:** a real phone scanning the 90 px QR, and the M577 browser: UNMEASURED, left to the later device lane.

**For Tuesday:** X362 (kit B2822A) is superseded by this kit. Do not launch both. They own the same branch.

## Tools (S6, `fleet/state/s487/d2829/kit-tools/`, sha256)
- clone.py 6dc83945...
- commit-message-x366.txt c3366b58a6cd3a1920ec42a3a475c51cba4a8895eb95b3b2423abb7c53bfadc8. `words.py` reads it: `WORDS: clean`, and its control printed `CONTROL FIRED: 13 of 13`.
- heavy.py df9add82...
- hosted3.py 969fe376...
- measure.html 0bab6e54...
- mutants_c3.py 08e43be7...
- owned_x366.txt f597415f161287d299b358e3a30aec9663fa8ebdbdcd7d9e515ea030da1c09dc
- pages.txt 9f0392a8...
- qrread.swift d5904118...
- redesign.css 322e0a67... (equal to DESIGN.md's stated sha)
- render-Program.cs a00f3655da3e46009e72b31bf2fcd64c2fc6e847710f0501f93c90f985a4eede
- render-RenderTool.csproj 7b56de38...
- render.sh 97cf696e...
- words.py 1863886b...

All are `cp -n` copies of the d2822 and d2823 files, equal by `cmp`, except three:
- `render-Program.cs` adds one line, the `p4-expired-*` pages;
- `owned_x366.txt` and the commit message are new.

## Never run
- No build, compile, test, mutant, render of the repo, or PDF.
- The C# texts of P10-P13 and L06 are not written.
- The CSS-only badges are not drawn.
- Whether `background: none` gives `rgba(0, 0, 0, 0)` in Chrome is PREDICTED.
- The specificity claim in C1 is DERIVED.
- The repo_rules +2 and the "P09 only red" are PREDICTED.
- The hosted flags are RELAYED from B2822A.

## Outside the fences
- **Written:**
  - the kit, its `.measured` file and this report;
  - scratch under `fleet/state/s487/d2829/`: an `https` scratch clone (push URL invalid; fetched with gh as the credential helper under OXPd's `GH_CONFIG_DIR`), `kit-tools/`, `partition2829.py` and its outputs, `pr244_files.txt`, `stylefind.py` and its control, `PageRuleTests.cs` (a copy for the port), and the first sidecar, quarantined.
- **Read only:** `gh api -X GET`; `swift qrread.swift` on B2823's PNGs.
- **Not run:** no az; no HTTP to any hosted host; no write in `!CODING`.
- **Hooks:** they refused a `cd`, a `====` separator and an unscoped `find`; each was re-issued in the allowed form.
- **The deploy key is not reachable from this shell.** `ssh ls-remote` failed with "Repository not found", so I cloned over https.
