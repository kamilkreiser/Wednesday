STARTABLE: YES WITH three kits, each stamp-ready but for its Stamp slots, its Q-answers (one wording question for Tuesday: Q-F2-1) and a compile that has not been run (no drafter can build)

# Drafter report B2544F (lane F: today's OXPd gate minors), Tuesday s371

Drafter: read-only, Opus 5.5. The first `date` printed `Thu  3 Dec 2026 15:39:30 AEDT`; the last before this report printed `16:02:48 AEDT`. Scratch: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s371/d2544F/` (`<d>`).

## BLUF
- **Kit F1** `2026-12-03_B2544F1_SEAT-X223_oxpd2-devicecode-minors.md` covers gate B2537B's M1, M2 and M3 on X217's device code. It changes 4 files, adds 4 test cases and has 3 mutants. Gate: G1. M1 is code: the read buffer is now cleared on a cancel too. M2 is text: the README names the byte copy and the strings. M3 is a pin: a cell decides the published `Refused` rule. M4 goes to the host-wiring gate, as the commission says.
- **Kit F2** `2026-12-03_B2544F2_SEAT-X224_oxpd2-up-minors.md` covers gate B2543's F1, F2 and F3 on X214's IPP vocabulary, plus gate B2540's m2 on X216's leave sentence. It changes 8 files, adds 17 test cases and has 9 mutants in 2 suites. Gate: G1. m1 goes to lane U6, as the commission says.
- **Kit F3** `2026-12-03_B2544F3_SEAT-X225_oxpd2-server-docs-minors.md` covers gate B2542's m-1 (the Server README settings table) and gate B2525's F7 (the PanelRoutes summary). It is text only: 2 files, a census instead of cells. Gate: G2. m-2 asks for no fix (records only).
- **Not in lane F, waiting for X220's landing:** panel-docs round 3 (the module README's "Not built ... the Universal Print pages") and gate B2525's F8 (the Panel README E01 and `BrowsePage.cs` E09, which are X220's paths). F7 touches only `src/Datasec.Suite.Server/**`, so I drafted it into F3, as the commission allows.
- **Seat numbers:** lane K took X222 (its kit `2026-12-03_B2544K1_SEAT-X222_*` now exists), so these kits are X223, X224 and X225. The R numbers belong to lane R.

## How the work is grouped (commission line 23)
- **F1:** one folder pair, `Identity.Entra/DeviceCode`. It is on a security surface (sign-in credential bytes), so it gets a G1 gate.
- **F2:** all Universal Print, in two disjoint folders (`UniversalPrint/Ipp` with its test root, and `Panel/Apps/UniversalPrint` with its tests). Size M. F2 is on the clear-text document-fetch rule, so it gets a G1 gate. Q-F2-4 offers a split.
- **F3:** `src/Datasec.Suite.Server/**` only, text only, G2.
- **Paths are disjoint** from X219, X220 and X221, from each other, and from lane K's kit X222. I checked with `<d>/partition.py` and a `comm` of X222's 21 named paths: 0 everywhere, and every control fired.
- **One folder-level note:** three of F2's paths sit under `src/Datasec.Suite.Panel/`, where X220 owns the module README. They are in the sibling `Apps/UniversalPrint/` folder, which X220 does not own.

## Facts I re-measured (instrument; each count has a control)
- **OXPd `main`** is `7618be4a72fc65490a870514d7034c66f4e7b256`. I read it with `gh api -X GET .../git/ref/heads/main` at 15:40:12 and again at 15:50:05, so it has not moved. Open pull requests: 0. `matching-refs/heads/b2544` gave 0 rows (control `b25`: 20).
- **Tarball of BASE:** 1081 files, which equals the commission's `RULES: clean (1081 files)`. 0 archive paths match certificates, keys, `.key` or `.pem`.
- **Live panes** at 15:50:05: `Datasec/OXPd2-X219`, `X220` and `X221`, plus NexusAI-N216 and MPS-M186.
- **`.tools/`** holds 0 names matching `x22[2-9]|b2544`. Control `x2[0-9]`: 16 at 15:50:05, 20 at 16:00.
- **Every frozen change was made by the drafter's own program over a copy of BASE.**
  - Re-run over a fresh copy, the result is byte-equal (`diff -rq` empty, for all 3 kits).
  - The sha256 tables in the kits come from those runs.
  - Outputs are in `<d>/out/apply-f{1,2,3}.out`.
- **Mutants:** every OLD occurs once in the prototype (`MUTCHECK: 3 of 3` and `9 of 9`). `mutants_c3.py --list` printed `LIST: 3 mutants, 1 suites, 2 cells` and `LIST: 9 mutants, 2 suites, 3 cells`. Each mutant's exact diff is printed in its kit and in `<d>/out/mutcheck-f{1,2}.out`.
- **Added lines** (143, 79 and 5): `words.py` printed `WORDS: clean` for each (`--control`: `CONTROL FIRED: 13 of 13`). Underscore-aware id scan: 0 (control 2). Also 0 for hex literals, for bytes outside ASCII and for `Thread.Sleep`, `Task.Delay`, `Console.Write` and `"""`.
- **F3 census:** at BASE `CHECK: 3 at base, 0 applied, 0 other` (rc 0); at the head `0, 3, 0` (rc 0). The plant control printed `CHECK: 0 at base, 2 applied, 1 other` (rc 1, fired).
- **`stamp_check.py <kit>` exits 0 for all three kits:** 135 of 135, 107 of 107 and 75 of 75 claims measured.
  - The sidecar lines were filled by `<d>/fill_measured.py`, which counts each literal with grep `-c -F` semantics over a named corpus.
  - The literals it could not find (31, 25 and 14) were measured by hand: `awk 'NR==n'` pointers, the tool outputs in `<d>/out/`, and the gh reads.
  - Some auto lines count a common word (for example `Refused`, `apply`) in the first corpus file that holds it. Those lines are weak but true. Spot-measure any five.

## D-decisions (mine as drafter; each is a Q in its kit with a default)
- **D-1 (F1, M1):** add a specific `catch (OperationCanceledException) { ZeroMemory; throw; }`, not the gate's "widen the filter". Widening would turn a cancel into `TransportFailed`; mutant `mCancelAsTransport` is exactly that shape, and the kit expects it to go red.
- **D-2 (F1, DC16):** the cell cancels from below the code, not by the caller. A caller cancel fires `WaitAsync`'s callbacks inline while the read is unwinding: a race a cell must not hold (DERIVED). The caller's path is named under OUTSIDE THE FRAME.
- **D-3 (F1, M3):** keep `Refused` and pin it. `DeviceCodeException.cs:9` and README `:48`-`:50` already publish (b).
- **D-4 (F2, F2):** refuse any character at or below space, or DEL, anywhere. The gate's two shapes are weaker or have no effect: `OriginalString` is the input as given (GENERAL KNOWLEDGE). `AbsoluteUri` would change fixture U01.
- **D-5 (F2, F1):** a new U21 cell rather than new rows in landed U14, so no landed cell changes for F1. `passwordlong` has two guards (the reader's length check and the constructor's), so it gets no mutant.
- **D-6 (F2, m2):** the default sentence is "No print job is released from this page." (`file:line` proof in Q-F2-1). The two summaries that repeated the old claim (`HeldJobsPage.cs:66`, the app README `:19`) change with it. Landed U11's one list item moves; that is the only landed assertion any of these kits changes.
- **D-7 (F3):** the `Suite:Graph:Cloud` row gets the same clause as the base-address row, because the same call reads it first (`LibraryWiring.cs:77`, `:110`, `:157`).

## Questions for Tuesday (each has a default; the kits assume the default)
- **Q-F2-1 (the commission asks for this one):** the new leave sentence for `JobsStayHeld`.
  - Default: **"No print job is released from this page."** It shows under "If you leave the device:" (`States/StateStrings.cs:113`). It is true at source:
    - `States/StatePage.cs` has 0 `<form` lines (control: 3 `href` lines).
    - The page's two actions are links: `HeldJobsPage.cs:82`-`:83`, rendered by `States/StateAction.cs:55` as `<a ...>`.
    - The one script only disables a form's buttons once it is sent (`PanelAssets.cs:5`, `:10`).
  - If you choose another sentence, S4 must give it. The seat then runs the two programs with it, and S4 also gives the 2 changed file sha256 values and the json's.
- Q-F1-1 to Q-F1-5, Q-F2-2 to Q-F2-6 and Q-F3-1 to Q-F3-5 are in the kits. The non-obvious defaults:
  - Q-F2-2: `JobsStayHeld` keeps its name.
  - Q-F3-1: both Graph rows change.
  - Q-F3-2: F3 does a local build only, no local test run.
- **Q-R (no answer needed unless you differ):** the hosted totals in PREDICTIONS assume S2 = `7618be4a` (4639 + 4, + 17, + 0). If X219 or X221 lands first, each seat re-derives the totals from the new main's push run, as its SHARED FILES AND MAIN says.

## UNMEASURED / NEVER RUN (named in each kit)
- **No C# was compiled** (I held no lock, and the commission and DRAFTER_RULES say a drafter cannot build). Every kit has a Compile FIRST step in which a compile error is `STOPPED: NEEDS TUESDAY`.
- **Risk spots for the compile:**
  - F1: the nested `Stream` in `ScriptedBody` (fields `_first` and `_end`, used from the nested class) and the `System.Net` type names written in full.
  - F2: the target-typed tuple switch in U21 and `Assert.Throws<IppAnswerException>(() => cond ? (object?)a : b)`.
- **Red-proof sets are PREDICTED.** Which U20 rows `System.Uri` accepts at BASE is GENERAL KNOWLEDGE. The kit records those rows and STOPs only if U20 is wholly green.
- **No `dotnet`, `heavy.py`, `hosted3.py` or mutant `apply`/`run`** was run. `heavy-slots` was not read (left to S3). The gate verdicts' hosted numbers are RELAYED.
- **Step 7 checks on a staged tree:** NEVER RUN. Run on my prototype: the counts, words, id, hex and ASCII checks, the README widths and F3's plant control, each with its control firing.

## Outside the fences (disclosure)
- **By mistake I wrote three helper files into `tuesday/briefs/`:** `<kit>.measured.auto`, my filler's intermediate output.
  - Within minutes I moved them with `mv -n` (nothing deleted) to `<d>/_quarantine/`.
  - `briefs/` now holds only the three kits, their three `.measured` sidecars and this report from me.
- **Nothing else outside the fences.** No write in any project folder. No git write verb. Only `gh api -X GET` under OXPd's `GH_CONFIG_DIR`. No Jira, mail, board, device, Azure or browser call. No `cd`. No delete.
- **What I read in the project:** `CLAUDE.md` (`grep -n` for lines 7 and 82) and an `ls` of `.tools/`.
- **CLARIFICATIONS.md:** not read. Each kit's Step 0 reads its last six entries.

DONE B2544F: /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-03_B2544F1_SEAT-X223_oxpd2-devicecode-minors.md /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-03_B2544F2_SEAT-X224_oxpd2-up-minors.md /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-03_B2544F3_SEAT-X225_oxpd2-server-docs-minors.md
