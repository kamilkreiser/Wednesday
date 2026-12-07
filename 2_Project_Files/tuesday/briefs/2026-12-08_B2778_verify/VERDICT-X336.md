# VERDICT B2778-X336: G1 security gate, round 1 of 2, lane PKD-A (seat X336, kit B2772A)

Gate agent: claude-opus-5-5, written 2026-12-08 ~01:25 AEDT. Read only. One file written (this one).
Subject: HEAD `625f7d4456b12851232cd99fe40f23c193a6aebe` on `b2772a/x336-panel-key-store-device-bound`, one parent `7ff83baca69a93b032b0b1769daa669a76bf9b21`.
`SV` = `src/Datasec.Suite.Server`, `ST` = `tests/Datasec.Suite.Server.Tests`. Every `file:line` is at 625f7d44 unless marked BASE (7ff83bac).

## SUMMARY

The change does what D1 to D7 of the kit and the design note's PKD-A row say. No PKD-B code is built: the interface has no write, and nothing enrols or rotates. Every G1 property holds in the code:
- the proof comes before the bound;
- every slot is compared in fixed time and the configured hash is not read while a record exists;
- a store failure or a value of the wrong length gives 503 with no fallback;
- no text holds a key, hash, serial or store name;
- the store name is the SHA-256 hex of the serial.

The landed cells were renamed only. Every mutant reds exactly its expected set. The head merges onto main d087eb1b without a shared path. Hosted checks: 4 of 4 success.

The findings are two Minor test-coverage gaps and some Info items. None of them is a security defect in the code.

## FOUND

**F1 · Minor · nothing pins the order "key shape first, no store read".**
- In the code, a key of the wrong shape returns before the store is read (`SV/Oxpd1/PanelSignIn.cs:288-291`, then the read at `:296`). No cell proves this.
- A mutant that moves the store read above the shape check stays green against all 994 cells. Tuesday's named question (Q3 below) and the README's claim at `SV/README.md:270-271` ("A key that is not 43 base64url characters reads no store") both rest on this order.
- Instrument: reading the cells. No cell counts store reads on a malformed key: `MemorySecretStore.HandedOut` is used only by PK02 (`ST/PanelKeyStoreCellTests.cs`), and SO16 to SO21 do not count reads.
- Recommendation: a cell that posts a 42-character or non-base64url key against a device with a record and asserts 0 store reads. It can go into PKD-B or a records/test pass. It does not block.

**F2 · Minor · no route-level cell for a store that throws, and none for the phone's 503 branch.**
- SO20 (`ST/SignInOnOpenCellTests.cs:520`) pins the redirect entry's 503 for a 31-byte record only. PK04 pins the adapter's wrap of a `SecretStoreException` (`SV/Oxpd1/SecretStorePanelKeyStore.cs:69-72`), but not the route.
- The phone entry's `case PanelKeyProof.StoreFailed` (`SV/Oxpd1/PanelPhoneSignIn.cs:437-439`) has no cell. The seat names this under FOR TUESDAY.
- Security impact is nil. If that case were deleted, the request would fall through to the 400 at `:443`, which is still fail-closed: nothing starts, Entra is not asked, and there is no fallback, because `ProvesDevice` already returned `StoreFailed` before the configured hash at `PanelSignIn.cs:315` is reached. Only the answer code (503 against 400) is unpinned.
- Recommendation: one phone cell with a 31-byte record that expects 503 TryLater and 0 Entra starts.

**F3 · Info (recommendation on Tuesday's NAMED question; the severity I recommend for the cost is Info/Minor, records only, no code owed now).** The cost is measured from the code under Q3 below.

**F4 · Info · a timing side channel shows whether a record exists, and how many slots it has.**
- For a table serial and a well-shaped key, the paths differ in time:
  - no record: one file-not-found under the store lock;
  - a record: file read, decode and Data Protection `Unprotect` (`src/Datasec.Suite.Secrets/LocalSecretStore.cs:157-186, 885-903`), then 1 or 2 fixed-time compares (`PanelSignIn.cs:305-310`).
- So a remote caller can tell whether a serial is enrolled in the store and whether a rotation is pending. No key or hash bit leaks: each compare is `FixedTimeEquals` over the whole 32 bytes, and `|=` does not short-circuit.
- Low sensitivity. No action proposed.

**F5 · Info · a failure of any type other than `SecretStoreException` reaches the host as a 500, not a 503.**
- Examples: `ObjectDisposedException` after the store is disposed at shutdown (`LocalSecretStore.cs:162`), or a non-store exception from the store's constructor on first resolve.
- The adapter catches only `SecretStoreException` (`SecretStorePanelKeyStore.cs:69`), and `ProvesDevice` catches only `PanelKeyStoreException` (`PanelSignIn.cs:298`).
- The 500 is fail-closed: no fallback and no start. The store wraps every read and decrypt failure into `SecretStoreException` (`FileSecretRecordStore.cs` TryRead `:43-46`; `LocalSecretStore.cs:892-895`), so the normal failures do give 503.
- README `:271` ("A store that cannot be read ... answers 503") is a little wider than the code. The seat names this under FOR TUESDAY.

**F6 · Info · one STATUS claim is wrong.**
- The STATUS (Step 4) says README "per caller" was on "1 before, at :268".
- MEASURED at BASE: 2 lines (`grep -i -c 'per caller'` = 2, which are :268 and :285, as the kit's S1 C3 says). At HEAD: 0.
- No effect on the code.

**F7 · Info · the phone has no "wrong keys spend nothing" cell.**
- SO21 (`ST/SignInOnOpenCellTests.cs:533`) pins this for the redirect entry only.
- The phone's shape is identical: the bound sits inside `StartAsync` (`PanelPhoneSignIn.cs:455-457`), which is reached only on `Proven` (`:434-436`).

**F8 · Info · the stored hash bytes are not zeroed.**
- The record bytes returned by the adapter (`SecretStorePanelKeyStore.cs:75-86`) stay in memory after the compare, unzeroed. This matches the landed `SecretStoreCallbackHashStore.cs:36-39`.
- They are hashes of 256-bit random keys, not keys. No action.

## THE QUESTIONS, ANSWERED FROM THE CODE

### 1. D1 to D7 and the PKD-A row; anything of PKD-B?

| Item | Status | Where |
|---|---|---|
| D1 bound per device | YES | Redirect `SV/Oxpd1/PanelSignIn.cs:245` (`"device:" + device`, through `TakeStart` at `:273`). Phone `SV/Oxpd1/PanelPhoneSignIn.cs:455` (`"device:" + device.Serial`), after the resume at `:449-453`. `RemoteIpAddress` count in PanelSignIn.cs / PanelPhoneSignIn.cs went from 1/1 at BASE to 0/0. Control: `SignInRoutes.cs:124` (the agent's) still holds it, 1 at BASE and HEAD. Separate tables: each class keeps its own `Starts` table. The `StartsPerCaller` summary is rewritten (`SignInRoutes.cs:43-47`). No address bound added. |
| D2 1024 | YES | `SV/Panel/PanelDevices.cs:44` `MaxDevices = 1024`; `:169-172` refuses by `SectionKey` ("Suite:Devices"). Both `MaxCallers = PanelDevices.MaxDevices` (`PanelSignIn.cs:226`, `PanelPhoneSignIn.cs:390`). |
| D3 store | YES | NEW `SV/Oxpd1/SecretStorePanelKeyStore.cs`: read-only interface `:12`, adapter `:42`, store resolved per call (`_store()` `:64`), prefix `:47`, name `:95`, 32 or 64 bytes `:80`. |
| D4 proof | YES | `PanelSignIn.cs:284-317`. Shape first `:288`, then store `:296`. With a record, every slot `:305-310` and return at `:311`, before the configured hash at `:315`. |
| D5 failure | YES | `StoreFailed` `:298-300`. Both entries 503 TryLater: `SV/Panel/PanelRoutes.cs:102-104`, `PanelPhoneSignIn.cs:437-439`. |
| D6 wiring | YES | ONE line `SV/ServerHost.cs:104`. `PanelRoutes.cs` changed only at the proof site `:95-105` and its summary `:68`. |
| D7 README | YES | See question 7. |

- **Nothing of PKD-B.** The interface is only `TryGet`. In the added src lines, `.Put(`/`.Delete(`/`enrol`/`rotate` match 1 line, and that line is the summary sentence "Writing a record is the enrolment's, not this interface's" (`SecretStorePanelKeyStore.cs:9-10`). No verb and no Onboarding path. The 11 paths read by GET compare equal the kit's owned set (2 added, 9 modified, 0 deleted or renamed).
- **Beyond the letter of the kit, each declared:**
  - D4: `TakeStart` is a refactor seam with no behaviour of its own.
  - D5: the `if` became a `switch`.
  - D6: cell PK06.
  - None of these widens behaviour.

### 2. Security (the kit's G1 list)

- **Can an unproven request reach the bound?** NO.
  - Redirect: `StartAsync` is called only in `case Proven` (`PanelRoutes.cs:99-101`), and the bound is taken inside it (`PanelSignIn.cs:245-246`).
  - Phone: the same (`PanelPhoneSignIn.cs:434-436`, then `:455-457`).
  - A failed proof spends nothing. SO21 MEASURED by the seat, cell read here: 7 wrong keys, then 6 starts, then 429.
- **Can it reach the store?** YES, once, under the conditions in Q3.
- **Fixed time, every slot, no early exit?** YES.
  - `for (at = 0; at < slots.Length; at += 32) proven |= FixedTimeEquals(...)` at `PanelSignIn.cs:307-310`: a non-short-circuit `|=` with no `break`/`return` in the loop.
  - The configured hash is NOT consulted while a record exists: the return at `:311` comes before `:315`. mConfigFirst reds SO18.
- **Store failure or wrong length gives 503, with no fallback?** YES.
  - `SecretStoreException` becomes `PanelKeyStoreException` (`SecretStorePanelKeyStore.cs:69-72`).
  - A length other than 32 or 64 becomes `PanelKeyStoreException(null)` (`:80-83`).
  - Either way: `StoreFailed` (`PanelSignIn.cs:298-300`), then 503 TryLater on both entries. The hash is computed only after the catch.
  - mFailOpen reds SO20. Other exception types: F5.
- **Texts and logs:**
  - The exception text is fixed: "The panel key store could not be read." (`SecretStorePanelKeyStore.cs:26`). The inner `SecretStoreException` has fixed texts and no inner exception (`src/Datasec.Suite.Secrets/SecretStoreException.cs:4-5, 18-30`).
  - `ToString` is fixed (`:90`). The exception is swallowed at `PanelSignIn.cs:298` and never logged.
  - Added src lines matching a log, event, trace or console call: 0 (control: `ThrowIfNull` 3).
  - The error pages are the landed fixed `ErrorPage` texts.
- **Store name:** `Prefix + Convert.ToHexStringLower(SHA256.HashData(Encoding.UTF8.GetBytes(serial)))` (`SecretStorePanelKeyStore.cs:95`), so it is lower-case hex SHA-256 of the UTF-8 bytes and never the serial. PK01 has a control: a record under the serial itself is not read.

### 3. Tuesday's NAMED question: one store read per unproven, well-shaped request

**MEASURED from the code.** The checks before the read, in order (redirect `SV/Panel/PanelRoutes.cs`; the phone has the same order at `PanelPhoneSignIn.cs:407-432`):
1. HTTPS, else 403 (`:72`);
2. an urlencoded content type, else 415 (`:78`);
3. a form of at most `MaxEntryBytes` = 8192 bytes, else 413 (`:44`, `:84`);
4. no token or one empty token (`:93`);
5. `device` of the device-key rule (`:94`);
6. `device` in the device table, ordinal lookup (`:95`, `PanelDevices.cs:75-79`);
7. exactly one `panelkey` of 43 base64url characters (`PanelSignIn.cs:288`).

Then ONE `TryGet`:
- under `LocalSecretStore`'s single `_gate` lock (`LocalSecretStore.cs:160`);
- with no record, a file-not-found (`FileSecretRecordStore.cs` TryRead `:29-42`);
- with a record, a file read, decode and Data Protection `Unprotect` (`LocalSecretStore.cs:169-176, 890`).

No bound, budget or cache stands before it, and no address bound (Q-A2 = a). The attacker needs only a serial in the table, and serials are not secret.

**Precedent, MEASURED.** The landed callback-credential check already reads the secret store once for EVERY well-formed Basic header, with ANY user name, before its proof (`src/Datasec.Suite.Adapters.Oxpd1.Agents/Callbacks/Oxpd1CallbackCredentials.cs:96-98, 213-214`). That check has no table-membership gate at all. The new read is the narrower of the two.

**Recommendation: acceptable as built. No bound or cache is owed in this lane.**
- Severity: Info, or Minor as a records line if Tuesday prefers it tracked.
- **Why:**
  - Each read is bounded by work the attacker already pays for: a TLS request and an 8 KB form parse.
  - The no-record case is one failed file open.
  - The landed callback route accepts the same cost on a wider input.
  - A pre-proof per-device budget would hand an attacker a lockout of real presses, which is worse than the read.
- **Where to revisit:**
  - If store-lock contention under load is ever measured, the safe remedy is a short-lived in-memory cache of the record per serial (a few seconds, at most 1024 entries), so that reads per window are bounded by table size. It should be built in PKD-B, where the writer lives and can invalidate the cache on enrol or rotate.
  - F1's cell should land first, so that the "shape first" half of this answer is pinned.

### 4. The bound's key, the tables, the 1024 refusal, table growth

- **Key and rate.** The key is `"device:" + <serial>` in both entries (`PanelSignIn.cs:245`, `PanelPhoneSignIn.cs:455`). On the redirect side, `device` equals `held.Serial` byte for byte, because the table lookup is ordinal (`PanelDevices.cs:58, 75-79`). The rate is 6 per 60 s (`SignInRoutes.cs:48`; the window is unchanged).
- **Separate tables, and the resume.** Each class has its own `Starts` `ConditionalWeakTable`, and PD02 MEASURED that they stay apart. The phone's resume returns at `:449-453`, before the take at `:457`, so a resumed entry costs no budget.
- **The 1024 refusal.** It holds: `PanelDevices.cs:169-172`, PK06 (1024 builds, 1025 refused with `Setting == "Suite:Devices"`).
- **Can a caller grow either table with unproven serials?** NO. A key enters a table only after `Proven`, for a serial that the ordinal table holds. So there are at most `table.Count` ≤ 1024 = `MaxCallers` keys, and the `_callers.Count >= MaxCallers` refusal (`PanelPhoneSignIn.cs:673`, and its twin in PanelSignIn.cs) can never turn a proven device away.

### 5. Landed cells; the mutants

- **Landed cells.** 0 test files deleted or renamed (`--diff-filter=DR` = 0). The removed lines across all of `tests/` are exactly 5:
  - two class summaries (label ranges widened);
  - `SO07_one_caller_...` became `SO07_one_device_...` (`ST/SignInOnOpenCellTests.cs:241`);
  - `C12_past_the_per_caller_window...` became `C12_past_the_per_device_window...` (`ST/PanelPhoneSignInCellTests.cs:421`);
  - one comment ("same caller" became "same device").
- No assert was removed or changed, and no double or rig file changed. SO07 and C12 are each exactly the rename the kit asked for, and no wider.
- **Mutants.** RE-READ from the seat's logs `<lane>/logs/mt-*.log` ([FAIL] lines) and the row file `<lane>/scratch/mutants_x336.json`:

| Mutant | Red set | Expected |
|---|---|---|
| mAddress | {SO16} | SO16 |
| mPhoneAddress | {PD01} | PD01 |
| mNoStore | {SO17, SO18, SO19, SO20, PD03} | the same five |
| mConfigFirst | {SO18} | SO18 |
| mOnlyCurrent | {SO19} | SO19 |
| mFailOpen | {SO20} | SO20 (the mutant sits at the `catch` in ProvesDevice, so it covers the store-throws path too) |
| mSharedBudget | {PD02, C12} | = ANSWER-2's `PD02 C12` |

Every run had Total 994, and every red set equals its expected set exactly. Each row's OLD and NEW texts were read and are what their names say.

### 6. Merge onto main d087eb1b

- GET compare `d087eb1b...625f7d44`: diverged, ahead 1, behind 1, merge base 7ff83bac, 11 files.
- GET compare `7ff83bac...d087eb1b` (PR 230) touches 4 files: `src/Datasec.Suite.Sessions/{ISessionSubjects.cs (A), README.md, TokenBroker.cs}` and `tests/Datasec.Suite.Sessions.Tests/SessionSubjectsTests.cs (A)`.
- **Paths both touch: NONE.** The merge is path-disjoint, so it is textually clean.
- No semantic contact found: this head does not call into Sessions. The broker call at `PanelRoutes.cs:118` is unchanged.
- The live main read by GET is d087eb1b.

### 7. README, and repository text

**README:** true to the code.
- `SV/README.md:266-275`: store first, the name rule, slots, fixed time over every slot, the table's hash as fallback, "a key that is not 43 ... reads no store", 503 with no fallback, per device by the proven serial.
- `:291-292`: the phone per device, and 503 as there.
- `:613`: the row says FALLBACK, gives the name form and the 1024 refusal.
- `:746-749`: Limits, no longer one budget; the agent is still per address; one store read per well-shaped request.
- "per caller" lines: 0 at HEAD, against 2 at BASE.
- One slight over-breadth at `:271`: see F5.

**Repository text:** over the 577 added diff lines and the commit message, `B\d{4}`, `X\d{3}`, tuesday, wednesday, `\bseat\b`, kam and kreiser match 0 lines. Controls: the same regex on the planted text "B2778 seat X336" = 1; `device` = 92 added lines and 1 message line.

### 8. Hosted proof on this head (re-read by GET)

- **Check runs on 625f7d44:** 4 in total, run 47838504641 (`ci`, push, attempt 1, success).
  - rules: success, 14:09:38Z.
  - secret-scan: success, 14:10:30Z.
  - linux: success, 14:16:28Z.
  - windows: success, 14:17:41Z.
- **Totals, re-read from the job logs:**
  - linux: `total: 5634` ×2, `failed: 0`, `succeeded: 5630`, `skipped: 4`, `GUARD: clean (48 files)`, oxpd1 46.
  - windows: `total: 5634` ×2, `failed: 0`, `succeeded: 5613`, `skipped: 21`, `GUARD: clean (49 files)`, oxpd1 47.
  - rules: `Ran 162 tests`, `UNIT-TEST FLOOR: ran 162, floor 162`, `RULES: clean (1155 files)`.
  - secret-scan:
    - the planted control fires (`leaks found: 1`, then `PLANTED-CONTROL secret-scan: rc 1`);
    - `500 commits scanned`, `no leaks found` (git), and `no leaks found` (dir);
    - the WRN `leaks found: 25` line belongs to the job's neutral-scan control step, and the job concluded success.
- These numbers equal the STATUS's: 5612 + 22 = 5634; 1153 + 2 = 1155.
- The branch ref `heads/b2772a` holds exactly this one branch, at 625f7d44.

## TESTED (MEASURED here)

- The whole diff 7ff83bac..625f7d44, `src` and `tests`, read in the seat's clone (`git diff`, `git show`).
- The code around each claim at HEAD (`git show <sha>:<path>`):
  - PanelRoutes.cs `:44, :68-125`;
  - PanelPhoneSignIn.cs `:390, :400-475, :636-690`;
  - PanelDevices.cs `:40-175`;
  - LocalSecretStore.cs `:60-186, :885-903`;
  - FileSecretRecordStore.cs TryRead;
  - SecretStoreException.cs;
  - SecretStoreServiceCollectionExtensions.cs;
  - SecretStoreCallbackHashStore.cs;
  - Oxpd1CallbackCredentials.cs `:95-101, :212-214`;
  - TokenBroker.cs `:789-800` (the store read there happens only at restore).
- Counts, each with a control: `RemoteIpAddress` per file at BASE and HEAD; README "per caller"; removed test lines; deleted or renamed files; log calls; PKD-B words; the B-number and seat regex.
- GET: the compare head against main, the compare of PR 230, main's sha, the check runs, the run list, the four job logs, and matching-refs.
- The seat's mutant logs and row file (read only).

## NOT TESTED

- No build, no test run, no mutant run (forbidden by the commission). The mutant results and local totals come from the seat's logs, re-read but not re-run.
- No timing measurement of F4. No load test of the store lock (Q3 is reasoned from the code).
- A real three-way merge was not run: main d087eb1b is not in the seat's clone (`cat-file` failed), so cleanliness rests on the path-disjoint GET compares.
- CodeQL: not run here. The PR's own check will run it.
- The PanelPhoneSignIn.cs and SignInOnOpenCellTests.cs bodies outside the diff hunks and the windows named above were not read whole.

## HOW

- Read only. Git verbs (`log`, `diff`, `show`, `cat-file`, `grep`, `ls-tree`) in `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/.tools/b2772a-x336/clone` (present).
- `gh api -X GET` under `GH_CONFIG_DIR=/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/4_Credentials/.gh-config`.
- Read whole: the commission, the kit B2772A, ANSWER-1, ANSWER-2, the seat's STATUS, and the design note B2768A (all sections).
- No `cd`, no build, no push, no comment, no write except this file and its folder (`mkdir -p`).

GATE B2778-X336: GO WITH FINDINGS
