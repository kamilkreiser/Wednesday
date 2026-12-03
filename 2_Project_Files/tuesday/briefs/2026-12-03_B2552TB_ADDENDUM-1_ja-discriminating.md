# ADDENDUM-1 to kit B2552TB (seat X232): the `ja` read made DISCRIMINATING; az2552.py re-pinned

Written 2026-12-03 by tool drafter B2552T for Tuesday s372. The drafter's first `date` printed `Thu  3 Dec 2026 20:25:46 AEDT` and its last proof run printed `20:30:01 AEDT`. **NEVER RUN ON AZURE:** the drafter made no az, device, printer or relay call. This addendum governs where it differs from the kit. **Every other step, check, write, hold and Stamp slot of kit X232 is unchanged.**

## Why (seat X232's STOP, read whole in its STATUS)
Seat X232 stopped at Step 4 with `PRECHECK-B: FAIL (the agent route did not answer 503 before V-b ...)`. It had made 0 Azure writes and was logged out. `ja-1` read `AGENT-HTTP 401`.

The cause was the tool's synthetic Basic value, `x232-synthetic:x232-not-a-password`. Its password is 19 characters. The server refuses that SHAPE before it touches the store, so the read answered 401 both before and after V-b and could not discriminate. The drafter's first build never read `TryRead`, and its fake answered on store state alone. Both are fixed below.

## The source (OXPd main `86a7a2f13df587f4852a81c0a2300ab05f8b4a54`)
These are the VM image's sources, read by `gh api -X GET .../contents/<path>?ref=86a7a2f1` at 20:25:46. Copies are in `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s372/d2552T/src86/`, and every line below is MEASURED by `cat -n` / `awk NR==`.

**Order:** (1) the shape check, (2) the store is opened, inside the hash lookup, (3) the hash is compared. The shape check alone answers 401 without opening the store. Only a well-formed value reaches the store.

- **The route** (`src/Datasec.Suite.Server/Oxpd1/AgentRoute.cs`):
  - `:46` `catch (Exception) when (!body.WasRead)`
  - `:48` `// No byte of the body was asked for: the credential's store (or the handler factory) failed. A fixed status.`
  - `:49` `context.Response.StatusCode = StatusCodes.Status503ServiceUnavailable;`
- **The checked endpoint** (`src/Datasec.Suite.Adapters.Oxpd1.Agents/Callbacks/Oxpd1CheckedAgentEndpoint.cs`):
  - `:40` `if (!credentials.TryVerify(authorization, out string device))`
  - `:42` `return Refused();` This is the 401: `RefusedStatus`, per seat X232's STATUS `:13`.
- **`TryVerify`** (`.../Callbacks/Oxpd1CallbackCredentials.cs`):
  - `:96` `bool wellFormed = TryRead(authorization, out string user, out string password);`
  - `:98` `byte[]? stored = wellFormed ? StoredHash(user) : null;` **The store is touched only when the value is well-formed.**
  - `:100` `bool accepted = wellFormed && stored is not null && equal;`
- **The shape `TryRead` requires** (same file):
  - `:184` `if (!IsDeviceKey(name) || !IsPassword(secret))`.
  - The device key: `:68`-`:72` 1 to 64 characters, `char.IsAsciiLetterOrDigit(c) || c == '-'`.
  - The password: `:36` `public const int PasswordLength = 43;` and `:128`-`:129` `password.Length == PasswordLength && password.All(c => char.IsAsciiLetterOrDigit(c) || c == '-' || c == '_')`.
  - The base64 text: `:153` letters, digits, `+`, `/` and `=` only.
  - The decoded bytes: `:170` printable ASCII only.
  - The whole value: `:141` at most 256 characters.
- **The lookup opens the store:**
  - `:213`-`:214` `StoredHash` calls `store.TryGet(deviceKey, ...)`.
  - `src/Datasec.Suite.Server/Oxpd1/SecretStoreCallbackHashStore.cs:31` `if (!_store().TryGet(NameOf(deviceKey), out SecretValue? secret) || secret is null)`. The factory resolves `ISecretStore` (`src/Datasec.Suite.Secrets/SecretStoreServiceCollectionExtensions.cs:19`-`:25`), and its singleton builds `new LocalSecretStore(options)`.
  - **Before V-b:** `src/Datasec.Suite.Secrets/LocalSecretStore.cs:68` `if (string.IsNullOrWhiteSpace(options.RootFolder))` and `:70` `throw new SecretStoreException(SecretStoreError.InvalidConfiguration);`. The exception escapes before any body byte is read, so the route answers **503**.
  - **After V-b:** the store opens. `LocalSecretStore.cs:163`-`:166` show that a name with no record gives `value = null; return false;`. Then `stored` is null, `accepted` is false, and the endpoint answers **401**.

**Verdict: the read DISCRIMINATES.** It needs a value of the valid shape whose device key has no hash in the store.

## What changed in az2552.py
- **The synthetic credential.**
  - `SYNTH_USER = "x232-synthetic"` is a valid device key. It is synthetic: it is NOT the M577's serial, which is 10 letters and digits, and it was never issued.
  - `SYNTH_PASS = "x232SyntheticNotIssued" + "A" * 21` is 43 characters of the required alphabet.
  - `SYNTH_BASIC` is their base64: `eDIzMi1zeW50aGV0aWM6eDIzMlN5bnRoZXRpY05vdElzc3VlZEFBQUFBQUFBQUFBQUFBQUFBQUFBQQ==`, pinned as `PINS["ja-synth"]` `01e31bb0ec9373144fd558d4c9115919fe9d8025a194414b17d3891037f6ae36`.
- **`basic_shape_ok()` mirrors `TryRead`'s rules (above).** `render_ja` refuses a value that is off its pin or off that shape.
- **Unchanged:**
  - The `ja` template (pin `81ff6711...`) and every entry's argv. The new value fills the same `@SYNTH@` slot.
  - Every other script, `ORDER`, `WRITES`, the lanes, and every x231 entry. In-process comparison against the first build `755454e2...` read True for all of: the x231-lane entries, every `ENTRIES` argv, `ORDER`, `PLAN["x231"]`, `WRITES`, the `ja` template, and the other scripts.
- **The fake az's `curl` now answers as the source does:** 401 for a value off `TryRead`'s shape; otherwise 503 while the store cannot open and 401 once it opens.
- **New selftest cases:**
  - The new value has the valid shape.
  - Controls that must refuse: the first build's value, a `+` in the password, `_` in the device key, and `render_ja` given the first build's value.
- **Two new mutants:** m12 restores the 19-character password; m13 drops the shape and pin check.

## The proof (MEASURED; scratch `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s372/d2552T/a1b/`)
- **`az2552.py` sha256 `83fa8dfb490fbad52366a0f47423bbd5fd14f4641d86feab88c4cdd5c34e5855`.** The first build was `755454e2...`. `dep2339.py` and `envsecret.py` keep their pins.
- `--selftest`: `SELFTEST: 82 of 82 PASS`.
- `list`: `LIST: 37 entries, 7 write entries (...), 1 probe, 15 refused entries, 0 entries off their form, 5 of 5 read scripts on their pins, 3 of 3 write texts on their pins`.
- Dryruns:
  - `DRYRUN x231 fire: PASS (24 of 24 ...)`
  - `DRYRUN x231 refuse: PASS (56 of 56 ...)`
  - `DRYRUN x232 fire: PASS (39 of 39 ...)`, which printed `BEFORE agent route HTTP 503` and `AFTER agent route HTTP 401`
  - `DRYRUN x232 refuse: PASS (47 of 47 ...)`
- With the real az first on PATH: rc 4, `DRYRUN: REFUSED the az first on PATH is the REAL az (...)`, and nothing was created.
- Mutants (`mutants_az2552.py` sha256 `00cad013...`): `MUTANTS: 13 of 13 KILLED`. The unmutated control passes 82 of 82.

## The new expectations (wording of the judges unchanged)
- **PRECHECK-B (Step 4):** `BEFORE agent route HTTP 503 (PREDICTED 503: the store cannot open)`, then `PRECHECK-B: PASS (...)`. The VM's `compose.json` holds 0 `Secrets__` keys (X232's `jv-1`), so `RootFolder` is unset and the store throws.
  - 401 here means the value did not reach the store, or a store opened that V-b did not make. Either one: STOP, nothing written.
  - Any other status: STOP.
- **SERVICES (Step 8):** `AFTER agent route HTTP 401 (want 401: the store opens)`, then `SERVICES: PASS (...)`.
  - 503 after V-b means the store still cannot open (the key file, the folder, or the parent-folder rule). STOP, the VM as it stands.
- **UNMEASURED on the VM:** both answers are DERIVED from source and the fake. No real run has yet sent a well-formed value.

## The relaunch rule for seat X232 (its EXISTING lane `<project>/.tools/b2552tb-x232`)
The seat stopped at Step 4 before any write. The lane holds logs, `judged/preb.json` (FAIL), `ids.json`, `gate.json` and the source copies. Relaunch in the same lane, in this order (one simple command per call):

1. **Wait for Tuesday's ANSWER.** It must name sha256 `83fa8dfb490fbad52366a0f47423bbd5fd14f4641d86feab88c4cdd5c34e5855`. Then:
   - Move the old gate copy aside: `mv -n '<lane>/gate/az2552.py' '<lane>/_quarantine/run1/az2552-755454e2.py'`. Make `<lane>/_quarantine/run1` with mode 700 first. Never delete.
   - `cp` the new tool from `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s372/d2552T/seat-tools/az2552.py` to `<lane>/gate/az2552.py`.
   - Print its sha256, which must equal the ANSWER's. `dep2339.py` and `envsecret.py` in `<lane>/gate/` stay as they are.
2. **Re-run `T list`.** It must print `0 entries off their form` and `3 of 3 write texts on their pins`.
3. **The tool allows ONE login per lane** (`logs/login.rc`). Move the first run's four files aside, each with `mv -n`, into `<lane>/_quarantine/run1-login/` (mode 700): `<lane>/logs/login.rc`, `login.out`, `login.err`, `login.cmd`.
   - Then `T gate '<lane>'` and `T login '<lane>'`.
   - The drafter measured this path on a dryrun lane that ended logged out. Results: login rc 0, `acct-1b` rc 0, `kv-1b` rc 0 with the boundary proof still on record, `logout-b` rc 0, `acct-after-b` `LOGGED-OUT: PASS`.
4. **Do not run the boundary probe again.** The first run's `outside` refusal stays on record and is accepted. A second probe is refused: rc 3, `REFUSED: the probe ran before in this lane`.
5. **Every label used in the first run is refused** (`REFUSED: label used before`). Use the suffix `b`:
   - Step 3: `acct-1b`.
   - Step 4: `kv-1b`, `roles-1b`, `hs-1b`, `ht-1b`, `jv-1b`, `jl-1b`, `j1-1b`, `ja-1b`, then `T precheck-b '<lane>' kv-1b roles-1b hs-1b ht-1b jv-1b jl-1b j1-1b ja-1b`. This rewrites `judged/preb.json`.
   - Step 14: `logout-b`, `acct-after-b`.
   - Steps 5 to 13 use the kit's labels unchanged, because none of them was used.
6. **The REFUSE-AT-ONCE line "`<lane>` exists without a HANDOVER" does not apply to this relaunch.** The lane exists by this addendum. The STATUS exists, so the seat continues it: a new `## RELAUNCH (ADDENDUM-1)` section, then Steps 3 to 16, built whole and moved into place with `os.replace`.
7. **Every other REFUSE-AT-ONCE check of the kit still applies:** X226 and X231 READY; no az or lab azbridge process; no X226, X227, X228 or X231 pane; Stamp S6, as Tuesday re-stamps it.

READ-WHOLE-BY-TUESDAY: DONE by Tuesday s372 20:34 (Read tool, lines 1-40 and 41-97). Verified by Tuesday: az2552.py sha256 83fa8dfb490fbad52366a0f47423bbd5fd14f4641d86feab88c4cdd5c34e5855; selftest 82 of 82 PASS; dryruns x231 fire 24/24, refuse 56/56, x232 fire 39/39 (BEFORE 503, AFTER 401), refuse 47/47 with the fake first; real az first -> rc 4; source at 86a7a2f1 read by Tuesday: Oxpd1CallbackCredentials.cs :36, :68-72, :96-100, :128-129 and AgentRoute.cs :46-49.
