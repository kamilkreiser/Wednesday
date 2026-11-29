REVIEW B2266: GO WITH FINDINGS

# B2266 G1 review: az2260.py login labels and vm-skus-b, cost2176.py, skus_b.py, apply_size.py, draft ANSWER-2 (seat X126, lane N2)

Reviewer: an in-session read-only Opus G1 reader commissioned by Tuesday s342. Clock at writing: `2026-11-29 22:12:55 +1100` (`date`).
Scratch: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s342/g2266/` (every output named below is in it).

## BLUF
- **No Blocker, no Major. 6 Minor, 6 Info.** The tools do what the draft says. Every prediction I could measure without az was measured and holds.
- **Login variant:** a label cannot be used twice. `login-2` and `login-3` cannot run before a file `logout.rc` or `logout-2.rc` exists. No path reaches another identity, a write verb, the login file outside `read_sp`, or a printed secret. **The weakness (Minor M1):** "the previous logout on record" means only that a file `<label>.rc` exists. The tool does not check that the file came from a `logout` command or that it holds rc 0. A `run` under the label `logout-2` with ANY listed read unlocks `login-3` (probe P12, P13). The result is the same service principal logging in again, nothing more.
- **Issue `alt-login2/az2260.py` (`1b346a32...`) as Stamp A3.** The strict copy (`8fd649c2...`) cannot run ANSWER-2: its `do_login` refuses whenever `logs/login.rc` exists, and it does exist (rc `0`).
- **Prices (my own GET, 22:10:10 and 22:10:14 +11:00):** `PLAN TOTAL: A$116.28 of A$120` for B2ls_v2 and `PLAN TOTAL: A$110.80 of A$120` for B2als_v2. Both end `PLAN: UNDER` with rc 0, equal to the predictions.
- **A4 (the D7 tag names):** proceed with D7's names exactly as written. Do not rename them, and do not count green's what-if as their proof. Details below.

## Hashes (shasum -a 256, MEASURED; equal to the commission's prefixes)
| File | sha256 |
|---|---|
| seat-tools `az2260.py` (S8) | `ea146851785fe850127e6bbc1bf3ab8dca64a9abb650b9d4c2e476a92acbfcdf` (equals the lane's `gate/az2260.py`) |
| seat-tools `cost2176.py` (S8) | `3f0e7c4b3658eeee8c8f95e92b99aafe15e7addf37e459426385d45a306b85ec` (equals the lane's `gate/cost2176.py`) |
| d2263 `az2260.py` (strict) | `8fd649c2def102b511fe341228d14be67bf840d8bf6007ee51583e535a1777e1` |
| d2263 `alt-login2/az2260.py` | `1b346a328600fb323fb258cc97e7dacdb81793303fc1aae130e0b15a85d11e90` |
| d2263 `cost2176.py` | `9637dab75b7a075e64e6a9e38226b9b7a150c3cf9bcb2fdd0a8fd8251e46b3fa` |
| d2263 `skus_b.py` | `490df5e38a4a5c93e617084db085483d6b6eafda1b618c2ce68429a35e49f10a` |
| d2263 `apply_size.py` | `e1f3e49c6c7ff50430e09a8b09b7ca24370a7486a70190c995b414b02baef646` |

These are the four Stamp A2 values. The scratch copies were hashed after `cp` and are byte-equal.

## Q1: `alt-login2/az2260.py` against the stamped copy
`diff` of the whole file (MEASURED) shows four hunks and nothing else:
- `70a71`: the one new READ entry.
- `262c263`: `do_login` gains `label="login"`.
- `265,266c266,272`: the label gate.
- `274c280`: the output files are saved under the label.
- `393a400,401`: the `main` route for `login <lane> login-2|login-3`.

The strict copy differs from S8 by `70a71` only.

- **The new entry is a READ in the same form as `vm-skus`.** Its tokens are identical except `--size Standard_B`, and its kind is `R(...)`, which is "read". `find_entry` accepts it as kind `read` (probe P18) and refuses it with one extra argument (P19). `list` prints `LIST: 27 entries (13 what-if, 14 read, 0 write)`, rc 0 (`alt-list.txt`).
- **Used more than once:** refused (rc 3). A second `login` (P6), a second `login-2` (P10). The stamped selftest's second-login check still passes.
- **Out of order or without the logout:**
  - `login-2` before any `logout.rc` is refused (P1, P7), and so is `login-3` before `logout-2.rc` (P2, P11).
  - An unknown label (`login-4`, P3) and a path label (`../x`, P4) are refused before anything else runs. `main` routes only `login-2` and `login-3`; any other 4-argument form prints the usage, rc 3 (P15, P16).
  - `login-3` does not need `login-2` to have run, only `logout-2.rc`. That is harmless, but it is "out of order" in the letter.
- **Another identity:** none. `SPFILE`, `CFG`, `TENANT` and `LANE` are constants. `sp_override` and `cfg_override` are reachable only from the selftest (never from `main`). The tenant check and `check_lane` run for every label. P17: the real-az path with a wrong lane is refused (rc 4) before the login file is opened.
- **The login file read outside the in-process read:** none. `read_sp` is the only reader, unchanged.
- **A printed secret:** none. `save_and_print(..., secret=pw)` is unchanged, and the label set is closed, so no path escapes `logs/`. P14: the synthetic secret is in no saved log.
- **A write verb:** none. `BAD_TOKENS`, `BAD_PHRASES` and the exact-match list are unchanged, and the list's kinds are read and whatif only (selftest check PASS).
- **Selftest** (`python3 -I -B`, scratch copies, TMPDIR in scratch; header read first: stub az only, never the real az): `SELFTEST: 36 of 36 PASS`, rc 0, for each of the stamped, strict and alt copies (`selftest-az-*.txt`). Every refusal of the stamped tool still holds.
- **My own probe of the labels** (`probe/probe_login.py`, stub az and a synthetic login file, in scratch): `PROBE: 19 of 19` (`probe/probe_login.out`).

## Q2: `cost2176.py`
- `diff` (MEASURED) is limited to the docstring, the two VM meters replacing `vm_b2s`, `VM`/`VM_LABEL` and their guard, the skip of the other `vm_` meter in `price` and `run_live`, the plan line label, `print("VM " + VM)`, and the fixture row. No other line changed.
- Selftest: `SELFTEST: 5 of 5 PASS`, rc 0, with the default and with `COST_VM=vm_b2als_v2`. The stamped copy gives 5 of 5 too.
- **Live run** (public retail price list, GET only; outputs `cost-b2ls.txt`, `cost-b2als.txt`):
  - Default: `READ 2026-11-29T22:10:10+11:00`. Line 2 is `VM vm_b2ls_v2`. `USED vm_b2ls_v2 | Virtual Machines | Virtual Machines Bsv2 Series | B2ls v2 | 1 Hour | 0.075`. `PLAN Server VM B2ls_v2 (730 h) A$ 54.75`. `PLAN TOTAL: A$116.28 of A$120 (always on)`, `PLAN HEADROOM: A$3.72`, `PLAN: UNDER`, rc 0.
  - `COST_VM=vm_b2als_v2`: `READ 2026-11-29T22:10:14+11:00`. Line 2 is `VM vm_b2als_v2`. `USED ... Virtual Machines Basv2 Series | B2als v2 | 1 Hour | 0.0675`. `A$ 49.28`. `PLAN TOTAL: A$110.80 of A$120 (always on)`, `PLAN HEADROOM: A$9.20`, `PLAN: UNDER`, rc 0.
  - Each VM query returned `rows 8`, and the predicate kept exactly one price.
  - Control: the stamped tool at 22:10:18 printed `USED vm_b2s ... B2s | 1 Hour | 0.075` and `PLAN TOTAL: A$116.28`. The 10 non-VM lines are identical across the three runs.
- `costs.json` `unit` holds `vm_b2ls_v2` 0.075 or `vm_b2als_v2` 0.0675. `grep -rl -i costs.json` over the lane's `gate/` finds only `cost2176.py`, so no gate tool reads the renamed key.

## Q3: `skus_b.py` and `apply_size.py`
- `skus_b.py --selftest`: `SELFTEST: 8 of 8 PASS`, rc 0. Its control on the seat's saved `logs/vm-skus.out` (7000 bytes) gave B2s `NOT USABLE: Location restriction`, B2s_v2 `USABLE`, then `DECISION: STOP (neither Standard_B2ls_v2 nor Standard_B2als_v2 is usable)`, rc 8 (`skus_b-control.txt`). This equals the draft.
- **`apply_size.py` has no `--selftest`** (Minor M4). `--selftest` prints the usage. I tested it instead on `cp` copies of the seat's `clone/deploy/azure/{main.bicep,README.md}` and `gate/whatif2260.py`, laid out as a lane in scratch. The lane itself was untouched; its source hashes were `7bcf12c3...`, `7e6d6eed...` and `93849576...`.
  - **B2ls_v2:** every count met (R1 1, R1 2, R1-R4 1 each), then `APPLY Standard_B2ls_v2 (mutant NEW Standard_B2s_v2): OK`, rc 0. The new hashes are `faa221f7...`, `a55603f1...` and `c1fe6c66...`, equal to the drafter's prototype.
  - **B2als_v2:** OK, rc 0. The new hashes are `4ec23a8c5cc8ae5dabe01083baafa3f40805d1f17b19c6383b3f8241e1aff9fc` (main.bicep), `ccccb556bb5e2914d50fc361bab5b2da7fd056755c3f4b11855cf9c4d226ae18` (README.md) and `c9974b1578059a4a0c9a8cc9205c5f068f370400d841bdd6e08d259fadb7fd36` (whatif2260.py).
  - **A second run is refused for both sizes:** `APPLY: REFUSED (nothing written)`, rc 3. A third size on an edited copy gives rc 2 (usage).
  - **Only the named lines change** (`diff` against the lane's originals):
    - `main.bicep` `46c46`;
    - `README.md` `18c18` and `60c60`;
    - `whatif2260.py` `162c162`, `189,190c189,190`, `706c706` and `970c970`.
    These are exactly the draft's table. `grep -n -i b2s` over the three edited files leaves only the mutant's NEW `Standard_B2s_v2` (lines 189 and 190).
- Further checks on the edited copies (header read first: "needs no az, no Bicep CLI and no clone"):
  - `whatif2260.py --selftest` prints `SELFTEST: 173 of 173 PASS`, 0 FAIL lines, for the original and for both edited copies.
  - `edits <scratch clone>`, with the packaging files copied in, prints `EDITS: 10 of 10 occur once` for both sizes.
  - Both equal the draft's PREDICTED values.

## Q4: the draft ANSWER-2
- **Azure untouched:** yes. The az steps are `account show`, `vm list-skus`, `logout`, `resource list`, `deployment group list` and what-if, all through the closed list. The draft adds nothing outside the kit's Steps 5 to 9.
- **Each label used once:** yes. The new labels are `login-2`, `acct-2`, `vm-skus-b`, `logout-2`, `acct-after-2`, `login-3`, `acct-3`, `inv-before-2`, `dep-before-2`, `inv-after-2`, `dep-after-2`, `logout-3` and `acct-after-3`. None is in the seat's used-label list (STATUS item 4), and `ls logs/` shows none present.
- **Logout after each read:** yes. B4 is `logout-2`, and the B5 control is rc 1 plus `az login` in the err. The same control on the first session measured `acct-after.rc` `1` and a `grep -c -F 'az login'` of `1`; `logout.rc` holds `0`. F's login ends at Step 7's `logout-3`.
- **STOP when neither size is offered:** yes. Section C's `DECISION: STOP` (rc 8) sends the seat to `STOPPED: NEEDS TUESDAY` with the spend question routed to the product owner. The seat makes no choice.
- **Decisions not Tuesday's:** none found. Both totals are at most A$120 (measured: 116.28 and 110.80), so the size choice stays inside the granted ceiling. Anything above it goes to the product owner, and the draft never names a figure above A$120 as an option. The preference B2ls_v2 over B2als_v2, and Q11's change from B2s, are Tuesday's own earlier answer revised as coordinator.

## Findings
**Blocker:** none. **Major:** none.

**Minor**
- **M1 (az2260 alt, login gate).** The "previous logout on record" test is `os.path.exists(<prev>.rc)` only. `run <lane> logout -- account show` is accepted and then unlocks `login-2` (probe P8, P9); the same happens for `logout-2` and `login-3` (P12, P13). The rc value inside the file is not checked either. The impact is limited to the same service principal logging in again. The draft's own flow uses the right commands. Fixes, by cost:
  - (a) Cheapest: add a HOLD line to ANSWER-2: "the labels `logout`, `logout-2` and `logout-3` are used only as `-- logout`; before `login-3`, `logout-2.rc` holds `0` and B5 passed, or STOP".
  - (b) Tool fix: `do_run` refuses a label matching `^log(in|out)(-[23])?$` unless the label is a logout and the arguments are exactly `["logout"]`, and `do_login` requires `<prev>.rc` to read `0`. This changes the sha256 and needs a re-read.
  - I recommend (a) for this answer and (b) for the next issue of the tool.
- **M2 (az2260 alt, selftest).** The selftest has no check for `login-2` or `login-3` (still 36 checks). The new gate is covered only by this review's probe (19 of 19).
- **M3 (ANSWER-2 E1/E2).** Both cost runs write to the same `<lane>/cost-2`, so the second run overwrites the first's `costs.json` and `prices-raw.json` (measured: each run writes both files). Read literally, the seat runs both, and `costs.json` then always describes B2als_v2, even when B2ls_v2 was decided. Fix: run only the decided size, or use `cost-2-b2ls` and `cost-2-b2als`.
- **M4 (apply_size.py).** No `--selftest`. Its three files are also replaced one after another, so a crash between writes leaves a partial edit (a re-run then refuses, which is safe but leaves the seat stuck). ANSWER-2 also gives the post-apply hashes for B2ls_v2 only. Add the B2als_v2 hashes measured above, and have D1 print all three against the stated values.
- **M5 (ANSWER-2 REFUSE AT ONCE 2).** The absence check names only `login-2.rc` and `vm-skus-b.rc`. It should also name `login-3`, `logout-2`, `acct-2`, `acct-after-2`, `inv-before-2` and `dep-before-2` (a resumed lane could hold any of them).
- **M6 (ANSWER-2 B3, output size).** `save_and_print` prints a READ's stdout whole. `vm-skus.out` is 7000 bytes for 2 rows (MEASURED). Every `Standard_B*` row in australiaeast (about 40, RELAYED from the published size lists, UNMEASURED) would print about 140 KB into the seat's turn (DERIVED). Suggest B3 redirect the console to `<lane>/scratch/vm-skus-b.console` and read the result only through `skus_b.py`, which is the seat's existing `.console` habit.

**Info**
- I1: the `az2260.py` docstring still says "ONE `az login`" and does not name `login-2` or `login-3`.
- I2: B2's identity check (kit Step 4 form) does not compare `user.name` with the appId. Every what-if's own check does (`identity_ok`).
- I3: `cost2176.py --selftest` with an invalid `COST_VM` raises a `KeyError` traceback (`fixture()` line 142) instead of a clean refusal. The live path refuses cleanly (rc 7 via `price`).
- I4: B2ls_v2's and B2als_v2's baseline CPU share is lower than B2s's (RELAYED from Microsoft's B-series v2 tables, UNMEASURED). This is worth a README known-difference line. The template sets `enableAcceleratedNetworking: false` (`main.bicep:430`), so D5's note is unaffected.
- I5: the headroom is A$3.72 with B2ls_v2. The on-demand admin listener at A$0.019 an hour passes A$120 after about 196 connected hours a month (DERIVED). This is unchanged from the B2s plan.
- I6 (disclosure): one of my early `cat` outputs (the three briefs, no secret) was spilled by the harness to `TUESDAY/4_Credentials/.claude/projects/.../tool-results/byi33hvhb.txt`, and I read that spill file. It is harness output of my own command, not a credential file. I made no other read under `4_Credentials/`.

## Q5: recommendations
- **A3:** issue `<d>/alt-login2/az2260.py`, sha256 `1b346a328600fb323fb258cc97e7dacdb81793303fc1aae130e0b15a85d11e90`, with M1(a)'s HOLD line added to ANSWER-2. Do not issue the strict copy: it refuses `login` because `logs/login.rc` exists, so B1 cannot run.
- **A4 (STATUS FOR TUESDAY item 2: the `service-tags` read answered `{"nextLink": ""}`):**
  - Proceed with D7's names exactly as written: `AzureActiveDirectory`, `AzureKeyVault.AustraliaEast`, `Storage.AustraliaEast`, `Internet`. No rename.
  - Kit Step 4's rename rule fires only "when the read answered" with a list, and it did not, so the names stay UNMEASURED.
  - **Do not count green's what-if accepting them as their proof.** Whether what-if validates NSG service tag names is UNMEASURED; the network provider may check them only on the real PUT.
  - Add a README known-difference line: the tag names are not measured by this lane (the agent login's service-tags read listed none), and the deploy seat's first deployment measures them.
  - A Tuesday-side read of Microsoft's published Service Tags file is optional, and it is not the seat's to do.

## Outside-the-fences disclosure
- **No az, no login,** and no read of the agent's login file or any `4_Credentials/` file (except I6's harness spill of my own output).
- **HTTP:** only GETs of `https://prices.azure.com/api/retail/prices`, through three runs of `cost2176.py` (9 queries each).
- **Lane reads:** `logs/*.rc`, `acct-after.err` by `grep -c`, `vm-skus.out`, `scratch/status.md` lines 296 to 312, `git status` and `rev-parse` (7 staged rows, HEAD `3f9d411a5cf5175e7688c7f988c7fed92a785673`), and `cp` copies out. Nothing was written in the lane, the drafter's folder or seat-tools.
- **Written:** this file, and scratch under `fleet/state/s342/g2266/`.
- No `cd`, nothing deleted, no mail.
