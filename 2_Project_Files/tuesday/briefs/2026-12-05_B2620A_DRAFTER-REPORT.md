STARTABLE: yes — lane A (OXE, seat X261): owed 309 (whole), 302 (its module-README half) and 295 (its sign-in-module half) are all open at BASE 589f8a12 (GET 08:02:44); kit `2026-12-05_B2620A_SEAT-X261_oxpd2-entra-owed-302-309-295.md`, 8 modified files inside the two owned folders, one heavy slot, G1.
Kit: 66815 bytes, 242 lines; sidecar `.measured` 14947 bytes, stamp_check `141 claims, 141 measured, 0 not measured`, rc 0. Seat's reading total about 175 KB (kit 67 KB + the source spans it names 63 KB by `wc -c` + the project CLAUDE.md 12 KB + three BACKLOG items, kit X216's named parts and kit B2259's HEAVY section, about 33 KB, estimated).
BLUF: ONE behaviour change, `DeviceCodeSignIn.ReadBoundedAsync`: the buffer is cleared in a `finally` on every end of the read (at BASE an exception of a type the code does not name left the bytes read uncleared, `:407`/`:412` clear four named types only); every exception's TYPE is unchanged. The rest is text: the prompt's summary as the byte copy (309), the device-code README (309; its stale line `:97` replaced), the module README's `:39`/`:116` (302), `README.md:52` and `EntraTokenRefresher.cs:8` on the refresh's scope text (295). Cells: DC18 (2 rows, red at BASE's read) and E23 (2 rows, pins the scope text; red proof by mutant). 3 mutants with FULL red sets. Entra executable `Total: 99` -> `103`; hosted 4948 -> 4952, rules 1122 (PREDICTED).
Items re-measured at BASE: 309 OPEN (`DeviceCodePrompt.cs:7`-`:8` still "never leaves this module; it is cleared when the one wait ... ends"; `DeviceCodeSignIn.cs:407`,`:412` named catches only). 302 module-README half OPEN (`README.md:39`, `:116` "No device code is built."); M1-M3 closed by PR 161 (RELAYED evidence line); M4 and I3 (host wiring) OUT of lane and still owed (no caller: `DeviceCodeSignIn` in 5 files, all inside the lane folders; `src/Datasec.Suite.Server` 0 lines `DeviceCode`). 295 sign-in half OPEN (`README.md:52`, `EntraTokenRefresher.cs:8`; the refresh sends `Options.Scope` = base + extra scopes, `EntraOptions.cs:83`; host sets the Graph `.default`, `LibraryWiring.cs:163`); Server half OUT of lane. Last commit on either folder `f4a1b30f` (PR 161); no open PR; `matching-refs/heads/b2620a` 0 (control `heads/b26` 9).
OWNS intersection (`disjoint_a.py`, `<d>/partition.txt`): 33 paths at BASE; vs X262, X263, lanes D/E (other repos), X264, X265, X260's eleven paths, the records pass's three files: `pairs 8 overlapping 0`, `CONTROL fires: True`.
Drafter's checks on its draft: `apply_x261.py` 15 of 15; `checks_x261.py` 5 of 5 PASS, `--control` 6 of 6 FIRED; `words.py` clean over 108 added lines (`--control` 13 of 13); `mutants_c3.py --list` rc 0 (`LIST: 3 mutants, 1 suites, 41 cells`); each mutant OLD once in the draft.
Q-A1 (STOP-CLASS, 309 design): clearing in a `finally`, exception types unchanged, README names that an unnamed type leaves as it is. Recommend: default. Alt: map every other type to TransportFailed (a catch-all on a secret path).
Q-A2 (302 scope): README lines only; M4/I3 stay owed to the host's wiring (X238 ground, held). Recommend: default.
Q-A3 (295): the two sentences plus pin cell E23. Recommend: default.
Q-A4 (309 third clause, the abandoned read clears after the caller sees the exception): named in a Limit, no code change. Recommend: default (waiting would unbound the time-out).
Q-A5 (STOP-CLASS): every Entra-test red in the green tree is a STOP. Recommend: default.
Q-A6: ONE G1 gate (secret-bytes clearing). Q-A7: READY Step 0 + 120, push by + 100. Q-A8: names X261 / `b2620a-x261` / branch `b2620a/x261-entra-owed-302-309-295` / pane `Datasec/OXPd2-X261`. Recommend: defaults.
UNMEASURED: no C# compiled (E23's target-typed conditional of two collection expressions above all: Step 4 compiles first and a compile error is a STOP question); the Entra executable's BASE total 99 is DERIVED from the census (no run record found); every test number, the heavy time (about 70 minutes DERIVED), mutant red sets (traced, not run).

## Details

### What the drafter read whole
Commission B2620 (whole), B2605 (whole, the form), B2581 and B2561 (whole, the lane rules they import), `DRAFTER_RULES.md` (whole), sweep B2619 head and lane rows (lines 1-40 and 105-120), the model kit X259 (`2026-12-05_B2613B_...`, whole in two pages; shape copied), X260's THE FILES section, the ledger headlines dated 2026-12-04 and 2026-12-05 (rows 19-35; kit-touching rows: s382 `"""` check vs a verbatim close, s385 fill-in sha vs B-number scanner, s373 REFLIST and PRIOR-WORK re-run at stamp; none of these hits this kit: K3 forbids `"""` and the frozen cells hold none; no fill-in sha in repository text; no ProjectReference; every PRIOR-WORK command is given exactly).

### Facts re-measured (instruments)
- BASE: `gh api -X GET repos/datasecau/OXPd_2/commits/main` -> `589f8a12871e5c27be3de77cfe63af3d2067d8e4` (08:02:44), equal to the commission's RELAYED BASE. Open pulls: empty list (control: the same call style printed the main sha).
- BASE push run 47405610484: linux/windows `total: 4948`, skipped 4/21, `failed: 0`, guards 48/49 (46/47 oxpd1); rules `Ran 159 tests`, `FLOOR=159`, `RULES: clean (1122 files)` (job logs by GET with `--allow-escape-sequences`, `<d>/hosted/`).
- Tarball 1379 entries, 0 matching `certificates|/keys/|.key|.pem`.
- Entra test census BASE (indented): Fact 27, Theory 13, InlineData 72, column-1 0; DRAFT 27, 15, 76, 0.
- Toolchain: drive-local dotnet `10.0.404`, gitleaks `8.30.1`; `heavy-slots` = `2\n`; no `wave1-heavy*` folder; load 2.65 at 08:10; 674 GiB free.

### D-decisions (Tuesday's defaults as coordinator, not the product owner's)
D1 302 README lines; D2 295 sentences; D3 309 summary, finally, README; D4 cells DC18, E23 and the fake's third end `Other`.

### Chain inputs
Printed in the kit's CHAIN INPUTS table: every step's input exists at BASE or is made by an earlier step.

### Disjointness and shared behaviour
X265 (X239 refresh) READS `SecretClientCredential`'s constant: this lane does not touch that file (kit's property names it). X260 touches no Entra path. No public member changes, so the Server's build sees no change of a member it uses.

### Token handling
Nothing in this lane stores, logs or relays a token or a device code more than BASE: 309 clears more; 302 and 295 are text plus one cell. X238 stays held.

### Outside the fences
None. The drafter wrote only: the kit, its sidecar, this report, and scratch under `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s401/d2620a/` (tarball, draft, proto scratch git repo with no commit, programs, tools). Git in a project repo: none (all reads by `gh api -X GET`). No Jira, no mail, no board, no build, no `/tmp`. One hook refusal at 08:06 (an `rm -rf` of a scratch path that did not exist; nothing deleted; superseded drafts were moved to `<d>/_superseded/`), one at 08:09 (a `git -C $VAR init` the hook could not resolve; re-run with the literal scratch path).

LAST READ: Sat  5 Dec 2026 08:17:42 AEDT
