STARTABLE: NO until (1) kit X236 has landed on main (BASE = its squash; the README is shared), (2) Tuesday has read the lane against the product owner's 14:35:44 token words (TOKEN CUSTODY below) and cleared it, and (3) Tuesday stamps S1 to S9

# B2573 DRAFTER REPORT (read-only drafter, Opus, for Tuesday s377)

Drafter's first `date`: `Fri  4 Dec 2026 14:33:21 AEDT`. The kit was finished and `stamp_check.py` returned rc 0 ("129 claims, 129 measured, 0 not measured") at about 14:46 AEDT. Origin main was re-read at `14:46:41`: `1f21ed82abcc179ed5009cf50c1edea5c938d76f`, 0 open PRs. X236's STATUS last line read `WORKING: ... 14:38:17 ... Step 5 mutant run`.
Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-04_B2573_SEAT-X239_oxpd2-secret-put-entra.md` (+ `.measured`). Seat **X239**: the highest SEAT-X in Tuesday's briefs and OXPd `Briefs/` is 238. `matching-refs/heads/x239` 0, `/b2573` 0 (control `/b25` 24). `.tools` names `x239|b2573` 0 (control `x23` 7). Scratch: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s377/d2573/` (`base/` = main tarball, 1352 entries, 0 key paths; `card-entra.txt`; `measure1.txt`).

## BLUF
1. **The change is small and exact.** In `src/Datasec.Suite.Server/Oxpd1/Oxpd1OnboardAgentVerb.cs`, `secret-put` gets a new constant: `EntraClientSecretName = SecretClientCredential.DefaultSecretName` (the reader's own constant). It also gets a predicate, `IsImportName`, that admits names starting with the prefix `oxpd1/admin/` OR a name exactly equal (ordinal) to that constant. The predicate replaces the check at `:134`. Two README sentences change and one test file is added. 3 paths, 9 cases in 4 cells (EV01 to EV04), 6 mutants.
2. **"Read back by the credential's path" is a real cell (EV03).** The verb puts the value. Then the public `SecretClientCredential(store)` → `EntraTokenClient` → `AppTokenSource.GetTokenAsync` runs over an in-memory handler. The cell asserts that the form's `client_secret` equals the value. A second row checks that after a rotation (a second put) the newer value is sent. The test project has no InternalsVisibleTo of the Entra module, so the public path is the only one open.
3. **The red proof is behavioural.** The cells never name the new member, so they compile against BASE's product file. Predicted at BASE: EV01, EV03 (both rows) and EV04 red; EV02 green.
4. **File overlap with X236:** `src/Datasec.Suite.Server/README.md` only (different lines). So BASE = main after X236's squash, and the README is located by text, not by line number. Heavy work goes through `heavy.py` slots (the wave lock).
5. **The token-custody point (below) is the real gate.** This lane changes no token path. But it is the last code piece before the server can redeem sign-in codes and hold users' tokens in its store, and that is in tension with the 14:35:44 words.

## TOKEN CUSTODY (main `1f21ed82`; what the server does once its store holds `entra/client-secret`)
- **The code:** Microsoft redirects the device's browser to OUR `/oxpd1/signin/callback`. The server reads `query["code"]` (`SignInRoutes.cs:147`) and redeems it itself: `signIn.CompleteAsync(state, code, …)` (`SignInRoutes.cs:176`). The client secret is read from the store at every token request (`SecretClientCredential.cs:45`) and put in the form (`:61`). The code can reach a log only under a provider-scoped logging rule (README `:525` to `:538`, cell S23).
- **The tokens:** the access and refresh tokens come back to the server.
  - It uses the access token for ONE Graph `/me` read (`SignInRoutes.cs:216`).
  - It hands the grant to the session broker (`AgentHandlers.cs:137`).
  - The broker keeps the grant in memory and writes a session record holding both tokens in base64 (`SessionRecord.cs:93`, `:94`) into the server's secret store under `sessions/<id>` (`TokenBroker.cs:659`, `SecretStoreSessionRecordStore.cs:14`, `:26`; wired at `LibraryWiring.cs:49`). The record is encrypted by the store and restored after a restart.
  - Panel routes take the user's access token to call Graph (e.g. `PanelRoutes.cs:647`).
  - The server refreshes with the refresh token plus the client secret (`EntraTokenRefresher.cs:45`).
- **Reading:** main's design is a confidential client that **stores and can read** the user's tokens. That is the opposite of "Ideally, we will not store or be able to intercept the tokens".
  - Without `entra/client-secret` in the store, every token request fails `CredentialMissing` (`SecretClientCredential.cs:56`) and no token ever reaches the server.
  - So the decisive acts are X238's secret creation and the VM `sput`, not this code. Landing this lane alone changes nothing at run time.

## FACTS RE-MEASURED (instrument)
- `Oxpd1OnboardAgentVerb.cs:29` is the prefix and `:134` the check (awk). The value rule is 1 to 1024 bytes, each 0x21 to 0x7E (`:147`, `:164`, `:348`).
- `SecretClientCredential.cs:13` is the name, `:22` the public constructor. The host uses the default name (`LibraryWiring.cs:54`).
- `AppTokenSource` is public (`:12`, `:26`, `:42`) and sends `client_credentials` (`:97`). The `EntraTokenClient` constructor is public (`:36`).
- Server.Tests has no InternalsVisibleTo of the Entra module: 0 entries (control: the Entra tests' entry, 1).
- `GraphToken.Value` is internal, so EV03 asserts only that the token is not null.
- Census: `EntraClientSecretName` 0 hits. `entra/client-secret` in `src/Datasec.Suite.Server/Oxpd1`: 0 files. In tests it appears only in `SignInFakes.cs:486` and `PanelFakes.cs:475`, both direct puts. `secret-put` appears in 3 files.
- Name clash check for `using Datasec.Suite.Identity.Entra;`: 0 of 18 type names clash (control `LocalSecretStore` 2). Nine Server files already use this namespace.
- `boot.sh:70` refuses `/` in a vault name. The boot stages the value with no added byte (`boot.sh` STAGE_PY `:30` to `:46`), so a trailing LF can only come from the vault value itself; EV04 shows the verb then refuses it.
- dotnet `10.0.404`; heavy-slots `2\n`; load 6.95 at 14:38 (X236 mutants running); 693 GiB free; the 6 tool hashes equal X236's.

## D-DECISIONS
- D1: widen `secret-put` itself, reusing the credential's constant, ordinal and whole.
- D2: README: the bullet's refusal clause plus one Settings sentence.
- Records: one C entry (ruling + 14:29:49 + 14:35:44), copied by a program from the words file named in S9. No BACKLOG write: the records pass adds the item-225 note.

## Q-QUESTIONS FOR TUESDAY (defaults)
- **Q-C1** name source: the credential's constant (default).
- **Q-C2** widen `secret-put` rather than add a sibling verb (default).
- **Q-C3** launch vs the 14:35:44 words: default: land the lane; the VM put waits for Tuesday's reading of the B2574 map. Alternative: hold this lane too.
- **Q-C4** records: a C entry only if S9 names a words file; BACKLOG not written (default). I could not find the 14:29:49 or 14:35:44 text in any file I may read. They are RELAYED in the kit, so S9 must point at a byte-exact copy.
- **Q-C5** one G1 gate on Opus; **Q-C6** names and window, READY at Step 0 + 150.

## THE VM STEP (draft ADDENDUM text for kit B X237 and its tool vm2570.py; NOT written as a file)
Use it only if X239 has landed AND X238 is READY (vault secret plus VM read row) before X237's stamp. Otherwise put the same content in a VM kit after X237.
> **ADDENDUM-1 to kit B2570B (X237): the Microsoft sign-in's settings and secret.**
>
> **STARTABLE also needs:**
> - S2's main holds X239's squash: `git grep -c -F 'EntraClientSecretName' HEAD -- src/Datasec.Suite.Server/Oxpd1/Oxpd1OnboardAgentVerb.cs` prints 3 or more.
> - X238's STATUS last line starts `READY B2572-X238:` and holds `in vault entra-client-secret MATCH leak 0` and `role PASS` (or `ALREADY`).
>
> **vm2570.py changes:**
> - **(1) `upd` rewrites FOUR keys:** the three image keys plus `SUITE_SECRET_NAMES`.
>   - Before value: X232's `server-tls-cert-pem,server-tls-key-pem,postgres-password,secret-store-key,oxpd-m577-admin-password` (RELAYED from the srun2558 fake `:1137`; read live by `jf`).
>   - After value: that, plus `,entra-client-secret`.
>   - `ENV-REST-SHA` covers the other lines.
> - **(2) A new write `cmp`, once, before `restart`.** It backs up `/etc/datasec-suite/compose.json` to `/var/lib/datasec-suite/backups/x237/` (0600, root). A program then adds exactly two members to `services.server.environment`:
>   - `"Suite__Entra__TenantId": "ec01829b-fdcb-4503-9834-eb2ffbd99169"`
>   - `"Suite__Entra__ClientId": "07ae7bd7-6179-46fa-9a69-b523a9e7b625"`
>
>   The file is written by temp file and `mv`. The judge `cmpcheck` (`CMP: PASS`) passes only when the JSON parses, every other member is byte-equal after a canonical dump, and the backup exists. These are ids, not secrets. The VM's compose already differs from main's by X232's store and device keys (RELAYED); it is edited, never replaced.
> - **(3) After `BOOT: DONE`**, the boot line is PREDICTED `secrets: ok 6 staged`.
> - **(4) A new write `sput-entra`, once,** in kit X233's `sput` form (srun2558 `:201` to `:206`, RELAYED):
>   - `compose stop server`
>   - ONE one-off container of the running image: `secret-put --name entra/client-secret --from-file /run/secrets/suite/entra-client-secret`
>   - then `srv-start`, always, also after a failure.
>
>   Judge `putcheck`: `PUT: PASS` only on the verb line `secret-put: stored entra/client-secret` (EV01's form) and rc 0. A `refused: value shape` is a STOP (the vault value holds a byte outside 0x21 to 0x7E, such as a trailing LF).
> - **(5) `storecheck`:** after = before plus exactly `entra/client-secret` (`RECORDS 3`).
> - **(6) `pagecheck` changes for `/oxpd1/signin`** (settings now present, so X236's D4 no longer draws H1): PREDICTED `302` with a `Location` whose host is `login.microsoftonline.com` and whose path is `/ec01829b-fdcb-4503-9834-eb2ffbd99169/oauth2/v2.0/authorize`. The query is NEVER printed (it holds state, nonce and the PKCE challenge). `/panel/entry` stays `200` titled. The synthetic start leaves one held context that expires after 10 minutes (README; harmless).
> - **(7) Refused by name:** `sput-entra-2`, `cmp-2`, `kv-show`, any `secret-put` of another name.
>
> **Order:** `up-img`, `upd`, `cmp`, `restart`, `j1`/bootcheck, `sput-entra`, `j5`, `jh`, `js`/storecheck, `jp`/pagecheck.
>
> **UNDO** adds:
> - restore `compose.json` from the backup, then one restart;
> - the store record `entra/client-secret` has no delete verb (owed, as X233's).
>
> **K3 reading (2) changes:** after choosing our agent, the printer shows Microsoft's sign-in page. **Completing a sign-in there is the product owner's choice and puts real tokens in our store (TOKEN CUSTODY).**
>
> **UNMEASURED:**
> - whether the VM's outbound path reaches `login.microsoftonline.com` and Graph;
> - whether the M577 browser renders Microsoft's page.

## CHAIN INPUTS
| Step | Inputs | From |
|---|---|---|
| 0 | kit, S1 to S9 | stamp |
| 1 | tools, origin with X236 squash, S2 numbers | scratch s373/d2561B, GitHub, stamp |
| 2 to 5 | BASE files, decisions, json | Steps 1 to 3 |
| 6 to 8 | green tree, message, hosted3 | Steps 5 to 7 |
| 9 | CLARIFICATIONS, S9 words file | present / stamp |
No step needs a later step's output. Only X236's landing and the stamp are missing.

## PORTS
None.

## CHECKS NOT RUN
No C# was compiled. Every cell, mutant, red proof and check is NEVER RUN. The mutant json was not run through `--list`. The hosted numbers depend on S2.

## UNMEASURED
- Real Microsoft secret charset (GENERAL KNOWLEDGE: `~ . _ -` plus alphanumerics).
- X236's README line shifts.
- Whether the X236 squash changes `OV0`/`SecretPut` census hits (re-run at Step 2).
- The VM's egress to Microsoft.

## NEEDS KAM
None truly his for the build lane. **Possibly his, routed by Tuesday:** whether, given his 14:35:44 words, the server may hold the client secret and the users' tokens at all (TOKEN CUSTODY). Needed before X238's secret creation runs, or at the latest before any VM `sput` of the secret. On today's plan that is by about 16:30 AEDT.

## OUTSIDE THE FENCES (disclosure)
- Read-only reads: the commission, DRAFTER_RULES, the B2572 report, kits X236/X237/X238 and X236's sidecar head, X236's STATUS last line, X233's BRIEF (grep), srun2558.py (grep), OXPd CLAUDE.md, BACKLOG (head and item 225), CLARIFICATIONS (grep and slices), the `stamp_check.py` and `mutants_c3.py` headers, heavy.py header lines, decision_queue.sh header.
- One card read: `decision_queue.sh show datasec-oxpd-entra-signin-live-1204` into scratch (id filter count 1).
- `chat_tuesday.json` was grepped for the two message texts: 0 hits.
- A bounded grep over `0_Brain/dashboard`, `0_Brain/reference` and `tuesday/briefs` for the 14:29:49 text: no file listed (60 s timeout; the commission itself holds it, so the zero is suspect and nothing rests on it).
- GitHub GETs only, under OXPd's GH_CONFIG_DIR.
- Writes: the kit, its `.measured`, this report, scratch under `fleet/state/s377/d2573/`, and two helper files in the session scratchpad.
- No az, Graph, tenant, azbridge, device or test-server call. No build or test.

DONE B2573: /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-04_B2573_SEAT-X239_oxpd2-secret-put-entra.md | /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-04_B2573_DRAFTER-REPORT.md
