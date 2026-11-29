REVIEW B2266-2: GO WITH FINDINGS

# B2266-2 follow-up review: `alt-login4/az2260.py` (login-2 to login-9 with proven logouts) and the draft ANSWER-4

Same fences as B2266: no az, no login, no read of `4_Credentials/` or the login file, and no HTTP this round. Scratch is `fleet/state/s342/g2266/alt4/`.

## BLUF
- **No Blocker, no Major. 3 Minor, 5 Info.**
- **Tuesday may publish ANSWER-4 as drafted**, with Stamp B3 = `REVIEW B2266-2: GO WITH FINDINGS`. N3's one-sentence wording fix is recommended but not required.
- The tool's runtime gate is sound:
  - no path logs in twice, out of order, without a real logout, or under another identity;
  - no path prints a secret or reaches a write verb;
  - `.cmd` adds no secret risk.
- The selftest-crash finding is real but fails closed. A crashed selftest exits rc 1 and prints no `SELFTEST:` line, so ANSWER-4 A5/A7 already STOP on it. The fix is one line, measured below.

## Hashes and diff (MEASURED)
- The `alt-login4/az2260.py` sha256 is `8f80e45a32a4de05b7d9e40b0e7ce96d6b8379f84c9d4c8484542a4d7dfd3006`, equal to the message. My scratch copy has the same hash.
- My own `diff` of `1b346a32...` against it has 111 lines and is byte-equal to `alt-login4/vs-1b346a32.diff` (`cmp` rc 0).
- Hunks:
  - the docstring;
  - `.cmd` written in `do_run` (two lines);
  - `LEGACY_LOGOUTS` and `logout_ok`;
  - the label gate in `do_login`;
  - 12 selftest checks;
  - the `main` route `login-[2-9]`.
- Nothing else changed: the list, the tokens, `read_sp`, the masking, the identity check and `check_lane` are untouched.

## (1) The diff
- **Twice:** refused. The `.rc` check per label is unchanged (selftest "login-2 a second time is refused").
- **Out of order:** refused. `login-k` needs `login-(k-1).rc` (mutant order-not-checked gives 47 of 48). Labels outside `login-[2-9]` are refused in both `do_login` and `main`.
- **Without a real logout:**
  - `logout-(k-1).rc` must read `0` (mutant rc-not-checked: 45 of 48).
  - `logout-(k-1).cmd` must be exactly `{"args": ["logout"]}` (mutant cmd-args-not-checked: 46).
  - A missing `.cmd` is refused except for the three legacy labels (selftest "logout-4 without a .cmd record is refused"; mutant any-label-legacy: 47).
  - **This closes my B2266 M1.**
- **Another identity, a secret, a write verb:** none. The constants and the closed list are unchanged. The 36 old checks all pass.
- **`.cmd` file risk:** none found. `.cmd` is written only after `find_entry` has accepted the arguments, and after the what-if identity check, so a refused argument list never reaches disk. `find_entry` refuses `--password`, `--password=`, `-p`, `secret` and the other bad tokens. `do_login` writes no `.cmd`. A label cannot contain `.` or `/` (regex unchanged), and `.cmd` goes through `atomic_write` into `logs/`.
- **The legacy empty-streams proof: sound for this lane (MEASURED), RELAYED in general.**
  - `logout`, `logout-2` and `logout-3` each have rc `0`, `.out` 0 bytes and `.err` 0 bytes (`stat -f %z`). Their `scratch/*.console` lines each read `CMD: az logout --output json`.
  - Each is followed by an `acct-after*` with rc `1` and `.err` 47 bytes.
  - Every other rc-0 call in `logs/` has `.out` of at least 2 bytes. The smallest are `dep-*` at 2 bytes (`[]`) and `service-tags` at 20 bytes.
  - Could another listed call leave both streams empty with rc 0? Only one whose az command returns nothing under `--output json`. None of the listed reads (show, list, check-name, list-skus, provider show) or what-if does that (RELAYED from az's command forms, UNMEASURED in general).
  - The exposure is limited: the legacy branch is reachable only for those three labels, all three already exist in this lane and are proven by their console lines, and the new copy writes `.cmd` for every call.

## (2) The selftest
- Header read first (lines 9 to 11: stub az only, in a temporary folder). Run as `python3 -I -B` with TMPDIR in scratch: **`SELFTEST: 48 of 48 PASS`, rc 0, 48 PASS and 0 FAIL lines.**
- The drafter's six mutants were copied into scratch and each `diff` against the tool is one line. Selftest results:
  - rc-not-checked: `45 of 48`
  - cmd-args-not-checked: `46 of 48`
  - legacy-sizes-ignored: `46 of 48`
  - order-not-checked: `47 of 48`
  - any-label-legacy: `47 of 48`
  - no-cmd-written: **rc 1, `FileNotFoundError ... logout.cmd`, 0 `SELFTEST:` lines** (measured on a separate run)
- **A hole in the selftest, Minor N1.** A crash is a FAIL with no count, which breaks the mutant discipline ("each must lower the count"). It fails closed, though: rc 1 and no PASS line means STOP under ANSWER-4 A7.
- **The fix is one line**, line 396:
  - old: `cmd = json.load(open(os.path.join(lg, "logout.cmd"), encoding="utf-8"))`
  - new: the same, followed by `if os.path.exists(os.path.join(lg, "logout.cmd")) else None`.
- Measured on scratch copies (`alt4/fix/`): the fixed tool gives `SELFTEST: 48 of 48 PASS`, rc 0. The no-cmd-written mutant on the fixed tool gives **`SELFTEST: 40 of 48 PASS`, rc 1**, with 8 FAIL lines named.
- A general guard is also cheap: wrap the 12 new checks in `try/except Exception` and append a FAIL row. Recommend the fix for the next issue of the tool, not as a block on this one: changing it changes the sha and needs a re-run.

## (3) The draft ANSWER-4
- **Labels unused:** MEASURED. None of the 18 labels in THE LABELS, nor their ten `-id` twins (28 names), has a `.rc` in `logs/`. Control: `logout-3.rc` is present.
- **Logout after the reads:** yes. E runs `inv-after-3`, `dep-after-3`, then `logout-4` "ONLY as `-- logout`" with its `.cmd` checked by program, then the `acct-after-4` rc 1 proof.
- **Every earlier HOLD stands:** yes. ANSWER-2's and ANSWER-3's HOLDS stand by name: logout* labels only as `-- logout`, E1 or E2 never both, the D7 README line, and no pin moved without an answer. `login-5` needs a new answer.
- **The facts ANSWER-4 states:** MEASURED. `whatif2260.py` is `38bd53d0...`, `checks2260.py` is `11394c62...`, `whatif/green2/main.json` is `1b038e5a...`, and the current `gate/az2260.py` is `1b346a32...`. The clone has 7 staged rows and HEAD `3f9d411a5cf5175e7688c7f988c7fed92a785673`. No mutant set folder exists yet (only `green` and `green2`), so B1's builds will not meet the tool's "exists" refusal.

## Findings
**Minor**
- **N1:** the selftest crashes instead of counting when `.cmd` is not written. A one-line fix (above) gives 40 of 48. It fails closed today.
- **N2:** ANSWER-4 REFUSE 3 names the 18 labels but not the tool's ten `-id` twins (`wi-green2-id`, `wi-m*-id`). An `-id` file left from a dead run would be silently overwritten. They are all absent now (measured), so this is a wording gap only.
- **N3:** E says "always, also after a STOP in C". If C1's `login-4` is itself REFUSED, there is no session. Running E would then spend `inv-after-3`, `dep-after-3` and `logout-4` while logged out, and a failed `logout-4` (rc not 0) would block any later `login-5`. Suggested wording: "E after a successful C1; a refused C1 is a STOP with no further az."

**Info**
- I1: `logout_ok` needs `login-(k-1).rc` to exist, not to hold 0. It also does not check that the logout came after its login (no mtime order). The residue is the same service principal only.
- I2: the general "only `az logout` leaves both streams empty" claim is RELAYED. It is measured only on this lane's 31 `.rc` files.
- I3: the docstring is updated for `login-<k>`, but its title still says `az2189.py`, as before.
- I4: ANSWER-4 E1 and E2 elide the arguments (`resource list ...`). The tool's exact match refuses a slip, and C3 and C4 spell them out.
- I5: B2266's M2 is closed (the selftest now covers the labels), and M5's absence check is extended (N2 aside).

## Disclosure
- No az, no login, and no read of `4_Credentials/`.
- No HTTP this round.
- Lane reads: `logs/` sizes and `.rc` values, three `scratch/*.console` CMD lines, hashes, `git status` and `rev-parse`, and `ls whatif`.
- Written: this file, and scratch under `g2266/alt4/` and `g2266/tmp/`.
- No `cd`, nothing deleted.
