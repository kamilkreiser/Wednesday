STARTABLE: kit A (X336, PKD-A) NO until X333's lane has landed on main (3 shared files, measured); kit B (X337, UPSD-A) YES when an OXPd heavy slot is free (0 shared files with every live and queued seat).

# B2772 drafter report (read-only drafter for Tuesday s472; first `date` 23:04:37 AEDT, last 23:14:57 AEDT, Mon 2026-12-07)

## BLUF
- **Main has not moved:** `3db58c9373fb271efa0d5e91b60f7a2de907354d`, read by `gh api -X GET` at 23:04:37 and again at 23:14:57. 0 open PRs. `matching-refs/heads/b2772`, `b2772a` and `b2772b` are each 0 (control `b27`: 18).
- **Kit A cannot be made disjoint from X333 by file.** Three of PKD-A's files are X333's: `PanelRoutes.cs`, `ServerHost.cs` and `SV/README.md`.
  - `PanelRoutes.cs:95` is the redirect entry's one call of `ProvesDevice`. A store read needs that call to carry the store. The alternative, putting the store into `PanelDevices`, needs a registration in `ServerHost.cs`, which is also X333's.
  - The README states "per caller" at `:267`, `:284` and `:724`.
  - So kit A **waits for X333 to land** (design note: "Run PKD-A after P2"). Its REFUSE AT ONCE checks that X333's new `ScanResultRoutes.cs` exists at S2. In the three shared files, every line is found by its anchor text, not by number.
  - Q-A7 (b) is a split. The bound half alone (6 files, README owed to records, as X334 did with its README row) reads 0 against X333 by program. It is offered, not the default.
- **Kit B is UPSD-A only** (the Sessions library). UPSD-B shares `ServerHost.cs` with X333 and X336, and the planted control shows it, so UPSD-B is not in this kit.
- **Neither kit needs Azure, a device, a deploy or a word from Kam.** Default (a) of each design note costs A$0. The owed items outside both kits are listed under FOR TUESDAY.
- `stamp_check.py` exits 0 on both kits: A 33/33, B 21/21. Each kit has 7 Stamp slots at `____`, and its last line is `READ-WHOLE-BY-TUESDAY: ____`.
- **Sizes:** A is 16584 B and B is 13619 B, above the 6-10 KB of the 12-06 lesson. The stamped forms X333 and X334 are 16269 B and 16876 B. I can trim if wanted.

## Per kit
| Kit | Seat | Lane | Items | Heavy or beside | Owned paths | Gate / model |
|---|---|---|---|---|---|---|
| A `2026-12-07_B2772A_SEAT-X336_oxpd2-pkd-a-panel-key-store-and-device-bound.md` | X336 | PKD-A (B2768A section 3) | 391 and PR 223 Minor-A close; the server half of 389 (389 stays open for PKD-B); 390 gets a records line only | HEAVY, 1 slot (it builds and runs Server.Tests); after X333 lands | 11 (2 A, 9 M) | G1 security tier / Opus, routing C3 `model-routing.md:93` |
| B `2026-12-07_B2772B_SEAT-X337_oxpd2-upsd-a-session-subject-read.md` | X337 | UPSD-A (B2768B section 3) | part of 392 (392 stays open until UPSD-B and UPSD-C land) | HEAVY, 1 slot (it builds and runs Sessions.Tests and the whole solution) | 4 (2 A, 2 M) | G1 (security tier: identity read) / Opus, routing C3 |

**Disjointness print:** `python3 -I s472/d2772/disjoint2772.py s472/d2772/tree.txt s472/d2772 s471/d2767`. It runs over the GitHub tree of 3db58c93: 1404 entries, not truncated, 1148 blobs. 1148 also equals BASE's `RULES: clean (1148 files)`, a cross-check that the rules count is the tracked-file count.
```
tree blobs 1148 | sizes {'X336': 11, 'X337': 4, 'X333': 21, 'X334': 7, 'X335': 4, 'X332': 0}
X336 rows 11 | A 2 M 9 P 0 | A already in tree 0 [] | M/P missing from tree 0 []
X337 rows 4 | A 2 M 2 P 0 | A already in tree 0 [] | M/P missing from tree 0 []
overlap X336-X337 0 []
overlap X336-X333 3 ['src/Datasec.Suite.Server/Panel/PanelRoutes.cs', 'src/Datasec.Suite.Server/README.md', 'src/Datasec.Suite.Server/ServerHost.cs']
overlap X336-X334 0 []
overlap X336-X335 0 []
overlap X336-X332 0 []
overlap X337-X333 0 []
overlap X337-X334 0 []
overlap X337-X335 0 []
overlap X337-X332 0 []
CONTROL self-overlap X336 equals size True
CONTROL a tree path outside every set exists True
CONTROL a known path is in the tree True
```
- **Firing controls:**
  - `--plant-host` (UPSD-B's `ServerHost.cs` added to X337) prints `overlap X337-X333 1` and `overlap X336-X337 1`.
  - `--split` (Q-A7 b's set) prints `overlap X336-X333 0`.
- **Sources of the sets:** X333, X334 and X335 come from the stamped s471 owned lists. X332 is the empty set: kit B2758B says "no commit, no push", and its "Not yours" lists every repository ref.
- **Kit A and X334:** kit A needs no rig change, so it stays clear of X334's `SignInFakes.cs` (P). Its cells use `rig.Store` (`SignInFakes.cs:406`) and the phone rig's store (`PanelPhoneSignInCellTests.cs:824`).

## Facts re-measured (instrument; scratch `s472/d2772/`, files `measureA.txt`, `measureB.txt`, `measureC.txt`)
- **PKD:**
  - `PanelSignIn.cs`:
    - `:231` is the address caller and `:232` the take;
    - `:212` is `MaxCallers = 1024` and `:229` is `string device)`;
    - `:259` is `ProvesDevice`, with the fixed-time compare at `:267`;
    - `:245` is the TryLater 503 and `:220` the redirect table.
  - `PanelPhoneSignIn.cs`:
    - `:441` is the resume and `:447` the address caller;
    - `:449` is the take, `:389` the max and `:394` the phone table;
    - `:429` is the proof call.
  - `SignInRoutes.cs`: `:44` is `StartsPerCaller = 6`, `:43` the summary "remote IP address" and `:120` the agent caller.
  - `PanelRoutes.cs:95`: the anchor occurs once in the file.
  - `ServerHost.cs`: `:103` is the callback store's registration and `:136` `PanelDevices.Read`.
  - `PanelDevices.cs`: `:25` and `:151`.
  - `README.md`: `:267`, `:284`, `:591`, `:718` and `:724`. "per caller|per-caller" matches 3 lines.
  - `RemoteIpAddress` appears on 3 code lines in SV.
  - `panel-key-hashes` is in 0 src files (control `callback-hashes`: 2).
  - Each check printed 1.
- **UPSD:**
  - `TokenBroker.cs`: `:14` (class), `:594` (FindLocked by handle), `:608` (device match), `:620` (subject check), `:291` (idle), `:125` (serial rule), `:398` (SessionUser) and `:642` (activity). Each printed 1.
  - `ITokenBroker.cs:18`.
  - `TryGetSubject` and `ISessionSubjects` are in 0 files (control `ITokenBroker`: 17).
  - The Sessions tests have 58 indented Fact/Theory lines (column-1: 0).
  - `Data.Idle` is 30 minutes (`Support.cs:83`), and `Grant(n, subjectOf)` is at `:248`.
- **Labels free** (grep over every test `.cs`): SO16-SO22, PD01-PD03, PK01, PK06, SJ01, SJ06 and SJ08 each printed 0. Controls: SO15_ 1 and U01_ 1. `C14_` is in 4 files, because other classes use the C prefix, so the phone cells use `PD`.
- **BASE run 47803146391:**
  - It is the push run at 3db58c93: `ci`, completed, success, 4 jobs success (GET between the `date` prints 23:04:37 and 23:07:34).
  - Its saved logs (s471/d2767/logs) read:
    - `total: 5552`;
    - `skipped: 4` linux and `21` windows;
    - guards 48, 46, 49 and 47;
    - `RULES: clean (1148 files)`, `Ran 162 tests` and `UNIT-TEST FLOOR: ran 162, floor 162`.
- **Machine at 23:07:**
  - `heavy-slots` is `2\n` (od -c), and `.tools/dotnet/dotnet --version` printed `10.0.404`.
  - The lock `wave1-heavy.lock.d` is held by B2767B seat X334, slot 1, running Server.Tests.
  - Cockpit status: `Datasec/OXPd2-X333` and `Datasec/OXPd2-X334` are alive.
  - X333's STATUS ends `WORKING: Step 1 done; Step 2 reading 2026-12-07 23:04:06 AEDT`.
  - The lanes `b2772a-x336` and `b2772b-x337` are absent (control `b2767a-x333` exists).
  - The Briefs folder holds no x336 or x337 name (control x333: 2).
  - Across both trees, only the commission names X336 or X337.
- **Model:** `claude-opus-5-5` (`models_latest.json:17`). The project rule is at `CLAUDE.md:7`, the landing rule (SQUASH) at `:82`. Routing C3 is at `:93` and G1 at `:108`.

## D-decisions (the drafter's)
- **D1. Kit A keeps PKD-A whole and waits.** The design note names it as one lane with one security review. Splitting it costs a second G1 round and leaves the README wrong until a records pass. Q-A7 (b) offers the split.
- **D2. Kit A's store record:** 32 bytes, or 64 bytes holding current then pending (design note Q-PKD-2 a). Any other length counts as a store failure. A store failure answers 503 TryLater and never falls back to configuration.
  - The key's shape is checked BEFORE the store is read. The table lookup already precedes the proof, so no request reaches the store under a name it chooses.
  - The store interface is read-only in this lane; writing belongs to PKD-B.
- **D3. Kit A adds the table-size rule** (Q-A6: more than 1024 devices refuses the build). The design note left "refused at build, or sized" open.
- **D4. Kit A renames SO07 and C12** ("caller" becomes "device") and keeps the labels and the asserts. Each is named in STATUS.
- **D5. Kit B: the read changes nothing** (no activity, no end, no event). This is the only shape a mutant (`mTouch`) can prove. The subject-mismatch false case has no mutant, because whether a cell can build that state is UNMEASURED. The kit says so.
- **D6. Kit B's cells do not compile on BASE** (they name the new interface). The red is the first compiler error line, and the proof is the three mutants.
- **D7. Tools:**
  - `s472/d2772/kit{A,B}-tools/` hold byte copies of `clone.py`, `heavy.py`, `hosted3.py`, `mutants_c3.py` and `words.py`, with sha256 equal to X333's stamped S6: 6dc83945, df9add82, 969fe376, 08e43be7 and 1863886b.
  - Each kit also has its own owned list and commit message. Kit A also has `owned_x336_split.txt`, used only under Q-A7 b.
  - Both messages read `WORDS: clean (2 files)`, and `--control` printed `CONTROL FIRED: 13 of 13`.
  - All hashes are in `s472/d2772/tools_sha256.txt`.

## Chain inputs (MEASURED LITERALS rule 4)
| Step | Inputs | Produced by |
|---|---|---|
| 0 | the kit; `<src>` | Tuesday's stamp; this drafter (s472/d2772) |
| 1 | `<src>`; origin at S2 | step 0's copy; BASE |
| 2 | the clone; the design notes | step 1; BASE (tb briefs) |
| 3 | the clone at S2; `rig.Store` (A), `Kit` (B) | step 1; BASE |
| 4 | step 3's cells | step 3 |
| 5 | step 4's product; `mutants_c3.py` | step 4; `<lane>/gate` (step 1) |
| 6 | steps 4 and 5 | earlier steps |
| 7 | step 6's index | step 6 |
| 8 | the commit message | `<lane>/gate` (step 1) |

## Q-questions for Tuesday (defaults are in each kit)
- **Q-A1 (STOP-class):** the store first, with configuration as the fallback. This keeps the M577's hand-placed key working through X332's hour and any later deploy.
- **Q-A2 (STOP-class):** no address bound next to the device bound.
- Q-A3 to Q-A6: separate budgets per entry; a two-slot record; a store failure is 503 with no fallback; more than 1024 devices refuses the build.
- **Q-A7: wait for X333** (default), or (b) build the bound half now.
- **Q-B1 (STOP-class):** a new `ISessionSubjects` interface on the broker. (b) puts a user on `PanelSession`, which edits X336's files.
- Q-B2: the read changes nothing. Q-B3: an invalid serial throws.
- **Order:**
  - X335 is queued for the next free slot.
  - Kit B takes the slot after X335, or before it if Tuesday says so. All three are disjoint.
  - Kit A runs after X333 has landed.
  - `heavy.py` waits only 30 minutes, so launch a seat only when a slot is free.

## FOR TUESDAY (not in either kit; each needs its own kit or card)
- **PKD-B**, the enrolment verb: a kit after kit A lands. It uses A's store class.
- **PKD-M**, the UIContextId read at a printer hour (a device run): a card or Tuesday's printer-hour kit.
- **Re-enrolling the M577** (a device write, the 11-27 printer grant): after PKD-B.
- **The records line on 390:** its premise is wrong, because a server context id cannot reach a top-level button POST (HP BROWSER:735-741, ARCH:178-180, as the design note states). A records pass amends 390. Kit A carries this line in FOR RECORDS and edits nothing.
- **UPSD-B:** after X333 and X336, because it shares `ServerHost.cs` and `SV/README.md`. **UPSD-C** (the link) is independent and S size: a kit any time.
- **Q-UPSD-1 (c), Azure Table:** not proposed. It would need the board line and a cost first.

## UNMEASURED
- Nothing was compiled, built or tested: I held no lock, and X334 held slot 1 at 23:07. No frozen text exists, and every mutant row is the seat's, compiled once by the kit's rule.
- Whether X333's landing moves any anchor in the three shared files. The seat checks each anchor occurs once at S2.
- The hosted totals after each change, which the seat derives. Kit A's BASE totals, after X333.
- Whether a Sessions cell can build a grant-subject-mismatch state for kit B (D5).
- The M577's behaviour with the store-first check. Under Q-A1 (a) nothing changes until a record exists. Nothing is deployed by either kit.
- Cards or rulings made after 23:15.

## Outside the fences (disclosure)
- **What I wrote:** only the two kits, their `.measured` sidecars (made by `stamp_check.py --init`, then filled by a python3 heredoc with `os.replace`), this report, and files under `fleet/state/s472/d2772/` (tarball, tree, `src/` extract, tools, owned lists, measures, `disjoint2772.py`).
- **How:** the kits and this report were written with the Write tool. I used no `cd`.
- **The one refused call:** a separator `=====` in my first command. The hook refused it and nothing ran.
- **Project reads:**
  - No git verb ran in any project repo. Reads went through `gh api -X GET` under OXPd's own `GH_CONFIG_DIR`: commits/main, pulls, matching-refs, tarball, tree, run and jobs.
  - Plain file reads in `!CODING/Datasec/OXPd_2`: `CLAUDE.md`, `BACKLOG.md` 3056-3083, the Briefs folder listing, two STATUS first and last lines, `.tools` listing, `heavy-slots`, and the lock's `owner.txt`.
  - One tool run there: `.tools/dotnet/dotnet --version`.
  - One read-only `cockpit.sh status`.
- **What I did not touch:** no write in `!CODING`, no Jira, no HTTP to any host, no az, ssh or docker. No `decision_queue.sh`, no `3_Access_Keys` or `4_Credentials` file opened, and no Artifact, Docs or mail tool.
