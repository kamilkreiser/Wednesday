STARTABLE: YES, after the stamp: S4 must answer Q1 and Q2 in words, and S2 must re-read `main` and the eight landed files of the two agent-host folders. It must never run beside lane L8 or a further lane L1 slice. It may run beside X113 (L3b), X115 and the live code seats, sharing only the heavy slots. `stamp_check.py` exits 0 with 169 of 169 claims measured. **No Azure step, key ceremony or passphrase is needed.**

# B2226 (seat X114, lane AZ-1X, the OXPd 1.x callback credential, slice 1) drafter report

Read-only drafter (Opus) for Tuesday s339. Commission: `tuesday/briefs/2026-11-29_B2225-B2228_OXPD-WAVE4-KITS_COMMISSION.md`, section 2. First `date`: Sun 29 Nov 2026 11:50:34 AEDT. The kit was written from about 12:12. The sidecar's first line holds its write clock, 12:23:21. Last `date` before this report: 12:23:32.

Outputs:
- the kit `2026-11-29_B2226_SEAT-X114_oxpd2-oxpd1-callback-credential.md` (281 lines, 9 stamp slots unfilled)
- its `.measured` sidecar (169 claim lines plus a clock line)
- this report

Scratch: `fleet/state/s339/d2226/` (below `<d>`). Seat tools: `<d>/seat-tools/`, eighteen files: eleven tools and seven prototype files.

## BLUF
1. **What AZ-1X is.** The design wants every device callback to present a per-device secret (02:610). For OXPd 1.x that secret is the registration's network credentials. Nothing is built for 1.x yet (02:613 item 2), and the plan lists the gap as the deviation "the 1.x callback credential absent in the lab" (plan r2 line 48). It is a prerequisite of the product connector (B2169 line 67, Q-D3).
2. **The commission's Azure question: no Azure step is needed.** The `oxpd2-ca-kv` vault (kit X112) and step K3 cover the mock CA's issuing key and its ceremony for the server's TLS certificate. They hold no per-device secret. Per-device secrets belong to the secret store C15 (02:625), whose Key Vault provider is not built. Their deployed home, `oxpd2-mock-kv` (kit X91), needs "Key Vault Secrets User per secret", and X91 leaves that to "a later Owner kit". That work is owed to a later slice and to the Owner kit (K-OWN), and the kit says so in its first line and in FOR RECORDS.
3. **The slice.** It adds a new folder `src/Datasec.Suite.Adapters.Oxpd1.Agents/Callbacks/`. There is no project reference, no package and no lock-file change. It mirrors the landed OXPd 2 `CallbackCredentials` (pull request 13), but for HTTP Basic:
   - `Oxpd1CallbackCredentials.Issue(deviceKey)` sets the user name to the device key and the password to 43 base64url characters from 32 random bytes. Only the SHA-256 of the password goes to a host-supplied `IOxpd1CallbackHashStore`.
   - `TryVerify(authorization, out deviceKey)` reads exactly `Basic`, one space and padded standard base64, at most 256 characters. It makes exactly one `FixedTimeEquals` comparison per call, using a stranger value when there is no stored hash. It reads the store only for a value of the right form.
   - `Forget` removes the device's hash.
   - `Oxpd1CheckedAgentEndpoint` checks the caller first. A refused caller gets 401, a fixed SOAP Sender fault and a `Challenge` constant for `WWW-Authenticate`. No byte of the body is read and no handler is asked. A passing caller is answered by the landed endpoint, over the handler the host gives for that device.
   - In the landed file only one doc line changes, frozen: line 222, `Oxpd1AgentReply.Status`, gains the 401.
4. **Cells and mutants.** There are cells K01 to K12: 8 Facts plus 4 Theories with 36 rows, so 44 cases. There are twelve frozen mutant rows. Each NEW text is written out in full in the kit, with the C# precedence of every `&&`, `||` and `?:` it mixes. The kit's text and the program-substituted line were compared for all twelve (`<d>/runs/mutant-lines.out`: twelve `in-kit True`). All of this is PREDICTED:
   - the agent executable goes from 51 to 95;
   - the whole solution goes from 2855 to 2899 (succeeded 2895, skipped 4);
   - the repository rules count goes from 818 to 825;
   - the guards stay at 28 and 29, because the server does not reference the agent host.
5. **Tier G1, round 1 of 2.** About 39 heavy jobs on the counting runner B2172 (`89223aca...`, `heavy-slots` = 2).

## Facts re-measured (instrument named; files under `<d>/runs/`)
- **Origin** (`gh api -X GET`, project `GH_CONFIG_DIR`, 11:51:59):
  - `main` is `d483f570ae8b0c9dd7cdad4496c054d41e835e1d`, tree `d8abba33...`, one parent `ba673425` (PR 72).
  - Open PRs 0. `matching-refs/heads/b2226` 0 rows, read again at 12:21:37 (`manual-measure.out`).
  - `commits?path=` over each agent-host folder lists `ba673425`, `249560b9` and `0ee3b091`.
  - `contents/<folder>?ref=d483f570` gives a length of 4 for both agent-host folders (control: OneDrive 10).
- **Tree:** the tarball has 818 files. The scratch repository `<d>/sim` has `HEAD^{tree}` `d8abba33...`, the same as main's. The landed `Oxpd1AuthenticationAgent.cs` has sha256 `657be3ff...`, which equals X106's `edits_l1b.py` AFTER value (the landed PR 71 bytes).
- **Hosted:** `hosted3.py d483f570 --total 2855 --rules 818 ... --guard-linux 28 --guard-windows 29` gives PASS (`hosted-main.out`). The control at `--total 2856` gives `FAIL 4`, rc 1. Tuesday's `maind483/hosted.out` last line reads PASS.
- **Anchors** (`grep -n` at BASE, `facts.out`):
  - in the landed endpoint: `Soap12` :48, handler interface :198, reply constructor :214, the frozen line :222, "It checks no caller" :246, endpoint class :251, `AnswerAsync` :279, `Envelope` :474;
  - HP's form: `authentication.xsd:73` (`authenticationAgent` is `WebResourceWithTimeout`); `common.xsd` 533 (`NetworkCredentials`), 620 (`Password`), 659 (`WebResource`), 690 (`networkCredentials`), 701/709 (the extension), 824 (`UserName`);
  - CI: `ci.yml` lines 40/70, 46/76, 48/78, 211, 218 (218 lines);
  - the Server `.csproj` names `Oxpd1.Agents` 0 times (control `Datasec.Suite.Core` 1).
- **Counts** (`checks_az1x.py` check 7):
  - BASE: `[Fact` 3, `[Theory` 7, `[InlineData` 48, column 1: 0.
  - Staged prototype: 11, 11, 84.
  - Agent executable at BASE: 51, RELAYED from X106 STATUS line 70 at the same landed test bytes.
- **Machine** (`facts2.out`, 12:20:49):
  - load 5.38 (34.31 at 11:58); 825 GiB free;
  - slot 1 held by gate B2224 (gate B2223 at 11:58), slot 2 free;
  - `heavy-slots` is `2\n`, sha256 `53c234e5...`; `heavy-light-projects` is absent; `<lane>` is absent;
  - panes: `tuesday` plus two unnamed (X105 was named at 11:58);
  - toolchain: dotnet `10.0.404`, gitleaks `8.30.1`.
- **Seat id X114** (underscore-aware, planted `a_X114_b` fired; `seatid.out`): it appears 0 times in 172 SEAT kits of 11-28 and 11-29 (not `.pre-`) and project STATUS files, and once in the commission.
- **Sources** (sha256 in the kit): project CLAUDE.md, CLARIFICATIONS (C-92 last; 0 lines name a callback or network credential), 02, 03 and C1.

## What the drafter ran (all in `<d>`; no build, no test, no lock, nothing in the project folder)
- `gh api -X GET`: the origin, the tarball, contents and refs. `hosted3.py` twice, a run and its control. Both use GET only.
- A scratch git repository `<d>/sim`: init, a local scratch identity `drafter@example.test` in that scratch repository only, add, commit. Local clones `<d>/sim2` and `<d>/sim3`.
- `place_az1x.py`:
  - over `sim2`, then staged, and over `sim3` (`place.out`, `PLACED: 8 files written ...`);
  - over its own output (`place-ctl.out`, `PLACE REFUSED: ...`, rc 1);
  - the placed trees of `sim2` and `sim3` are byte-equal (`diff -r -q`).
- `checks_az1x.py`:
  - over BASE's index: `CHECKS: 4 of 12 PASS`, with 12 of 12 controls FIRED (`checks-base.out`);
  - over the staged `sim2`: `CHECKS: 12 of 12 PASS` (`checks-staged.out`).
  - Two of the drafter's own check bugs were fixed before the final runs: control 8 depended on a staged file, and check 8 counted a doc-comment `FixedTimeEquals`.
- `mutants_c3.py`:
  - `--list`: `LIST: 12 mutants, 1 suites, 12 cells`, rc 0;
  - a bad row under `src/Datasec.Suite.Adapters.Oxpd1/`: `LIST REFUSED: rows mBad`, rc 1;
  - `apply`/`undo` of all twelve over `sim2`: 12 `equal True`, and the working tree was unchanged after (`mut-apply-undo.out`).
- `words.py`: `--control` printed 13 of 13; over `added.txt` and the commit message it printed `WORDS: clean (2 files)`. Also counted over the same files: `B2[0-9]{3}` 0, `x114` 0, the word gate 0.
- `gitleaks dir`:
  - the planted control returned rc 1 and was moved to `<d>/_quarantine/gl-ctl/`;
  - twelve files under neutral names (eight staged blobs and four tools) returned rc 0, `no leaks found`.
- The project's `build/repo_rules.py` with no supplied-source folder present (`test ! -e <d>/1_Project_Definition`): `RULES: clean (818 files)` at BASE and `(825 files)` staged, with the R5 hash half NOT RUN.
- `stamp_check.py --init`, then `<d>/scripts/fill.py` (a `grep -c -F` of each literal over a 74-file corpus, plus `<d>/scripts/manual.txt` with 21 hand entries), then `stamp_check.py`: rc 0, 169 of 169.
  - The stamp tool's own listing (`runs-meta/claims.out`) was taken OUT of the corpus, because it is circular.
  - 33 sidecar lines cite kit B2215 as the source of a command or line form (relayed form).
  - 7 hand lines are prose that `stamp_check` paired between two literals ("not a literal").

**NEVER RUN:**
- any compiler over the prototype or over any mutant's NEW text (none was built by anyone);
- every cell, the pin and green runs, `mutants_c3.py run`, the publish and release guard;
- the neutral scan and `hosted3.py` on a head of this lane.

The kit makes a CS error or warning on a frozen line, or a `BUILD-FAILED` mutant row, a `STOPPED: NEEDS TUESDAY`. It is never the seat's to amend.

## D-decisions (all Tuesday's as coordinator; the product owner has ruled nothing on this lane)
- **D1** Placement: the agent host's new `Callbacks/` folder. There is no reference or package: the BCL already has `Base64Url`, `RandomNumberGenerator`, `SHA256` and `FixedTimeEquals`, as the package-free OXPd 2 adapter shows.
- **D2** Carrier: HTTP Basic from the registration's `networkCredentials`. The server context id carries no secret, because HP's demo writes it into the panel page as a JavaScript variable (C1:376).
- **D3** Form: key 1 to 64 `[A-Za-z0-9-]`; password 43 base64url characters; SHA-256 only; `Basic` in any case, one space, padded base64, at most 256 characters.
- **D4** Exactly one comparison per check, with no cache.
- **D5** A new checked endpoint in front of the landed one: refuse first, 401 plus a fixed fault plus the challenge constant; one frozen landed doc line.
- **D6** Scope: the credential and the checked endpoint only.
- **D7** New cells only.
- **D8** No project or lock file change.

## Q-questions for Tuesday (each default already built into the kit)
- **Q1 (STOP-CLASS) Placement.** Default **a**: `Adapters.Oxpd1.Agents/Callbacks/`.
  - Alternative b: the design review's proposal A14, a shared credential assembly (new project, slnx, OXPd 2 change).
  - Alternative c: reference the OXPd 2 `CallbackCredentials` (Bearer-only; lock files).
- **Q2 (STOP-CLASS) Carrier and scope.** Default **a**: Basic via `networkCredentials`, checked before the body is read; slice 1 only.
  - Alternative b: the credential inside the server context id, which is 02:831 read literally. Parse-before-check, and it leaks to the panel page.
  - Alternative c: also the C15 store (Secrets reference; lock files).
- **Q3 Form.** Default: as in D3/D4. Alternative: accept unpadded base64, or several spaces.
- **Q4 Refusal.** Default: 401 plus `Basic realm="oxpd1-agent"` plus a Sender fault. Alternative: 403 with no challenge, only if L1d shows the M577 sends Basic pre-emptively.
- **Q5** Default: one G1 gate, Opus, READY at Step 0 + 300 minutes, the push by Step 0 + 270, pane `Datasec/OXPd2-X114`.
- **Q6** Default: the `b2226-x114` names.
- **Q7** Default: the counting runner B2172.
- **Q8** Default: BASE = S2 exactly, with the rebase rule.
- **Q9** Default: order beside L3b (X113) is independent. Whichever host slice lands after this one wires the checked endpoint. Alternative: hold L3b's agent wiring until AZ-1X lands.
- **For the records pass (R348) and the design:** 02:831 should be read as "the record carries both". The context id holds the record id, and the network credentials hold the secret.

## Chain inputs (every step's inputs exist at BASE or come from an earlier step)
| Step | Inputs | From |
|---|---|---|
| 0 | kit, stamp S2/S3/S4/S8, `heavy-slots` | Tuesday's stamp; X111 (present) |
| 1 | `<src>` (18 files), `<repo>` local values, origin, BASE push run, 8 landed files | `<d>/seat-tools` (exists); `<repo>`; GitHub |
| 2 | BASE files, 02, 03, C1 | Step 1 clone; project folders (exist) |
| 3 | `place_az1x.py`, `proto/`, `proto.sha256`; restored and built clone | Step 1 |
| 4 | pinned tree, held README, `mutants_c3.py`, `mutants_az1x.json` | Step 3; Step 1 |
| 5 | green tree, mutants undone | Step 4 |
| 6 | staged tree; `checks_az1x.py`, `words.py`, `commit-message.txt` | Step 5; Step 1 |
| 7 | commit; `origin/main`; `run_step.py`, `hosted3.py` | Step 7a; fetch; Step 1 |

## UNMEASURED
- **How an OXPd 1.x device presents the credential is unknown.** We do not know whether it sends Basic at once or only after a 401, whether it pads the base64, or what it does with a 401 (R20). Lane L1d measures it.
- **Whether every NEW text and the prototype compile with 0 warnings under the xunit.v3 analyzers.** The drafter chose forms to avoid xUnit2013, xUnit1051, CA1835/CA1844 and CS0414, but nothing was compiled. The same goes for every .NET behaviour named in THE CONTROLS:
  - `Convert.TryFromBase64Chars` on unpadded input;
  - 32 bytes written by `Base64Url` as 43 characters;
  - the landed endpoint's only stream read being `ReadAsync(Memory<byte>)`.
- **The register is only partly read.** CLARIFICATIONS was grepped and partly read. The live board was NOT read (see the disclosure below), so a product-owner ruling on this lane given since C-92 would be unseen. None is known to exist.

## Outside-the-fences disclosure
- **Outside the drafter's own outputs** (the two kit files, this report and `<d>`), nothing was written. In the project folder: no write, no lock, no dotnet job. `dotnet --version` was run once as a version print, as the X106 drafter did. No az, no Jira, no mail.
- **Read, all read-only:**
  - the last lines of the X105, X106, X107, X108 and X109 STATUS files in the project's `Briefs/`;
  - X106's STATUS line 70;
  - in the Tuesday tree: B1996 (lines 83 to 85, 205), B2169 (lines 18, 67, 112, 215 to 236), X91 and X112 (grep lines), K-STEPS (lines 1 to 12, 44 to 70), plan r2 (whole), the wave-2 and wave-3 commissions and DRAFTER_RULES (whole), kit X109 (whole), the X106 report (lines 1 to 60), ANSWER-1 (whole), and the headers of X106's tools.
- **Not opened:** `Source_Documents/`, `3_Access_Keys/`, `4_Credentials/` (beyond using `.gh-config` as `GH_CONFIG_DIR`) and the NAS library.
- **Not run:** `kam_rulings_today.sh` (it fetches the live board) and `decision_queue.sh` (no card id applied).
- **A hazard Tuesday should know about:** the Write tool turned two `\u` escapes into literal non-ASCII characters, U+00E9 in the cells file and U+00A0 in `checks_az1x.py`. The drafter's byte scan caught both, and they were rewritten as escapes by program before every hash. The seat receives the prototype only through `place_az1x.py`, which hash-checks it, so it is not exposed.
