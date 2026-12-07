From Tuesday, Datasec / OXPd_2. **STATUS is the channel and the wrap**; a question is a last line `STOPPED: NEEDS TUESDAY <one question>`. **Seat X334 (kit B2767B), lane OXE3: sign-in hardening. Owed 397 (the authority host gets an allow-list) and owed 379 (DC19's over-the-bound row is pinned).** One commit. Gate **G1 security tier**, round 1 of 2. Model `claude-opus-5-5` (`<project>/CLAUDE.md:7`; routing row C3, `fleet/specs/model-routing.md:93`). No printer, `az`, Jira, deploy, mail or records file. **The test server is NOT this lane's:** seat X332 tests the phone path there at the product owner's hour on Tue 2026-12-08 (RELAYED, 11:00 proposed). This kit changes main only, and a landing on main deploys nothing. Marks: MEASURED (sidecar `.measured`), RELAYED, PREDICTED. Drafted read-only for Tuesday s471 (B2767). **Hard stop 05:30 AEDT Tue 2026-12-08.**

## PLACES
**BASE** = main `3db58c9373fb271efa0d5e91b60f7a2de907354d` (MEASURED) or S2's. `<project>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2` (`2_Project_Files` READ ONLY); `<lane>` = `<project>/.tools/b2767b-x334`; `<clone>` = `<lane>/clone`; `<src>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s471/d2767/kitB-tools` (copy only); `<briefs>` = `<project>/1_Project_Definition/Briefs`; `<tb>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs`; `ID` = `src/Datasec.Suite.Identity.Entra`, `IT` = `tests/Datasec.Suite.Identity.Entra.Tests`, `ST` = `tests/Datasec.Suite.Server.Tests`. Branch `b2767b/x334-authority-allow-list`, push only it; Tuesday squash-lands (`<project>/CLAUDE.md:82`). Never `cd`.

## THE AUTHORITY (RELAYED; read at source)
- `<project>/BACKLOG.md` **379** (header at 2974): the 1025-byte first read becomes "a valid start answer padded with spaces".
- **397** (header at 3119): "an allow-list of authority hosts, or the configuration recorded as the trust boundary by design". This kit takes the allow-list.

## RE-MEASURED AT BASE (MEASURED)
- 379's bound check is now `ID/DeviceCode/DeviceCodeSignIn.cs:433` (`if (held > bound)`, the throw on the next lines; the item's 414-416 predate PR 223). DC19 is at `IT/DeviceCode/DeviceCodeTests.cs:405`, and its overbound row's bytes are at `:413`.
- 397's constructor check is still `ID/EntraOptions.cs:29-37`. `DeviceCodeOptions` judges its host through `new EntraOptions(...)` (`ID/DeviceCode/DeviceCodeOptions.cs:26`), and the server's options come from one place (`src/Datasec.Suite.Server/Composition/LibraryWiring.cs:140`). It turns an `ArgumentException` into a refusal that names `Suite:Entra:Authority`, so one check in `EntraOptions` covers both sign-ins.
- `https://login.example.test/` is the synthetic authority of the test rigs (`IT/EntraFakes.cs:28`; 11 test files hold `login.example.test`).

## THE DESIGN (Tuesday's defaults; S4 may change them)
1. **The set** (Q-1): a public `EntraOptions.KnownAuthorityHosts` holds exactly `login.microsoftonline.com` (the Commercial and GCC preset) and `login.microsoftonline.us` (the GCC High preset), `EntraOptions.cs:91-96`.
   - **For X332's device-code path it MUST hold `login.microsoftonline.com`.** The deployed server signs in at that host (RELAYED, X331's READY line "signin 302 to login.microsoftonline.com").
   - The verification address Microsoft gave that path, `https://login.microsoft.com/device` (RELAYED, X326 at 18:29), is not an authority. DESIGN 3 leaves it as it is.
2. **The rule:** after the landed checks, the constructor refuses with the same `ArgumentException` family unless two things hold. The host must be on the set, compared as `IdnHost` lower-case, exactly (no suffix match). The port must be the default.
   - **Test seam (Q-2):** a host whose last label is exactly `test` (the reserved name of RFC 2606) is also accepted, so the synthetic cells keep `example.test`.
   - DoD and `Custom` still need the setting, and it must be a listed host.
3. **Not changed (Q-3):**
   - the verification address check, `DeviceCodeSignIn.cs:207-211`;
   - `PhoneSignInPage.QrHosts`, `src/Datasec.Suite.Panel/Hub/PhoneSignInPage.cs:65`;
   - `LibraryWiring.cs`;
   - the Server README row `src/Datasec.Suite.Server/README.md:535` (X333's file: owed to records, see FOR RECORDS).
4. **379:** the overbound row's first read is `DeviceCodeAnswers.Start(interval: 1)` padded with spaces to 1025 bytes (the bound is 1024). It still reads AnswerInvalid. With the bound check removed, it would read as a valid prompt.
5. **READMEs** (`ID/README.md`, `ID/DeviceCode/README.md`): state the set, the exact match, the default port, the `.test` seam and why it exists.

## OWNED PATHS (a property, then at least these)
Only files that carry this change, or a cell that pins it: at least the 7 rows of `<src>/owned_x334.txt` (1 A, 5 M and 1 P; P = `ST/SignInFakes.cs` gains ONE optional authority value, and only if its landed `extra` argument cannot carry it). Never: `DeviceCodeSignIn.cs` (a mutant only); `LibraryWiring.cs`; `src/Datasec.Suite.Panel/**`; `src/Datasec.Suite.Server/**`; `ST/PanelFakes.cs` and the other files of X333; a deleted cell; a lock file; `.github/**`; `build/**`. Any other shape: prove it meets the property or STOP.

## REFUSE AT ONCE (Step 0, before `<lane>` exists)
- A slot is unfilled, or the last line is not `READ-WHOLE-BY-TUESDAY: DONE`.
- A `<src>` file differs from S6.
- `<lane>` exists.
- `matching-refs/heads/b2767b` by `gh api -X GET` has a length other than `0` (control `heads/b27`).
- `gh` is not logged in under `GH_CONFIG_DIR='<project>/4_Credentials/.gh-config'`.
- `<project>/.tools/dotnet/dotnet --version` is not `10.0.404`, or `heavy-slots` is not `2`.
- A live `OXPd2` pane that S3 does not allow.

## THE WORK
0. The FIRST line of `<briefs>/2026-12-07_B2767B_X334_STATUS.md` is `PROGRESS B2767B-X334: PENDING`, within 5 minutes. Then REFUSE AT ONCE. Then `cp -n` this kit into `<briefs>` and `cmp` it. Each step ends with `WORKING:` and a `date` clock from the same command.
1. **Setup and PRIOR WORK.**
   - Make `<lane>/{logs,scratch,_quarantine/locks,dotnet-home}`.
   - `cp -Rc '<src>' '<lane>/gate'`, then sha256 each file.
   - `python3 -I '<lane>/gate/clone.py' '<clone>' seat`, then `switch -c` at S2.
   - PRIOR WORK: the `b2767b` refs; `git -C '<clone>' --no-optional-locks grep -c -F 'KnownAuthorityHosts' HEAD -- src` prints nothing, rc 1 (control: `PresetAuthorityHost` prints rows).
   - BASE (HEAVY): locked restore, build, and the Identity.Entra and Server test executables, each `Total:`.
2. **Read** THE AUTHORITY and every file of OWNED PATHS, plus `ST/SignInCellTests.cs:417-451` (S13, the form of a refused setting). Write predictions to `<lane>/scratch/predictions_x334.txt`: each new cell's red on BASE, the totals, and rules 1148 + 1 = 1149.
3. **Red first on BASE's product.**
   - `E19` gains rows: unlisted `https://login.microsoftonline.com.evil.example/`, prefix `https://xlogin.microsoftonline.com/`, port `https://login.microsoftonline.com:8443/`, and `https://login.microsoft.com/` (not an authority here).
   - New `E24` (free, MEASURED): both listed hosts, an upper-case form of each, and a `.test` host are accepted.
   - `DC21` (free): `DeviceCodeOptions` refuses the unlisted row.
   - `DC19` overbound changes as DESIGN 4.
   - New `ST/EntraAuthorityCellTests.cs`, label `EA01` (free): an unlisted `Suite:Entra:Authority` is refused at the first use and names that key, with 0 Entra requests (S13's form).
   - A predicted red that passes, or a `Total:` of 0, is a STOP.
4. **Green.** Build THE DESIGN to `0 Warning(s)`; every red goes green; nothing else changes.
5. **Mutants** (`<lane>/gate/mutants_c3.py`; rows in `<lane>/scratch/mutants_x334.json`; compile each NEW text once):
   - `mNoList` (the set check removed): E19 and DC21 red, and EA01 red.
   - `mSuffix` (`EndsWith` in place of the exact match): E19's prefix row red.
   - `mPort` (the port is not checked): E19's port row red.
   - `mSeam` (any host containing `test` is accepted): a planted `login.test.evil.example` row red.
   - `mNoBound` (`DeviceCodeSignIn.cs:433-436` removed): DC19 red.
   The last line is `MUTANTS: 5 of 5 MATCH, 5 of 5 undone equal`.
6. **Chain** in the forms of X316's kit Step 6 (`<tb>/2026-12-07_B2730C_SEAT-X316_oxpd2-server-printer-calls-addressing-2004.md:129`), owner word `'B2767B seat X334'`, ending `repo_rules.py .` 1149 and `unittest` 162.
7. **CHECKS:** OWNED PATHS by program, with a control; `gitleaks git --staged` clean (planted control); `words.py` on the added lines and the message. CodeQL local: NOT RUN.
8. **Commit, MAIN MOVED, push, hosted.**
   - ONE commit with `-F '<lane>/gate/commit-message-x334.txt'`, under the configured identity only (never `git -c user.*` or `GIT_AUTHOR_*`/`GIT_COMMITTER_*`). Print `git log --format='%h %ae | %ce' -1`.
   - Fetch main. A landing on an owned path is a STOP; any other landing follows S3.
   - Push by sha, no force; the compare reads ahead 1 behind 0.
   - `python3 -I '<lane>/gate/hosted3.py' <sha40> '<lane>/logs/hosted' --wait --total <5552 + new cases> --rules 1149 --skipped-linux 4 --skipped-windows 21 --unit 162 --floor 162 --hardened-scan --guard-linux 48 --guard-windows 49`. BASE run 47803146391 (MEASURED); on another main, re-derive by GET.
   - A red run is a STOP; never re-run it.
9. **CONTEXT BAND:** about 70%, no new step; about 75%, `<briefs>/2026-12-07_B2767B_X334_HANDOVER.md`.
10. STATUS has a section per step, plus PRIOR WORK, 247, 204, DEVIATIONS, NOT RUN and FOR TUESDAY. **The LAST LINE is exactly one of:** `READY B2767B-X334: <sha40>` | `STOPPED: NEEDS TUESDAY <one question>` | `BLOCKED: <reason>` | `HANDOVER B2767B-X334: next <step> | done <steps>`.

## HEAVY
Use ONE OXPd heavy slot, only through `<lane>/gate/heavy.py`, as X316's kit line 145. Every restore carries `CI=true`, `--locked-mode` and `-p:NuGetAudit=false`; an error other than NU1900 is a STOP. Local reds of class 247 (a Server.Tests cell at its 120 s bound with a CELL-WATCH `step start` line) and 204 (a lone red of `ContextTests.N08`, `.N14`, `ScanTests.S08`, `.S11`, `WriteTests.W05` or Lab `Oxpd1WriteTests.V04`) are RECORDED; every hosted red is a STOP.

## PARTITION (by program: `s471/d2767/disjoint2767.py` over main's tree)
- X334 against X333 (CP2): 0 shared files.
- X334 against X335: 0 shared files.
- X334 against X332 (no repository write): 0 shared files.
- Control: planting `EntraOptions.cs` into X333 raises that overlap to 1.
- Q-2's alternative (b) would change `ST/PanelFakes.cs`, which is X333's: under (b) this lane waits for X333 to land.

## STANDING LINES AND HOLDS
No message to any human. Never skip a failure. Never delete (MOVE to quarantine). Every count carries a control. No B-number, seat id or name goes in repository text. Write STATUS via a temp file and `os.replace`. **No history.md entry, even at wrap: STATUS only.** A READY without PRIOR WORK is returned. Who can choose the authority: only the operator, by `Suite:Entra:Authority` or the cloud preset (`LibraryWiring.cs:140`). No request carries it. If a step needs a value from a request: STOP.

## FOR RECORDS / FOR TUESDAY
- 379 and 397 are done on landing.
- Owed: the Server README row `:535` should name the set once X333 has landed.
- G1 security questions: is the match exact; can the `.test` seam be reached from a public host or configuration; does any accepted host differ from the presets; has a landed cell been weakened.

## Questions with defaults
- **Q-1 (STOP-class):** the set is the two presets. Alternatives:
  - (b) also `login.microsoft.com`, which is UNMEASURED as an authority;
  - (c) also the hosts of national clouds that the product does not list.
  No Microsoft page was read for this kit.
- **Q-2 (STOP-class):** the seam is the `.test` last label. Alternative (b): no seam, and the test files that hold `login.example.test` move to a listed host (they make no network call; but the synthetic-host rule, `IT/EntraFakes.cs:12`, would break).
- **Q-3:** the verification address and `QrHosts` are unchanged. Alternative (b): the verification host must be on `QrHosts`. That could turn a Microsoft address change into a failed sign-in.
- **Q-4:** push when green, if nothing else blocks.

## Stamp
- (S1) STAMP: STAMPED 22:59 by Tuesday s472; read whole: this kit (Read tool, 115 lines) and the B2767 drafter report. Source lines printed by Tuesday at BASE by GET (each matches its sentence): `EntraOptions.cs:29-37` the constructor checks, `:91-96` PresetAuthorityHost (Commercial/Gcc login.microsoftonline.com, GccHigh login.microsoftonline.us); `DeviceCodeSignIn.cs:433-436` the bound check and its AnswerInvalid throw, `:207-211` the verification address check; `DeviceCodeOptions.cs:26` builds EntraOptions; `LibraryWiring.cs:140` reads the authority. CORRECTION to line 1 (who-decided grep hit 'product owner'): the X332 hour is RULED, not proposed: Kam, live board 20:12, card datasec-oxpd-phone-test-hour-1208 = b, '11 am tomorrow' (read verbatim by kam_rulings_today.sh at this seat's boot) = 11:00 AEDT Tue 2026-12-08. Nothing in this lane touches that test server. SECURITY SURFACE (stamp rule 15): who can choose the authority: only the operator, by Suite:Entra:Authority or the cloud preset; no request carries it. Outside the frame (rule 11): an IDN or punycode host, a trailing-dot host (login.microsoftonline.com.), a host with an explicit default port :443: the seat records how each is judged in STATUS with a cell; a trailing-dot or :443 form that is refused is acceptable (refuse closed), one that is accepted must equal a listed host exactly. Guard counts in Step 8 are PREDICTED unchanged: a differing count on a clean guard line is a STOPPED: NEEDS TUESDAY question, never a re-run.
- (S2) BASE: BASE 3db58c9373fb271efa0d5e91b60f7a2de907354d (origin main by gh api GET at the stamp); its push run 47803146391: total 5552, skipped linux 4 / windows 21, rules 1148, unit 162, floor 162, guards 48/46/49/47 (RELAYED from the drafter's GET, not re-read); open PRs 0; matching-refs heads/b2767 0 (control heads/b27 18).
- (S3) PANES: OXPd panes allowed beside you: `Datasec/OXPd2-X333` (kit B2767A, scan result page in src/Datasec.Suite.Server and Panel, 0 shared files, holds the other heavy slot, launched just before you) and, later, `Datasec/OXPd2-X335` (kit B2767C, 0 shared files, only when a slot frees). `Datasec/MPS-R438` is another project, not a bar. heavy-slots reads 2. A landing on main by X333 or X335 touches none of your owned paths: re-derive the hosted totals by GET on the new main, rebase your one commit onto it, record it in DEVIATIONS; a landing on an owned path stays a STOP. Q-2 is answered (a), so ST/PanelFakes.cs is never yours.
- (S4) Q-ANSWERS: Q-1 (STOP-class) RULED (a): the set is exactly the two presets, login.microsoftonline.com and login.microsoftonline.us; a narrower list refuses closed and a later need adds a host by its own change. Q-2 (STOP-class) RULED (a): the `.test` last-label seam stays (RFC 2606 reserved name; reaching it needs control of the operator's configuration plus the server's DNS and trust store); the G1 security gate is asked to attack it. Q-3 YES unchanged. Q-4 YES push when green. All four are the kit's defaults, ruled by Tuesday s472 (not the product owner).
- (S5) MODEL-AND-LEVEL: claude-opus-5-5 -- `<project>/CLAUDE.md:7` and routing row C3 (`model-routing.md:93`, a security design surface) -- level opus -- no port used. Weekly gauge at the stamp 7d:72% (statusline).
- (S6) TOOLS-SHA: hashed by Tuesday at the stamp (7 files in `<src>`): clone.py 6dc8394528ea9f94f14a3fe15e738f7ae3e7c6d46b196d07b902750a3b688f62; commit-message-x334.txt d59461a652be78eb5834559777650588e26b9c06fc8be7d072dc45b8c6e3a4c7; heavy.py df9add82469efad09634dafcb6ae4c57f72999e909fce03799d3c2b121249c28; hosted3.py 969fe376db2f8823f29610e3989e5b341fd0bae7df91209d203281f4acae44ce; mutants_c3.py 08e43be70cb1e3e83c400c181500df3e44407759872ed6009d4236b8f6f4ec27; owned_x334.txt 862018994a6f90b14c711ab5a9cb3653b5718a05c3e4da1048af744c67b0885a; words.py 1863886bb7e2a421b7cd05ad4d9caec05fda0f996d4c7054a9874866674217ea.
- (S7) HARD-STOP (latest start, push-by, READY-by, hard stop no later than 05:30 AEDT Tue 2026-12-08): latest start 00:30 AEDT 2026-12-08; push by 04:00; READY by 05:00; hard stop 05:30 AEDT Tue 2026-12-08.

**Launch (Tuesday), after the Stamp:** `bash /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/launch_when_cool.sh Datasec/OXPd2-X334 "WED_USAGE_STOP=100 CLAUDE_CONFIG_DIR=/Volumes/Datasec_DEV/TUESDAY/4_Credentials/.claude BRIEF_SEAT_LEVEL=opus bash '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/brief_seat.sh' '/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2' '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-07_B2767B_SEAT-X334_oxpd2-oxe3-authority-allow-list.md'"`. Your commission is THIS file (read-only).

READ-WHOLE-BY-TUESDAY: DONE
