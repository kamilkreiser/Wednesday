STARTABLE: kit B3097A (X486) YES once Tuesday fills S1-S8 and READ-WHOLE. It needs no other lane to land first. It works on X479's own branch, so X479 does not land while X486 runs. The merge waits on this round, as the commission says.

# B3097 DRAFTER REPORT: X479 fix round, kit B3097A (seat X486), OXPd_2 (Tuesday s563)

Drafter B3097, model claude-opus-5-5, in session. Started after `date` Fri 11 Dec 2026 22:21:34 AEDT; the kit was written by 22:28:36 AEDT (`date`). Read only, except these three files:
- `2026-12-11_B3097A_SEAT-X486_oxpd-flow1-card-trigger-fix.md`: 63 lines, 21249 B, sha256 bd149ddb5d4714e2. The Stamp slots S1-S8 and READ-WHOLE are left as `____`.
- its `.measured` sidecar: 26 lines, 5587 B.
- this report.

Nothing was written under `!CODING`. I wrote and compiled no code. The two scratch programs (`part.py`, a words.py preview input) and the 638ec6f1 tarball extract are in the drafter's scratchpad `/private/tmp/claude-501/s/973913537823/scratchpad/b3097/`.

## BLUF
1. **The fix is one condition.**
   - Old, `CTH:215`: `if (card is not null && session.ReserveId is null)`
   - New: `if (card is not null && session.Card is null && session.ReserveId is null)`
   - The expiry drop just above it (`CTH:208-212`) stays. So a held card that has not expired is never replaced: a later read is dropped. A held card past its lifetime, with any reserve issued for it, is dropped first, and the next read is held.
   - The doc line `CTH:193-194` is reworded to match.
2. **Two cells (2 cases, PREDICTED).**
   - **CT18**: tap A, then tap B, then a HID trigger and its completion. The sink takes `CardA`. A HID trigger after that answers 0 operations, which shows tap B was dropped and not queued.
   - **CT19**: tap A, then advance by the lifetime + 1 s, then tap B, a HID trigger and its completion. The sink takes `CardB`.
   - CT19 also shows that tap B at ordinal 2 decodes, so CT18 is not vacuous.
   - The second card is CardDecodeTests' own tap B (`CardDecodeTests.cs:30` `CardB = "p3m8"`, `:36` `TapBUsages`), copied the way `CTT` already copies tap A.
3. **Mutants (PREDICTED).**
   - New, mLatestWins: restore the HEAD0 line. Red: CT18.
   - New, mHeldPastExpiry: remove `CTH:209-212`. Red: CT19.
   - Changed, mNoExpiry: its red set grows to CT10 + CT19.
   - The other seven keep their red sets.
   - Each of the ten anchors counts 1 over HEAD0's `CTH` with the fix applied (python, in memory; no file written).
   - Red-first, with the cells written before the fix: CT18 red and CT19 green (PREDICTED). The code at HEAD0 already drops an expired card before it holds a new one.
4. **Reader A M2 (`SRM:5-9`).**
   - At 4d170877 the server keeps the security store in the host's secret store (`SV/SecretStoreSecurityKeyStore.cs:17`).
   - The operator verb `oxpd1-register-card-reader` issues the client, the secret and the response key through it (`SV/Oxpd1RegisterCardReaderVerb.cs:143-147`, `:155-161`).
   - That verb is not in the executable's verb list (its `:42`).
   - No route runs the check or signs a reply. Census: outside `AG/Security/`, the core's type names hit only those two `SV` files.
   - The kit gives the replacement sentence and keeps the bold words.
5. **Reader A M3 / reader B I4 (`xmlns`).**
   - The kit adds ONE Action README Limits item. There is no behaviour change; kit B3079A requires none (Q2).
6. **Hosted (PREDICTED).**
   - Values from X479's STATUS: main T 6493; X479's head total 6520; rules 1267.
   - New PREDICTED values: whole run 6522 = 6493 + 29; Agents.Tests 412 = 410 + 2; rules 1267 (no file added); `--skipped-linux 4 --skipped-windows 21 --unit 168 --floor 168 --guard-linux 50 --guard-windows 51`.
7. **`stamp_check.py`** (tool's own form; `--init` wrote the sidecar, which I then filled in):
   - Launch mode: rc 0. "26 claims, 26 measured, 0 not measured".
   - Stamp mode (`STAMP_CHECK_REPO` = the 638ec6f1 tarball extract): rc 0, same claims line. "READ-LIST total 143124 B ... cap 153600 B". The read list is ranged.

## FACTS MEASURED (instrument; control)
- **Subject** (`gh api -X GET`, project `GH_CONFIG_DIR` by path, after `date` 22:21:50):
  - main `4d170877da41d66be265dd9cec59d6dc1908be72`.
  - Branch `b3079a/x479-oxpd-flow1-card-trigger-handler` = `638ec6f1c09a86b2b10b0ae42b3b1653f92c5bb7`.
  - compare: ahead 1, behind 0, merge base 4d170877.
  - Open PRs: none listed.
- **Refs** (22:23:51): `heads/b3097a` 0; `heads/b3079b` 0; `heads/b3084a` 0; `heads/b3088a` 0; `heads/b3088b` 0; `heads/b3080a` = `b3080a/x482-oxpd-native-app-scaffold` 82f82f3f (16 files, all under `apps/`); control `heads/b3050a` 1.
- **Lane**: `<project>/.tools/` lists no `b3097a-x486`. In `<briefs>` and the Tuesday briefs, no B3097A or x486 name before this kit (`/usr/bin/grep -i -c` 0; control B3096 2).
- **Blobs at HEAD0** (`git hash-object` of the tarball file; contents GET `.sha` equal for `CTH` and `SRM`):

  | File | Blob | Lines |
  |---|---|---|
  | `CTH` | 85ffdaea0f | 434 |
  | `AR` | f9c9e94e89 | 79 |
  | `SRM` | 30f9b24be4 | 103 |
  | `CTT` | 0cf2f35873 | 548 |

- **Partition** (`b3097/prog/part.py`): 4 OWNED paths against the four live lanes (X481 and X484 kits, X482's pushed branch, X485 kit), the records and the shared-file globs: 0 hits. With `--plant` (`SV/CardReportRoute.cs`, `apps/README.md`): 2 hits, so the check FIRED.
  - Live lane STATUS last lines (22:23:36):
    - X481 'WORKING: Step 7 ...'
    - X482 'WORKING: Step 4 again ... push rebased head'
    - X484 'WORKING: Step 2 ...'
    - X485 'WORKING: Step 3 ...'
    - X480 'READY ... deca8c6a' (landed as PR 312)
  - `tmux list-panes -a | wc -l` 15.
- **Other side**:
  - Kits B3079B, B3080A, B3084A and B3088A fence `Adapters.Oxpd1.Agents/**` as X479's.
  - X481's kit names neither `HidReportAsync` nor `Oxpd1CardTriggerHandler` (0 each; control `IOxpd1` 3). So no X481 cell depends on the old latest-wins behaviour.
  - X484's kit names `HidReportAsync` once, for its own context store ("nothing kept"), not this handler.
- **words.py** (`<src>`, sha 1863886bb7e2a421) over the kit's new README, doc, test-name and subject text (`b3097/added_preview.txt`): `WORDS: clean (1 files)`. `--control`: `CONTROL FIRED: 13 of 13`.
- **Tools** (`shasum -a 256`, first 16 hex): clone.py 6dc8394528ea9f94, heavy.py df9add82469efad0, hosted3.py 969fe376db2f8823, words.py 1863886bb7e2a421. All equal to kit B3079A S6.
- **Chance of `xmlns`** in a 43-character base64url password: (2/64)^5 x 39 = about 1.2e-6. This is DERIVED, not run. Reader B gave about 1e-6.

## SLOT DRAFTS (measured values for Tuesday; not filled in the kit)
- **S2**:
  - BASE main 4d170877da41d66be265dd9cec59d6dc1908be72 and origin head 638ec6f1 (22:21:50).
  - Hosted values of main's push run (relayed from X479 STATUS): T 6493; skipped 4 / 21; unit 168 floor 168; guard 50 / 51; rules 1262.
  - So Step 7: `--total 6522 --rules 1267`.
  - Blobs as in the table above.
- **S3**: panes 15 (22:23:36); no `x486` pane titles were checked; `heads/b3097a` 0; lane absent.
- **S6**: as under Tools.
- **S8**: the partition result above. No shared file.

## FOUND, FOR TUESDAY (reported, not ruled)
1. **Reader A's PR BODY becomes false with this fix.** Its sentence "(a later card replaces a held one until then)" (VERDICT-X479-A.md:77) must be rewritten before the squash: a later card is dropped while one is held, and an expired one is replaced. The commit body of 638ec6f1 also says "the first card ... is held", which becomes true at the new head.
2. **Info: the fix trades one race for another.** A stale first tap now blocks a second tap until it is reserved or its lifetime (default 10 s) passes. This is the kit's choice (B3079A:16). Reader B's later-wins race against a holder of the card-report credential closes.
3. **Info: the `xmlns` Limits item names two more values than the commission listed.** These are the host's accessory context id (`CTH:239`) and the agent id (`CTH:358`). Both are written into an answer that the signer normalises. An agent id holding the text would make every Reserve answer a 500 (Q2 names this).
4. **Info: the two README fixes are truth fixes, not behaviour.**
   - `SRM:5-9`'s staleness came with PR 312, not with X479.
   - The fix rides on this lane because X479 owns the file at its branch.

## QUESTIONS (in the kit, each with its default)
- **Q1, expired held card at a callback read** (kit B3079A:16 is silent).
  - (a) Expired = not held: drop the expired card and its reserve first, then hold this read. This is the code's order at HEAD0, `CTH:208-212`.
  - (b) The expired card blocks reads until a HID trigger's sweep removes it.
  - Default (a). S4 confirms.
- **Q2, the `xmlns` refusal.**
  - (a) A Limits item only, with no behaviour change. It also names the accessory context id and the agent id.
  - (b) Redraw a password that holds it.
  - Default (a).
- **Q3, unpredicted red set** (red-first or a mutant): (a) STOP q. Default (a).

DRAFT B3097: DONE
