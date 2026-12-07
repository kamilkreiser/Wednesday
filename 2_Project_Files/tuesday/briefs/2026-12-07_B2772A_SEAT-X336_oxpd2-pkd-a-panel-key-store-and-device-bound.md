From Tuesday, Datasec / OXPd_2. **STATUS is the channel and the wrap**; a question is a last line `STOPPED: NEEDS TUESDAY <one question>`. **Seat X336 (kit B2772A), lane PKD-A of design note B2768A: the panel sign-in starts are bounded per PROVEN DEVICE, not per connection address (owed 391 and PR 223's Minor-A, both entries), and the panel key's hash is read from the host's secret store first (the server half of owed 389).** One commit. Gate **G1 security tier**, round 1 of 2. Model `claude-opus-5-5` (`<project>/CLAUDE.md:7`; routing row C3, `fleet/specs/model-routing.md:93`, an auth design surface). No printer, `az`, Jira, deploy, mail or records file. **This lane WAITS for seat X333's lane (kit B2767A) to land on main** (PARTITION). Marks: MEASURED (sidecar `.measured`), DERIVED, RELAYED, PREDICTED. Drafted read-only for Tuesday s472 (B2772).

## PLACES
**BASE** = S2's main, which MUST hold X333's landing (REFUSE AT ONCE). Every `file:line` below is at `3db58c9373fb271efa0d5e91b60f7a2de907354d` (MEASURED); in the three files X333 also edits, find each line by its ANCHOR text, never by number. `<project>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2` (`2_Project_Files` READ ONLY); `<lane>` = `<project>/.tools/b2772a-x336`; `<clone>` = `<lane>/clone`; `<src>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s472/d2772/kitA-tools` (copy only); `<briefs>` = `<project>/1_Project_Definition/Briefs`; `<tb>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs`; `SV` = `src/Datasec.Suite.Server`, `ST` = `tests/Datasec.Suite.Server.Tests`. Branch `b2772a/x336-panel-key-store-device-bound`, push only it; Tuesday squash-lands (`<project>/CLAUDE.md:82`). Never `cd`.

## THE AUTHORITY (RELAYED; read at source)
`<tb>/2026-12-07_B2768A_PKD-PANEL-KEY-DESIGN.md` sections 2.1, 2.3 and 3 (row PKD-A); `<project>/BACKLOG.md` items **389** (header at 3056), **390** (3063), **391** (3070). PKD-B (the enrolment verb) and PKD-M (a printer-hour read) are NOT this lane's.

## THE CODE AT 3db58c93 (MEASURED)
- Redirect start: `SV/Oxpd1/PanelSignIn.cs:231` takes `RemoteIpAddress` as the caller, `:232` `TryTake(caller)`; `:212` `MaxCallers = 1024`; `ProvesDevice` at `:259`, its fixed-time compare at `:267`.
- Phone start: `SV/Oxpd1/PanelPhoneSignIn.cs:441` resumes a live binder first, `:447` the address caller, `:449` the take, `:389` its own `MaxCallers`, `:394` its own table; the proof call at `:429`.
- `SV/Oxpd1/SignInRoutes.cs:44` `StartsPerCaller = 6`, its summary at `:43` says "remote IP address"; the AGENT's caller at `:120` is out of scope (no key proves it).
- The proof call of the redirect entry: `SV/Panel/PanelRoutes.cs:95` (ANCHOR `PanelSignInRoutes.ProvesDevice(held, One(form, "panelkey"))`, on exactly 1 line). The device is looked up in the table BEFORE the proof (`:94`; phone `:428`).
- Pattern to copy: `SV/Oxpd1/SecretStoreCallbackHashStore.cs` (prefix at `:18`), registered at `SV/ServerHost.cs:103` (ANCHOR `new SecretStoreCallbackHashStore(() => services.GetRequiredService<ISecretStore>())`).
- Configured hash: `SV/Panel/PanelDevices.cs:25`, read at `:151`.
- README (ANCHORS): `SV/README.md:267` "at most 6 starts per caller in 60 seconds", `:284` "most 6 starts per caller in 60 seconds", `:591` the `PanelKeySha256` row, `:718` "bound to its device by a STATIC key", `:724` "per-caller bound of the sign-in starts".
- Rigs: `rig.Store` (`ST/SignInFakes.cs:406`, a `MemorySecretStore`); the phone rig registers its store at `ST/PanelPhoneSignInCellTests.cs:824`. Neither rig file changes.
- Cells that change by design: `SO07` (`ST/SignInOnOpenCellTests.cs:235`) and `C12` (`ST/PanelPhoneSignInCellTests.cs:418`): label kept, "caller" becomes "device" in the name, asserts kept, each named in STATUS.

## THE DESIGN (Tuesday's defaults; S4 may change them)
1. **Bound per device (391, Minor-A).** Both starts key the table by `"device:" + <the serial the proof just passed>`: `device` in the redirect start, `device.Serial` in the phone start. 6 per 60 s per device. The phone bound stays AFTER its resume, so a resumed entry costs no budget. Separate tables per entry (Q-A3). No address bound beside it (Q-A2). `StartsPerCaller`'s summary names the device for the panel starts and the address for the agent's.
2. **Table size (Q-A6).** A device table of more than 1024 entries refuses the build by the key `Suite:Devices`, so every proven device always fits.
3. **Store (389 server half).** NEW `SV/Oxpd1/SecretStorePanelKeyStore.cs`: an internal read-only interface plus its adapter over `ISecretStore`, resolved per call (the callback store's form). Name: `oxpd1/panel-key-hashes/` + lower-case hex SHA-256 of the serial's UTF-8 bytes; never the serial. Value: 32 bytes (current) or 64 bytes (current, then pending: Q-A4). Writing is PKD-B's, not built here.
4. **The proof (Q-A1).** Key shape first (43 base64url characters) with no store read; then the store; with a record, the key's SHA-256 is compared in fixed time against EVERY slot (no early exit) and the configured hash is NOT consulted; with no record, the configured `PanelKeySha256` as today; neither: not proven.
5. **Store failure (Q-A5).** A `SecretStoreException` or a value that is not 32 or 64 bytes: both entries answer `503` TryLater (the landed error page), start nothing, ask Entra nothing, never fall back to configuration. Fixed texts; no serial, name, key or hash in any text or log.
6. **Wiring.** ONE registration line beside the callback store's in `ServerHost.cs`; `ProvesDevice` takes the store; its two calls pass it; `PanelRoutes.cs` changes at its one proof call and that call's 503 only.
7. **README:** the two bound sentences, the `PanelKeySha256` row (the store first, this row the fallback) and the Limits paragraph (`:718-727`: the connector no longer merges every printer into one budget; the key is still static, owed 390).

## OWNED PATHS (a property, then at least these)
Only files that carry PKD-A's change, or a cell that pins it: the 11 rows of `<src>/owned_x336.txt` (2 A, 9 M). Never: `ST/SignInFakes.cs` (X334's), `ST/PanelFakes.cs` and X333's other files beyond the three shared ones above; `src/Datasec.Suite.Identity.Entra/**`; `src/Datasec.Suite.Onboarding/**` and `Oxpd1OnboardAgentVerb.cs` (PKD-B); a deleted cell; a lock file; `.github/**`; `build/**`. Any other shape: prove it meets the property or STOP.

## REFUSE AT ONCE (Step 0, before `<lane>` exists)
- A slot is unfilled, or the last line is not `READ-WHOLE-BY-TUESDAY: DONE`.
- A `<src>` file differs from S6.
- `<lane>` exists.
- X333 has not landed: `gh api -X GET 'repos/datasecau/OXPd_2/contents/src/Datasec.Suite.Server/Panel/ScanResultRoutes.cs?ref=<S2 sha>'` fails (control: the same GET of `ServerHost.cs` succeeds).
- `matching-refs/heads/b2772a` by `gh api -X GET` has a length other than `0` (control `heads/b27`).
- `gh` is not logged in under `GH_CONFIG_DIR='<project>/4_Credentials/.gh-config'`.
- `<project>/.tools/dotnet/dotnet --version` is not `10.0.404`, or `<project>/.tools/heavy-slots` is not `2`.
- An `OXPd2` pane is live that S3 does not allow.

## THE WORK
0. The FIRST line of `<briefs>/2026-12-07_B2772A_X336_STATUS.md` is `PROGRESS B2772A-X336: PENDING`, written within 5 minutes. Then REFUSE AT ONCE. Then `cp -n` this kit into `<briefs>` and `cmp` it. Each step ends with a `WORKING:` line whose clock comes from `date` in the same command.
1. **Setup and PRIOR WORK.** Make `<lane>/{logs,scratch,_quarantine/locks,dotnet-home}`. `cp -Rc '<src>' '<lane>/gate'`, sha256 each file. `python3 -I '<lane>/gate/clone.py' '<clone>' seat`; `switch -c` the branch at S2. PRIOR WORK: the `b2772a` refs; `git -C '<clone>' --no-optional-locks grep -c -F 'panel-key-hashes' HEAD -- src` prints nothing, rc 1 (control: `'callback-hashes'` prints rows); `<briefs>` holds no `x336` name. Each ANCHOR of THE CODE is on exactly 1 line at S2 (`grep -c -F`), else STOP. BASE run (HEAVY): locked restore, build, the Server test executable, `Total:`.
2. **Read** THE AUTHORITY and every owned file. Write `<lane>/scratch/predictions_x336.txt`: each new cell's red or green on BASE, the totals, and rules `<BASE rules> + 2`.
3. **Red first on BASE's product** (cells write store records through the rig's store under the literal name rule):
   - `SO16`: two devices of the table behind ONE address; device A's seventh start in a minute is 429, device B's first is 302.
   - `SO17`: a store record proves a device whose table entry has no `PanelKeySha256`.
   - `SO18`: with a record, the configured key is refused (400 SignInAgain) and the stored key starts.
   - `SO19`: the pending slot of a 64-byte record proves.
   - `SO20`: a 31-byte record with a valid configured key answers 503 TryLater, 0 Entra starts.
   - `SO21`: seven wrong-key POSTs spend nothing; the right key then starts (PREDICTED green on BASE: it pins the order).
   - `PD01` (phone): two devices behind one address each get 6. `PD02`: six redirect starts leave the same device's phone budget whole (PREDICTED green on BASE). `PD03`: a store-held key proves the phone entry.
   Labels SO16-SO21, PD01-PD03, PK01 on are free (MEASURED). A predicted red that passes, or a `Total:` of 0, is a STOP.
4. **Green.** Build THE DESIGN to `0 Warning(s)`. New `ST/PanelKeyStoreCellTests.cs` (`PK01` on; it names the new class, so it is written here): the name rule (no serial in the name), 32 and 64 bytes read, every other length a failure, a store that cannot open fails the call, `ToString` fixed. Rename SO07 and C12 per THE CODE.
5. **Mutants** (`<lane>/gate/mutants_c3.py`; rows in `<lane>/scratch/mutants_x336.json` after Step 4; compile each NEW text once; a compile error is a STOP question, never your own fix):
   - `mAddress` (redirect caller back to the address): SO16.
   - `mPhoneAddress`: PD01.
   - `mNoStore` (configuration only): SO17, SO18, SO19, SO20, PD03.
   - `mConfigFirst` (the configured hash also accepted when a record exists): SO18.
   - `mOnlyCurrent` (pending slot ignored): SO19.
   - `mFailOpen` (a malformed record counts as none): SO20.
   - `mSharedBudget` (the phone takes the redirect's table): PD02.
   The last line is `MUTANTS: 7 of 7 MATCH, 7 of 7 undone equal`.
6. **Chain** in the forms of X316's kit Step 6 (`<tb>/2026-12-07_B2730C_SEAT-X316_oxpd2-server-printer-calls-addressing-2004.md:129`), owner word `'B2772A seat X336'`: `git add` by name; locked restore (lock files equal BASE), build; the whole solution `failed: 0`; publishes, then `release_guard.py`; `unittest` 162; `repo_rules.py .` = BASE's rules + 2.
7. **CHECKS:** OWNED PATHS by program, with a control; `gitleaks git --staged` clean (planted-token control); `words.py` on the added lines and the message. CodeQL local: NOT RUN.
8. **Commit, MAIN MOVED, push, hosted.** ONE commit with `-F '<lane>/gate/commit-message-x336.txt'`, under the repo's configured identity only (never `git -c user.*`, never `GIT_AUTHOR_*`/`GIT_COMMITTER_*`); print `git log --format='%h %ae | %ce' -1`. Fetch main: a landing on an owned path is `STOPPED: NEEDS TUESDAY main moved under <path>`; any other landing follows S3. Push by sha, no force; the compare reads ahead 1 behind 0. `python3 -I '<lane>/gate/hosted3.py' <sha40> '<lane>/logs/hosted' --wait --total <BASE total + new cases> --rules <BASE rules + 2> --skipped-linux 4 --skipped-windows 21 --unit 162 --floor 162 --hardened-scan --guard-linux 48 --guard-windows 49`, BASE's numbers re-derived by GET from BASE's push run (at 3db58c93 run 47803146391 read total 5552, rules 1148: MEASURED from its saved logs). A red run is a STOP; never re-run it.
9. **CONTEXT BAND:** start no new step at about 70%. At about 75%, stop at a safe point and write `<briefs>/2026-12-07_B2772A_X336_HANDOVER.md`.
10. STATUS has a section per step, plus PRIOR WORK, 247, 204, DEVIATIONS, NOT RUN and FOR TUESDAY. **The LAST LINE is exactly one of:** `READY B2772A-X336: <sha40>` | `STOPPED: NEEDS TUESDAY <one question>` | `BLOCKED: <reason>` | `HANDOVER B2772A-X336: next <step> | done <steps>`.

## HEAVY
ONE OXPd heavy slot, only through `<lane>/gate/heavy.py`, as X316's kit line 145. Every restore carries `CI=true`, `--locked-mode` and `-p:NuGetAudit=false`; a restore error other than NU1900 is a STOP. Local reds of class 247 (a Server.Tests cell at its 120 s bound with a CELL-WATCH `step start` line) and of class 204 (a lone red of `ContextTests.N08`, `.N14`, `ScanTests.S08`, `.S11`, `WriteTests.W05` or Lab `Oxpd1WriteTests.V04`) are RECORDED, not a STOP. Every hosted red is a STOP.

## PARTITION (by program: `s472/d2772/disjoint2772.py` over main's tree at 3db58c93)
- X336 against X333 (kit B2767A): **3 shared files**, `PanelRoutes.cs`, `ServerHost.cs`, `SV/README.md`. So this lane waits for X333 to land: the proof call, the store's registration and the README's bound sentences cannot be written without them.
- X336 against X334, X335, X337 (kit B2772B) and X332 (no repository write): 0 shared files.
- Control: planting UPSD-B's `ServerHost.cs` into X337 raises X337-X336 to 1. Q-A7's split set reads 0 against X333.

## STANDING LINES AND HOLDS
No message to any human. Never skip a failure. Never delete (MOVE to quarantine). Every count carries a control. No B-number, seat id or name goes in repository text. Write STATUS via a temp file and `os.replace`. **No history.md entry, even at wrap: STATUS only.** A READY without PRIOR WORK is returned. **Who else can call this with a value they choose:** any client posts `device` and `panelkey`. The table lookup precedes the proof, so the store is read only under a name of a table device, and only for a key of the right shape; the bound is keyed by the PROVEN serial, so a client without the key spends no device's budget. If a step needs a request value anywhere else: STOP. Nothing here deploys: the test server and seat X332's printer hour (Tue 2026-12-08) are untouched, and under Q-A1 (a) the M577's configured key keeps working after any later deploy.

## FOR RECORDS / FOR TUESDAY
- 391 and Minor-A close on landing. 389 stays open (enrolment, PKD-B). 390 stays open; its records line: **390's premise is wrong**: a server context id cannot reach a top-level button POST (HP text, design note 2.2); a records pass amends it. Nothing here edits BACKLOG.
- Owed, not this kit: PKD-B (its own kit, after this lands); PKD-M (a read at a printer hour: Tuesday's card or kit); re-enrolling the M577 (a device write, after PKD-B).
- G1 security questions: can an unproven request reach the store or the bound; is every slot compared in fixed time; can a store failure let a superseded key in; does any text hold a key, hash, serial or name; was a landed cell weakened (SO07 and C12 changed by design).

## Questions with defaults
- **Q-A1 (STOP-class):** the store first; the configured hash only when the store holds no record. (b) store only (the M577 is refused until re-enrolled); (c) configuration only (389 stays as it is).
- **Q-A2 (STOP-class):** no address bound beside the device bound. (b) keep one, raised to about 60 a minute.
- Q-A3: separate budgets per entry. (b) one shared budget of 6 per device.
- Q-A4: two slots in one record of 32 or 64 bytes. (b) one slot.
- Q-A5: a store failure is 503 TryLater with no fallback. (b) treated as no record (fails open to the configured key).
- Q-A6: a table over 1024 devices refuses the build. (b) size the tables to the table.
- Q-A7: wait for X333 to land. (b) build now only the bound (the 6 files of `owned_x336_split.txt`, README owed to a records pass), and the store after X333.
- Q-A8: push when green, if nothing else blocks.

## Stamp
- (S1) STAMP: Tuesday s474 at 00:27 (Tue 2026-12-08), kit read whole by the Read tool. CORRECTIONS (wording, not new behaviour): (C1) Step 0's branch check is `gh api -X GET 'repos/datasecau/OXPd_2/git/matching-refs/heads/b2772a'` (the `git/` segment was missing; without it both the check and its control answer 404). At the stamp it read 0, control `git/matching-refs/heads/b27` read 21. (C2) Main has moved past the drafting base 3db58c93 by PRs 227, 228 and 229 (ahead 3, behind 0, 29 files). Of the 11 owned paths, the files that moved are exactly the three named in PARTITION (PanelRoutes.cs, ServerHost.cs, SV/README.md), found by program with a control. Every 'waits for X333' line is now history: X333 LANDED (PR 228; ScanResultRoutes.cs present at S2). (C3) Anchors at S2: the proof call is PanelRoutes.cs:96 and the callback store's registration is ServerHost.cs:103, each on exactly one line. README: 'at most 6 starts per caller in 60 seconds' is on :268. The phone's sentence is :285, but its anchor 'most 6 starts per caller in 60 seconds' ALSO matches :268, so Step 1's one-line rule applies to that README anchor as 'most 6 starts per caller in 60 seconds, counted apart' (1 line, :285). The PanelKeySha256 row is the table line holding 'Suite:Devices:<i>:PanelKeySha256' (:606). 'bound to its device by a STATIC key' is :733. 'per-caller bound of the sign-in starts' is :739. A count other than 1 on THESE anchors is the STOP. (C4) Who-decided grep: 0 hits (control 'tuesday' 10). The commit message holds no B-number, seat id or seat name (0 hits; control 'device' 1).
- (S2) BASE (main after X333's landing, its push run and its totals): main 7ff83baca69a93b032b0b1769daa669a76bf9b21 (PR 229; PRs 227 and 228 before it, X333's landing = PR 228 76bc5667), one parent, read by gh api GET at the stamp. Its push checks: 7 of 7 success (main_checks_wait, MAIN GREEN, read 00:26:51 from the tool's own line), ci push run 47828944636. BASE's hosted total and rules are re-derived by GET from run 47828944636's logs (the Step 8 numbers 5552 and 1148 are of 3db58c93 and are SUPERSEDED: three PRs landed since).
- (S3) PANES (OXPd panes allowed beside you, and which heavy slot is yours): None live at the stamp (cockpit.sh status: only the tuesday pane). Yours is heavy slot 1. Allowed beside you: one other OXPd heavy seat in slot 2 (X337 UPSD-A, kit B2772B, 0 shared files), drafter or records seats with no build, and seat X332 (kit B2758B, the M577 phone sign-in hour Tue 08 Dec about 09:30 to 11:30, NO repository write, test server only). Any other OXPd2 pane: STOP.
- (S4) Q-ANSWERS: Tuesday's rulings (s474, inside commissioned work; Kam has not ruled on these): Q-A1 = a (store first, the configured hash only when the store holds no record, so the M577's key keeps working). Q-A2 = a (no address bound: behind the connector every caller is 127.0.0.1 and the host refuses forwarded headers, design note B2768A 2.3). Q-A3 to Q-A8 = the defaults (a). FOR G1, NAMED, NOT A NEW BEHAVIOUR: with the store in place, an UNPROVEN request carrying a table serial and a well-shaped key now causes one secret-store read before it is refused. The design note's 'an unproven request reaches nothing costly' was written before the store existed. Do not add a bound or cache for it. Write it under FOR TUESDAY as a G1 question.
- (S5) MODEL-AND-LEVEL: claude-opus-5-5 (newest Opus in models_latest.json, read at the stamp), routing row C3, gauge 7d 77% at the stamp; WED_USAGE_STOP=100 (Datasec two-accounts grant).
- (S6) TOOLS-SHA: sha256 of <src> at the stamp: clone.py 6dc8394528ea9f94…, commit-message-x336.txt 0ae54839f2eb8232…, heavy.py df9add82469efad0…, hosted3.py 969fe376db2f8823…, mutants_c3.py 08e43be70cb1e3e8…, owned_x336_split.txt 90feda14d4cc1f88…, owned_x336.txt b68264eaac5a9967…, words.py 1863886bb7e2a421… (first 16 hex each; compare by prefix; 8 files).
- (S7) HARD-STOP (latest start, push-by, READY-by, hard stop): latest start 02:30, push-by 06:30, READY-by 07:30, hard stop 08:30 (Tue 08 Dec; ends before X332's printer hour). Past the hard stop: HANDOVER, never a half step.

**Launch (Tuesday), after the Stamp, after X333 has landed and when a heavy slot is free:** `bash /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/launch_when_cool.sh Datasec/OXPd2-X336 "WED_USAGE_STOP=100 CLAUDE_CONFIG_DIR=/Volumes/Datasec_DEV/TUESDAY/4_Credentials/.claude BRIEF_SEAT_LEVEL=opus bash '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/brief_seat.sh' '/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2' '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-07_B2772A_SEAT-X336_oxpd2-pkd-a-panel-key-store-and-device-bound.md'"`. Your commission is THIS file (read-only).

READ-WHOLE-BY-TUESDAY: DONE
