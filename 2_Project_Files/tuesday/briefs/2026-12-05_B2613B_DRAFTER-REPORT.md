STARTABLE: yes — lane OXJ has two open items at BASE 1bc553cb: owed 318 (gate B2598 M1, README :5) and owed 278 (the reconcile's single immediate find). Both are built as a FAKE-LEVEL redesign in kit X259 (G1, one heavy slot). The kit rests on Q-B1: build 278's "change the design" option now. If Tuesday answers Q-B1 (a), the kit shrinks to 318 alone (one README line, G2).

# DRAFTER REPORT B2613B (lane B, OXJ Jobs, seat X259), Tuesday s395, Sat 2026-12-05

**Kit:** `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-05_B2613B_SEAT-X259_oxpd2-jobs-reconcile-278-and-readme-318.md`
- 66256 bytes; its sidecar `.measured` is 14029 bytes.
- `stamp_check.py <kit>` exit 0: 149 claims, 149 measured.
- 9 stamp slots, all `____`.
- Name, card-id and non-ASCII scans (underscore-aware) found 0 each. Their control fired.

**The seat's reading total:** about 190 KB, which fits one Opus window. It is the kit (66), the edits json (27), the mutants json (4), the project's CLAUDE.md (12), BACKLOG items 278 and 318 (3), and the named parts of kit X216 (about 25 of 89). It also includes these parts of the source: PrintJobSender pages (about 17), README pages (about 8), PrintReconcileTests whole (21), and the ManualClock and FakeTransport pages (about 5).

**Scratch:** `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s395/d2613b/`. Seat tools are in its `seat-tools/`. The draft is in `draft/`, the staged-diff prototype in `proto/`, the measurements in `meas.txt`, and the hosted logs in `hosted/`.

## BLUF
- **BASE** is `1bc553cb181ce8e73836e8a4ba8f791477f2596b`. My GET of `commits/main` at 04:36 matched the relay; it is pull request 180's squash. All 7 check-runs are success.
- **Open pull request: 178 only** (`build/**`, `.github/**`, head 39eae522). It is named in SHARED FILES AND MAIN as a NOT-a-stop landing.
- **The work:** ONE commit that modifies 3 paths:
  - `src/Datasec.Suite.Jobs/PrintJobSender.cs`
  - `src/Datasec.Suite.Jobs/README.md`
  - `tests/Datasec.Suite.Jobs.Tests/PrintReconcileTests.cs`
- **What the commit does NOT add:** no csproj, no lock file, no public member, no new reason, and no ProjectReference.
- **24 FROZEN edits.** `apply_x259.py` over BASE's bytes printed `EDITS: 24 of 24 applied`.
- **What 278 changes in the reconcile:**
  - The name becomes `#<12 hex> <job name>`.
  - A listed name matches if it is a send's name, or its front part of at least 13 characters.
  - Before a second send, a "not found" is read once more after one `PollInterval` (5 s) on the sender's clock.
  - The last find looks for both sends.
  - The public `FindJobAsync` stays exact-name.
- **Cells and predicted totals:**
  - PR02, PR05 and PR08 change: each lets the wait pass with `Rig.Settle`, and the counts move as the kit's table says.
  - PR12 to PR15 are new. That is 7 new cases, so the Jobs executable goes from 179 to 186.
  - Hosted totals are predicted to go from 4941 to 4948, with rules staying at 1122.
- **8 mutants,** each with its FULL predicted red set traced through shared code (the B2611 lesson). The suite's cell list is all 15 `PrintReconcileTests` labels.
- **RP-A** predicts `Failed: 10` at BASE's sender.

## Items re-measured at BASE
| Item | State | The read |
|---|---|---|
| Gate B2598 M1 = owed **318** | OPEN | `README.md:5` still reads "The host does not use this library yet; nothing here is wired to an endpoint." while `:165` reads "The host uses the library". BACKLOG `:2431` shows `318. - [ ]`. |
| Owed **278** (CARRIED) | OPEN | PR 173 changed the summary only: blob of `PrintJobSender.cs` = `783cf413...` = X247's AFTER. `:219` calls `FindJobAsync` once with that send's name. `:232` sends again on null. `:241` puts the token at the END. `Match` `:303` uses ordinal equality. BACKLOG `:2132` shows `278. - [ ]`. Its second option, "or change the design", names exactly the three parts the kit builds. |
| Host facts for D1 | as before | `ScanRoutes.cs:95`, `PanelRoutes.cs:674`, `PanelPrinter.cs:53`/`:62` and `PrintCommand.cs:233`/`:244`. `SendReconciledAsync` appears only in the two Jobs files. `.Sweep(` appears in 0 files under `src/`. |

## Disjointness (the OWNS intersection, by program `disjoint_b.py` over BASE's 1122 tree paths)
| Set compared with lane B (34 paths) | Size | Overlap |
|---|---|---|
| Lane A of B2613 (eight globs) | 62 paths | 0 |
| Kit D of B2600 (HELD) | 3 files | 0 |
| X239 | 3 files | 0 |
| X238 | no repository path (sweep B2580 :50, RELAYED) | 0 |

- `src/Datasec.Suite.Jobs.Transport/**` is NOT matched by `src/Datasec.Suite.Jobs/**` (0 paths).
- The control fired (`CONTROL fires: True`).

## D-decisions (Tuesday's as coordinator, each also a Q)
- D1: the README opening line (318).
- D2: the README's part 3, the reconcile paragraph and the Limits.
- D3: the sender redesign.
- D4: the cells.

## Q-questions for Tuesday (each default already written into the kit)
- **Q-B1 (STOP-CLASS): build 278's design option now, at fake level.**
  - Default: yes.
  - Why the default: there is no caller of `SendReconciledAsync`, and the device half stays UNMEASURED in the README.
  - Alternative (a): hold 278 for the M577 and build 318 alone (G2).
  - Alternative (b): build without the timed wait.
  - My recommendation: the default. The review graded the double-print risk Major, and fixing it before any caller exists is the cheapest moment. Records then decide whether 278 closes or keeps its device half open.
- **Q-B2: the wait is one `PollInterval`, before a second send only.**
  - Default: yes.
  - Alternative: a new public option `FindSettle`.
- **Q-B3: the front part must be at least 13 characters (`#` plus the token).**
  - Default: yes.
- **Q-B4 (STOP-CLASS): every Jobs-test red on the green tree is a STOP.**
  - Default: yes.
- **Q-B5: one G1 gate.**
  - Default: yes, because this is a behaviour change of a print send path.
- **Q-B6: the time window.**
  - Default: READY by Step 0 + 150 minutes, push by Step 0 + 130.
- **Q-B7: the names.**
  - Default: X259, `b2613b-x259`, and the pane `Datasec/OXPd2-X259`.

**NEEDS KAM: none.** The design choice is Tuesday's under the standing order. The only product-visible effect is the job name a device would show, and nothing calls this path. If Tuesday judges the name's shape a product call, Q-B1 (a) is the fallback.

## Chain inputs (each produced earlier or present at BASE)
| Step | What it uses | Where that comes from |
|---|---|---|
| 0 | the stamp | Tuesday |
| 1 | `<src>`, `heavy.py`, the origin, S2 | the drafter's scratch, Tuesday, GitHub, the stamp |
| 2 | the clone | Step 1 |
| 3 | the json and the apply tool | `<src>`, copied at Step 1 |
| 4 | Steps 1 and 3 | — |
| 5 | Steps 3 and 4 | — |
| 6 | Step 5 | — |
| 7 | Step 6, the checks tool and a message file | Step 6; Step 1; written before Step 7 |
| 8 | Step 7, S2 | Step 7; the stamp |

No step needs a later step's file.

## UNMEASURED / NEVER RUN (said so in the kit)
- **Nothing was compiled.** The kit's Step 4 compiles the frozen text and every mutant first, and treats a compile error as a STOP question.
- **No test was run,** so all totals, RP-A's 10 reds and every mutant red set are PREDICTED. I traced each by reading the code: the `Settle` cells fail at the 10 s `WaitForTimerWithinAsync` bound whenever no wait timer exists.
- **One mutant has a deliberately narrow red set.** `mTokenAtEnd` reds only PR02: a 13- or 20-character front part of `job-0001 #...` still passes the length floor. The kit says so.
- **`checks_x259.py`** passed (5 of 5) and its control fired (6 of 6) on my own staged prototype. On the seat's staged tree it has never run.
- **No mutant `apply`/`undo`/`run` was run,** only `--list`, which returned rc 0.
- **The local runtime of the Jobs executable is UNMEASURED.**
- **The hosted numbers after pull request 178 lands are UNMEASURED.** S2 must re-read the unit, floor and rules counts if 178 has landed by the stamp.
- **How an HP device lists, shortens, keeps and caps jobs is UNMEASURED.** That is a held device run.

## Outside-the-fences disclosure
- **Writes:** only the kit, its sidecar, this report, and scratch under `fleet/state/s395/d2613b/`.
- **Scratch git repository:** I created one at `<d>/proto` (git init/add/commit) to make the staged-diff inputs for the checks tool. It holds BASE's three files and was committed with `-c user.name=drafter -c user.email=drafter@invalid`. It is not a project repository and has no remote.
- **Refused command:** a hook refused one `rm -rf` of an old draft folder. I moved it to `<d>/draft.v1` instead; nothing was deleted.
- **Sibling lane:** I read the filenames of lane A's scratch folder (`d2613a/`) only. I opened none of its files; my hosted logs are my own GETs.
- **No project write.** Of the OXPd checkout I read only `BACKLOG.md` (read-only) and `.tools/` listings.
- **No Jira, mail, board or Artifact use,** no `decision_queue`, no HTTP to any host, and no `az`, `ssh` or `docker`.
- **No key folder opened:** the BASE tarball held 0 certificate or key paths.

LAST READ: Sat  5 Dec 2026 04:54:52 AEDT
