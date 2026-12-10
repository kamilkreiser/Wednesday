# B3000 RE-CUT: X440's tool STORE rule (RECORDS 4 on the lab), kit B2995A

From B3000 for Tuesday s535, Thu 2026-12-10. Reads and runs went from 21:12:22 to 21:25:25 AEDT. Every clock below was printed by `date` in the command that took the reading. Model claude-opus-5-5.

**Read whole:** the commission, X440's STATUS (`<B>/2026-12-10_B2995A_X440_STATUS.md`, including ANSWER-1), the stamped kit `2026-12-10_B2995A_SEAT-X440_...restyle.md`, B2996's report, `kit-tools-x440/mk2995.py` and `stamp2995.json`. From `vm2995.py` (3322 lines, sha256 d0ff2707...) I read the header, the constants and scripts (1-400), the store, precheck, storecheck, login, run and order code, the fake VM and its dry run, and every selftest store case.

**Fences kept:**
- No az, docker, ssh, deploy or login, and no message.
- In OXPd_2 I used read verbs only: `git -C <lane>/clone show|grep|diff|log` at 46522dcb and 3a52f970, `ls`, `stat`, `cat` and `grep` over `<lane>/logs` and `<B>`.
- I wrote only new files: `kit-tools-x440/mk2995b.py`, `kit-tools-x440/vm2995b.py` and this report. Scratch is under `/private/tmp/claude-501/s/882685201562/scratchpad/b3000/`.
- The old files are untouched: vm2995.py is still d0ff2707..., and stamp2995.json is still c68c11ee....
- No record name is printed here.

## 1. What the 4th record most likely is: a server sign-in session record `sessions/<32 hex>` (DERIVED from code, plus one MEASURED census)

**Why the tool hides it (MEASURED, vm2995.py):** the VM-side js program prints a name only when it is on an allow-list. Every other name prints as one fixed line:

```
vm2995.py:266  if n.startswith("oxpd1/callback-hashes/"):
vm2995.py:267      print("RECORD-NAME oxpd1/callback-hashes/<64 hex, not printed> SERIAL-HASH-MATCH %s" ...)
vm2995.py:268  elif n.startswith("oxpd1/admin/") or n == "entra/client-secret":
vm2995.py:269      print("RECORD-NAME " + n)
vm2995.py:270  else:
vm2995.py:271      print("RECORD-NAME <another name, not printed>")
```

So the hide is default-deny on names. It is not a judgement that the name is a user identity or a secret.

**The RECORDS 3 rule's origin (quoted):**
- vm2995.py:146 `# the server store's three records after kit X237 (RELAYED X237 STORE): read before and after, never written by this kit`
- :148 `STORE_NAMES = sorted([ENTRA_SECRET, "oxpd1/admin/m577", "oxpd1/callback-hashes/<64 hex, not printed> SERIAL-HASH-MATCH yes"])`
- :1192-1193 `if n != 3 or rn != STORE_NAMES: why.append("store before: not X307's RECORDS 3 ...")`
- The X307 kit (`2026-12-06_B2717A_SEAT-X307_...md:19`): "the precheck expects `RECORDS 3` (`entra/client-secret`, `oxpd1/admin/m577`, `oxpd1/callback-hashes/<hash>`, RELAYED X237 STORE)".

**What the running server can write (from code, read at 46522dcb, the image the lab runs).** I grepped every `.Put(` and `.Save(` under `src/`. Excluding the three names js prints, the server host writes these prefixes:

| Prefix | Writer | When |
|---|---|---|
| `sessions/` | `Datasec.Suite.Sessions/SecretStoreSessionRecordStore.cs:14`, `:26` (`Save -> _store.Put(NameOf(id), record)`) | Every sign-in, through `TokenBroker` |
| `universalprint/auto-release/` | `Server/Panel/SecretStoreAutoRelease.cs:24`, `:91` | Only when a user toggles auto release on the settings route (`UniversalPrintRoutes.cs:420`) |
| `oxpd2/solution-refresh/` and `oxpd2/callback-hash/` | `Adapters.Oxpd2/Device/DeviceSerials.cs:16`, `:18` (vault `Server/Oxpd2/SecretStoreDeviceVault.cs`) | OXPd 2 device flows, not the M577's OXPd 1.x sign-in |

Two other prefixes are not written by the running server:
- `oxpd1/panel-key-hashes/`: the host's store has only `TryGet` (`SecretStorePanelKeyStore.cs:57`). It is written by the enrol CLI verb (`Oxpd1EnrolPanelKeyVerb.cs:253`), not by the server.
- `uprint/` (`RegistrationKeys`): it is not wired in `Datasec.Suite.Server` (grep 0).

**The sign-in path writes a `sessions/` record (from code):**
- `PanelSignIn.cs:391` and `PanelPhoneSignIn.cs:797` (panel), and `AgentHandlers.cs:137` (agent), call `broker.SignIn(...)`.
- `TokenBroker.cs:108` calls `StartLocked`.
- `:584` makes `id = Convert.ToHexStringLower(RandomNumberGenerator.GetBytes(SessionIdByteCount))`, with `:18 SessionIdByteCount = 16` (32 lower-case hex).
- `:600` writes it: `if (!WriteLocked(state))` leads to `:684 _store.Save(state.Id, record)`.
- `:100-103`: a new sign-in on the device first ends the earlier one (`EndLocked(earlier, SignOutReason.NewSignIn, ...)`). So two sign-ins (X427's S10 and S11) leave ONE record.
- What the name is: the Sessions README says "`sessions/<id>`, where `<id>` is 32 lower-case hex characters of 16 random bytes made at sign-in ... never the handle, the serial or the user" (`SecretStoreSessionRecordStore.cs:7-8`). It is a random id, not a user identity and not a secret. The record's content (tokens) is encrypted by the store.

**Why it outlived X427 (from code):**
- The host never calls the broker's `Sweep()`. `grep` finds no `broker.Sweep` call; the `Sweep()` calls in `PanelSignIn` and `SignInFlow` are their own tables.
- The broker deletes stale records only at a call that names the session, or in its constructor's restore (`TokenBroker.cs:63` `LastRestore = RestoreLocked();`, `:785` `idle >= _restartWindow` -> deleted).

**MEASURED census:**
- Over every `<B>/*_STATUS.md`, the only READY line with `printer signed in` is X427's: `READY B2978A-X427: number none | printer signed in` (X427 STATUS:78; its S10 15:33 "It looks like the login worked", S11 "I logged in again and all worked").
- X421's READY says `printer not signed in`. X429's says `printer none`.
- So X427 (15:30-15:43) was the first printer sign-in the store ever saw. That fits RECORDS 3 at X426's 14:48 and RECORDS 4 at X440's 21:10.

**Conclusion.** The 4th record is most likely `sessions/<32 hex>`, written by the server at X427's sign-in.
- The other server prefix that is reachable from a user, `universalprint/auto-release/`, needs a user to toggle auto release. X427's relayed photo shows "Universal Print Not available on this printer yet".
- DERIVED from the code and the census, not MEASURED. The new js measures it at the resume, before any write: it prints the class `sessions/<32 hex, not printed> ID-SHAPE yes`, or `PREFIX <one of the server's prefixes|other>` for anything else. Anything but the session class FAILs the precheck, and X440 STOPs with 0 writes.
- **Not a STOP** under commission item 4.

**One risk the rule carries (DERIVED; read before ruling).** The README says session records are "erased ... at a restart for every record not restored" (README:84, :96). The record's idle time is far past 10 minutes, so the broker's constructor WILL delete it.
- The broker is a lazy singleton (`LibraryWiring.cs:58` `AddSingleton(provider => new TokenBroker(...))`). It is built on its first resolve only.
- None of X440's after reads resolves it:
  - GET `/panel/entry` and the empty POSTs return 400 before `PanelRoutes.cs:114`;
  - `/panel/apps` with no session returns 403 at `LiveSessionAsync` `:735` before `:740`;
  - `/oxpd1/signin` and the state route use `Oxpd1SignInFlow` and `PanelPhoneSignIn` (no broker);
  - `/health` does not use it.
- The printer cannot reach the server (no forwarder).
- So the record should survive to js-2 and STORE stays 4 -> 4. If anything did build the broker first, STORE FAILs (4 -> 3) **after the three writes**, a STOP with the VM on the new image. The commission's rule names a lost record as FAIL, so I kept it.
- The first real sign-in tomorrow will build the broker and erase the stale record. The next deploy's precheck will then most likely read RECORDS 3 with 0 sessions, which the rule also passes.

## 2. The rule change

**STORE becomes "the store is unchanged across the deploy":**
- **js (VM side, re-pinned):**
  - it prints `RECORDS-NAMES-SHA <sha256 of the newline-joined sorted names>`, computed on the VM so names never leave it;
  - a `sessions/` name prints `RECORD-NAME sessions/<32 hex, not printed> ID-SHAPE yes|no`;
  - any other unknown name prints `RECORD-NAME <another name, not printed> PREFIX <universalprint/auto-release/|oxpd1/panel-key-hashes/|oxpd2/solution-refresh/|oxpd2/callback-hash/|uprint/|other>`.
- **precheck:**
  - X307's three names must each be there exactly once;
  - the extras allowed are ONLY `sessions/<32 hex, not printed> ID-SHAPE yes`, at most 1 (`MAX_SESSION_RECORDS`: one device, one session, TokenBroker.cs:100-103);
  - anything else FAILs;
  - the count must equal the name lines;
  - it records `store_n`, `store_names_sha` and `store_sessions`, and prints `STORE BEFORE RECORDS-NAMES-SHA <hex>`.
  - PASS text: `... store RECORDS 4: X307's three names plus 1 server sign-in session record(s), names sha256 <12>...)`.
- **storecheck:** it requires
  - the same count;
  - the same RECORDS-NAMES-SHA, equal to the one the precheck recorded;
  - the same printed names;
  - the same bytes (RECORDS-SHA, kept from vm2995 because "unchanged" includes bytes).
  - PASS text: `STORE: PASS (RECORDS N before, N after: the same names, RECORDS-NAMES-SHA kept, the same bytes)`.
- **Defence in depth:** `store_of` FAILs any name line showing 32 or more hex (it was 64). The judges mask any 32+ hex run before printing (`hexmask`).

**One more change, needed for a resume (not in the commission's words; flagged):**
- vm2995 allows ONE login per lane: `vm2995.py:830-831 if os.path.exists(... "login.rc"): die(3, "REFUSED: this lane logged in before (one login)")`. X440 has logged in and out, so the kit's Step 4 `T login` would be refused, and Step 5 cannot run without a login.
- vm2995b allows ONE second login, saved as `login-2` (the first login's files are kept). It is allowed only when:
  - no write was attempted in the lane (empty ledger, no `attempt-*`);
  - an `acct-after` read newer than `login.rc` exists with rc not 0 and the logged-out text;
  - `login-2.rc` does not exist yet.
- `login-2` is refused as a run label.
- X440's lane meets this (MEASURED 21:24:33):
  - `acct-after.rc` = 1, entry `acct-after`;
  - its .err has the logged-out text (count 1);
  - its mtime 1796897460 is later than login.rc's 1796897279;
  - attempt and ledger files: 0.
- **If Tuesday rejects this change, X440 cannot resume in this lane.** It would need a new lane and kit. Say so and I stop.

## 3. Diff by hunk (vm2995.py -> vm2995b.py)
`git diff --no-index --stat`: 1 file, 223 insertions, 27 deletions, 35 hunks (`diff -U0`). The recipe is `mk2995b.py`: 23 exact replacements, each count asserted, on vm2995.py's asserted pin. Re-pinned with `pins2807.py --write`: **js DIFFERS (new pin c0854b2c...), the other 8 the same.**

| Hunk (new lines) | Purpose |
|---|---|
| 2, 8-13 | The header: vm2995b, re-cut B3000, the rule and the login change |
| 155-160 | `SESSION_NAME`, `MAX_SESSION_RECORDS = 1`, with the source lines in comments |
| 255-288 | The js body: `import re`; the `ns` name list; `ns.append` (unreadable and each name); the `sessions/` branch; the `PREFIX` branch; `RECORDS-NAMES-SHA` |
| 409 | PINS js `c0854b2cbcf00034f4e74874e4440f069ad9669ce97639a7c4977e04ee238372` |
| 415-417 | `JS_BODY_PIN` b1e66cd2...; `JS_BODY_2995` 77dd6022... (vm2995's body); `JS_B3000_EDITS` (the four edits, so the selftest can take them out) |
| 850-900 | `do_login`: the second login (`login-2`); `second_login_ok()` |
| 1022 | `do_run`: label `login-2` refused |
| 1183-1212 | `store_of`: the RECORDS-NAMES-SHA line is required; the hex guard is now 32; `hexmask()`; `store_rule()` |
| 1260-1277 | `do_precheck`: the new rule, the record fields and the PASS text |
| 1528, 1536-1548 | `do_storecheck`: masked name print; the RECORDS-NAMES-SHA equality, and equality with the precheck's; the PASS text |
| 2324-2330 | Dry run `through(..., setup=None)` |
| 2539 | The dry-run precheck FAIL text `not X307's three records` |
| 2639-2693 | Dry-run scenarios R15 to R19 (below) |
| 2850-2884 | Selftest: the js-body case against vm2995's body; the js run for real by `/bin/sh` on a planted store (4 records, foreign, bad id shape) |
| 3076-3079 | Planted STORE2 and STORE3 gain RECORDS-NAMES-SHA; STORE4S |
| 3122-3138 | Planted precheck: 1 PASS (3 plus a session) and 8 FAIL controls |
| 3306-3308 | Planted storecheck: added 3->4, another names set, no names-sha line |

Nothing else changed: entries, writes, templates, gate, the jf/jp/upd/back scripts, OLD, the costs and the stamp. `stamp2995.json` is unchanged and still used, so **no stamp2995b.json**.

## 4. Runs (staged copy = the installed bytes plus dep2339.py and stamp2995.json; fake az only)
**Selftest:** `TMPDIR=<new scratch> python3 -I -B vm2995b.py --selftest`, rc 0 (21:21:29 to 21:22:07).
- Last line **`SELFTEST: 369 of 369 PASS`**. FAIL lines 0, PASS lines 369.
- That is B2996's 354 plus 15 new cases: 3 real js runs, 1 precheck PASS with 4 records, 8 precheck FAIL controls and 3 storecheck controls.
- DRYRUN fire: `53 of 53`. DRYRUN refuse: `418 of 418`.
- The planted id and foreign name count 0 in the selftest log and the dry-run output. The in-tool checks count them as present in the fake VM store and absent from every lane file.

**The commission's paths, each fired and quiet:**

| Case | Planted judge | Fake VM, real js |
|---|---|---|
| 3 records | PASS | PASS (existing fire path, STORE 3 -> 3) |
| 4 with `sessions/` | precheck PASS | R15: storecheck PASS 4 -> 4 |
| 4 with a foreign prefix | precheck FAIL; also `other`, bad id shape, 2 sessions, and a session in place of entra | R18: precheck FAIL, then up-img REFUSED, exit 3 |
| A record lost across the deploy | storecheck FAIL (existing 3 -> 2) | R16: 4 -> 3 FAIL, and existing R12 3 -> 2 |
| A record added across the deploy | storecheck FAIL 3 -> 4 | R17: 3 -> 4 FAIL |
| Names set changed with the same count | storecheck FAIL | (planted only) |

**Second login (R19):**
- refused while still logged in;
- rc 0 after LOGGED-OUT, saved as login-2, with both login files kept;
- run label login-2 refused;
- a third login refused;
- refused in a lane with an up-img in the ledger (R19b).

**Mutants, each killed (21:22:45 to 21:24:20):**
- m1 `MAX_SESSION_RECORDS = 9`: 368/369 (two-sessions control);
- m2 no foreign check: 363/369;
- m3 no names-sha equality: 367/369 (planted control plus DRYRUN refuse).

**Re-cut proof:** a second cut from scratch gives the same bytes (`cmp` rc 0), and the installed file gives `cmp` rc 0 against the staged one.

**LIST, PLAN and DRY-RUN last lines:** each is **equal to B2996's S6, character for character** (21:22:37, mac 192.168.20.220 from en0):
- `LIST: 39 entries, 5 write entries (up-img, upd, restart, back, restart-back), 1 probe, 19 refused entries, 0 entries off their form, 7 of 7 read scripts on their pins, 2 of 2 write templates on their pins`
- `PLAN: 48 az commands (3 writes), nothing sent; NEVER RUN ON AZURE`
- `DRY-RUN: the plan above plus 4 way-back az commands (2 writes, conditional); nothing sent, no az called`

The only difference in their bodies is the js line: `SCRIPT js 1914 characters sha256 c0854b2c... = pin`.

**Cosmetic, inherited, no STOP:**
- LIST's js-body label still says "(kit X233's body cb412d68... plus the entra/client-secret branch)".
- `fakeaz` prints "FAKE-BUILD tool vm2995.py".
- The selftest temp prefix is still `b2995a-vm2995-selftest-`.

## 5. New S6 values
- `vm2995b.py` **8e8fb667a5522c0cc0eab5329829012187fd9ef8859486b721cb9ca21a063bc0** (242946 B)
- recipe `mk2995b.py` **bee00be0597a82c00165ef355337546649c5fdd51f99952032b3ec3d4a3d9e1e** (27040 B)
- `stamp2995.json` c68c11eec34eb898c369e5b0d822f52ee8d461ee64ec9fe5e68e634aad45bc75 (unchanged)
- `dep2339.py` d6b09c23...4c40, `clone.py` 6dc83945..., `heavy.py` df9add82... (unchanged)
- Selftest last line `SELFTEST: 369 of 369 PASS`. LIST, PLAN and DRY-RUN last lines as in S6 (unchanged).
- PINS js c0854b2cbcf00034f4e74874e4440f069ad9669ce97639a7c4977e04ee238372. JS_BODY_PIN b1e66cd2f64a3a791b95a3e0137db64b8fb5bb15489cdfb59c310da7c1a1439c.

## 6. ANSWER-2 text for X440 (Tuesday's to send; resume at Step 4 then Step 5)

```
ANSWER-2 (Tuesday s535): resume with the re-cut tool vm2995b.py (B3000). STORE rule now "the store is unchanged across the deploy": X307's three records plus at most ONE server sign-in session record (sessions/<32 hex>, never printed; most likely X427's 15:3x sign-in, DERIVED by B3000 from code); any other extra FAILs. One second login per lane is allowed (saved as login-2), only after your LOGGED-OUT read and with no write attempted.
1. cp -n '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/kit-tools-x440/vm2995b.py' '<lane>/gate/vm2995b.py' (one call); cmp rc 0; sha256 = 8e8fb667a5522c0cc0eab5329829012187fd9ef8859486b721cb9ca21a063bc0. stamp2995.json and dep2339.py in <lane>/gate stay as they are (S6). vm2995.py stays (never deleted, not used again).
2. T' = python3 -I -B '<lane>/gate/vm2995b.py'. Selftest (TMPDIR a NEW scratch folder outside the project) last line "SELFTEST: 369 of 369 PASS"; T' list last line = S6's LIST line exactly.
3. Step 4 again: probes empty, GRANT and SPEND again, clock before 22:30. T' ids; T' gate (GATE: OPEN); T' login must print "LOGIN: the second login of this lane (no write attempted; LOGGED-OUT read acct-after after the first login); saved as login-2" and RC 0. Capture your copy to logs/seat-login-2.txt, never to a logs/<label>.* name the tool writes (D2).
4. Step 5 with NEW labels: acct-1b (account-show, IDENTITY: PASS); do NOT run outside (the tool refuses a second probe; BOUNDARY is on record from 21:08, AuthorizationFailed: run prints "BOUNDARY: on record"); vm-iv-1b, blob-1b, hyco-1b, jf-1b, jz-1b, js-1b, jp-1b; T' pagecheck '<lane>' jp-1b = PAGES-BEFORE: PASS plus your own /oxpd1/signin 302 check; T' precheck '<lane>' jf-1b blob-1b js-1b must print PRECHECK: PASS (expected "... store RECORDS 4: X307's three names plus 1 server sign-in session record(s) ..."; RECORDS 3 "plus 0" also passes). Record the STORE BEFORE lines and RECORDS-NAMES-SHA in STATUS. A FAIL (e.g. "PREFIX universalprint/auto-release/" or "PREFIX other"): Step 8 with labels logout-b, acct-after-b; STOP.
5. Steps 6-8 as the kit, with T' in place of T; Step 7's storecheck is T' storecheck '<lane>' js-1b <your js after label> and must print "STORE: PASS (RECORDS N before, N after: the same names, RECORDS-NAMES-SHA kept, the same bytes)". A STORE: FAIL after the writes is a STOP (logged out first, the VM as it stands; it is not a way-back condition). Step 8 close labels: logout-b, acct-after-b (logout and acct-after are spent).
Holds unchanged: no repository write, no setting changed, no printer call, no forwarder, 443 never opened, no message.
```

## 7. UNMEASURED
- The 4th record's prefix. The new precheck measures it before any write.
- Whether anything builds the TokenBroker between the restart and js-2 (section 1, risk). Derived: nothing does.
- vm2995b's az lines on Azure: they are vm2995's, unchanged, and NEVER RUN ON AZURE by B3000.

Report closed Thu 10 Dec 2026 21:25 AEDT (the last `date` read was 21:25:25).

RECUT B3000: DONE (tool re-cut and green on fakes; resume needs Tuesday's acceptance of the second-login change)
