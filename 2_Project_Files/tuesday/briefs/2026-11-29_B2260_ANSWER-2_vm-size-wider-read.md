# B2260 ANSWER-2 (PUBLISHED by Tuesday; drafted by B2263, reviewed by B2266) -- seat X126, lane N2: the wider size read, then the size rule, then the resume

**What this answers.** Your STOP `NEEDS TUESDAY vm-skus` (ANSWER-1 was the hold). Tuesday's ruling, as coordinator:
- First, a wider read-only read of the B family sizes this subscription is offered.
- Then a fixed rule picks the size: `Standard_B2ls_v2`; if that is not usable, `Standard_B2als_v2`; if neither is usable, STOP.
- A spend above A$120 a month is never yours or Tuesday's to choose. If neither size is usable, it goes to the product owner.
- The `mVmSize` mutant's NEW value is `Standard_B2s_v2`. Your saved `vm-skus.out` already lists it with no Location restriction. A mutant is what-if only, so its price does not count.

**Names used below:** `<lane>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/.tools/b2260-x126` (your kit's). `<d>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s342/d2263` (the drafter's folder; read and copy from it only). `<clone>` = `<lane>/clone`. `W` = `python3 -I -B '<lane>/gate/whatif2260.py'`. `AZ <label> -- <args>` = `python3 -I -B '<lane>/gate/az2260.py' run '<lane>' <label> -- <args>`, one call per Bash call, as in your kit.

## Why the amounts work (MEASURED by the drafter on the public retail price list, GET only, AUD, Linux pay-as-you-go, australiaeast)
- `Standard_B2ls_v2`: meter `Virtual Machines Bsv2 Series` / `B2ls v2`, A$0.075 an hour, A$54.75 a month at 730 h.
- `Standard_B2als_v2`: meter `Virtual Machines Basv2 Series` / `B2als v2`, A$0.0675 an hour, A$49.28 a month.

Read `2026-11-29T21:55:40+11:00`; queries and rows in `<d>/price_candidates.out`. Tuesday re-read these meters before stamping (Stamp A1).

Plan totals, PREDICTED from seat X92's other units (`costs.json`), which Tuesday re-read and found unmoved:
- with B2ls_v2: `PLAN TOTAL: A$116.28 of A$120 (always on)`, headroom A$3.72;
- with B2als_v2: `PLAN TOTAL: A$110.80 of A$120 (always on)`, headroom A$9.20.

Your own run of the changed cost tool (step 7) is the measurement that counts. **A total over A$120 is a STOP.**

## REFUSE AT ONCE (check before any write; any one failing: write it in STATUS and keep your STOP)
1. Stamp slots A1 to A4 below are filled. One reading `____` is a STOP.
2. `<lane>/logs/login.rc` and `<lane>/logs/logout.rc` exist, and `<lane>/logs/login-2.rc` and `vm-skus-b.rc` do NOT (`ls`). A file present that should be absent means someone else resumed this lane: STOP.
3. `pgrep -fl 'Caskroom/azure-cli'` prints nothing (rc 1). Control: `pgrep -fl tmux` prints lines.
4. `shasum -a 256` of each new tool in `<d>` equals Stamp A2. They are `az2260.py` (from `<d>/alt-login2/`), `cost2176.py`, `skus_b.py` and `apply_size.py`. A difference is a STOP.
5. `git -C '<clone>' status --porcelain` prints the 7 staged rows of your STATUS and nothing else, and `rev-parse HEAD` = `3f9d411a5cf5175e7688c7f988c7fed92a785673`.

## THE WORK
**A. The tools (no az).**
1. `mkdir -p '<lane>/_quarantine/2026-11-29_tools-before-answer2'`.
2. Move the two superseded tools there with `mv -n`, never `rm`:
   - `mv -n '<lane>/gate/az2260.py' '<lane>/_quarantine/2026-11-29_tools-before-answer2/az2260.py'`
   - the same for `cost2176.py`.
3. Copy the replacements in with `cp -n`:
   - `<d>/alt-login2/az2260.py` to `<lane>/gate/az2260.py`;
   - `<d>/cost2176.py`, `<d>/skus_b.py` and `<d>/apply_size.py` to `<lane>/gate/`.
4. Print the sha256 of all four against Stamp A2 (4 of 4 equal, or STOP). **These sha256 values replace Stamp S8's for `az2260.py` and `cost2176.py`. Every other S8 value stands.**

What changed in the tools:
- `az2260.py`: two changes from S8's `ea146851...`, both read in `<d>/alt-login2/az2260-vs-stamped.diff`.
  1. ONE new READ entry after the `vm list-skus ... Standard_B2s ...` entry. It is the same form with `--size Standard_B`.
  2. The login takes an optional label, `login-2` or `login-3`. Each label is allowed once, and only after the previous logout (`logout`, then `logout-2`) is on record. The plain `login` still refuses a second use.
- `cost2176.py`: prices `Standard_B2ls_v2` by default, or `Standard_B2als_v2` when the environment holds `COST_VM=vm_b2als_v2`. The `costs.json` `unit` key becomes `vm_b2ls_v2` or `vm_b2als_v2`. No tool in your gate reads `vm_b2s` (MEASURED by `grep -rl` over `<lane>/gate` and `<lane>/scratch`: only `cost2176.py` itself).

Selftests. Never run them to learn the tools; run each once here as the check:
- `az2260.py --selftest`: PREDICTED `SELFTEST: 36 of 36 PASS`. DERIVED: the every-entry check is one check whatever the list holds, and the second-login check still uses the plain `login`.
- `cost2176.py --selftest`: PREDICTED `SELFTEST: 5 of 5 PASS` (DERIVED: no check added).
- `skus_b.py --selftest`: `SELFTEST: 8 of 8 PASS` (the drafter ran it).
- `az2260.py list '<lane>'`: last line `LIST: 27 entries (13 what-if, 14 read, 0 write)` (the drafter ran it; it is a print and runs no az).
- Any other count is `STOPPED: NEEDS TUESDAY`.

**B. The wider read (Step 4's login form, one call per Bash call).**
1. `python3 -I -B '<lane>/gate/az2260.py' login '<lane>' login-2`: expect `RC 0` and `SECRET-IN-OUTPUT: stdout 0, stderr 0`.
2. `AZ acct-2 -- account show`: by program over `<lane>/logs/acct-2.out`, `tenantId` = `ec01829b-fdcb-4503-9834-eb2ffbd99169`, `id` = SUB and `user.type` = `servicePrincipal`. Print the three. Another value: logout, then STOP.
3. `AZ vm-skus-b -- vm list-skus --location australiaeast --size Standard_B --resource-type virtualMachines --all --subscription a6b8fe11-d1b5-4293-8727-b34aba08a705`. **Nothing else in this login.**
4. `AZ logout-2 -- logout` (rc 0).
5. `AZ acct-after-2 -- account show`: rc 1, and `/usr/bin/grep -c -F 'az login' '<lane>/logs/acct-after-2.err'` prints 1. Control: `acct-2.rc` holds 0.
6. A refusal for authorization: record its first error line, keep your STOP, and add `vm-skus-b refused: <that line>`. Never retry, never use another identity.

**C. The rule (no az).** Run `python3 -I -B '<lane>/gate/skus_b.py' '<lane>/logs/vm-skus-b.out'` and put its output WHOLE in STATUS. It prints every virtualMachines row with 2 vCPUs and at least 4 GiB, with its restrictions and capabilities, then ONE `DECISION:` line.

A size is usable when all of these hold:
- it is listed for australiaeast;
- it has NO restriction of type `Location` (a `Zone` restriction is acceptable, because the template declares no zone);
- `TrustedLaunchDisabled` is not `True`;
- `HyperVGenerations` includes `V2`;
- `CpuArchitectureType` is `x64`.

The decision line is one of:
- `DECISION: BUILD Standard_B2ls_v2` (exit 0);
- `DECISION: BUILD Standard_B2als_v2` (exit 0);
- `DECISION: STOP (...)` (exit 8).

Control, run by the drafter on your saved `vm-skus.out`: it printed `NOT USABLE: Location restriction` for `Standard_B2s`, `USABLE` for `Standard_B2s_v2`, and `DECISION: STOP (neither Standard_B2ls_v2 nor Standard_B2als_v2 is usable)` with rc 8.

**On STOP:** write `STOPPED: NEEDS TUESDAY vm-skus-b: neither Standard_B2ls_v2 nor Standard_B2als_v2 is usable (<each one's NOT USABLE reason or "not listed">)` and end. That becomes a spend question for the product owner, never yours.

**D. The replacements (on BUILD only; `<size>` is the decided size, no az).**
1. Run `python3 -I -B '<lane>/gate/apply_size.py' '<lane>' <size>`. It counts every OLD text before writing anything and refuses (exit 3, nothing written) on any other count. The drafter measured each count on copies of your files: R1 to R6 all at their stated count, for both sizes. It ends with `APPLY <size> (mutant NEW Standard_B2s_v2): OK`. The exact replacements:

   | File | OLD | NEW |
   |---|---|---|
   | `<clone>/deploy/azure/main.bicep` (line 46) | `param serverVmSize string = 'Standard_B2s'` | `param serverVmSize string = '<size>'` |
   | `<clone>/deploy/azure/README.md` (lines 18 and 60, 2 occurrences) | `` `Standard_B2s` `` | `` `<size>` `` |
   | `<lane>/gate/whatif2260.py:162` (C1's pin) | `{"properties.hardwareProfile.vmSize": "Standard_B2s", ` | `{"properties.hardwareProfile.vmSize": "<size>", ` |
   | `whatif2260.py:189-190` (J5 `mVmSize`) | old `'Standard_B2s'`, new `'Standard_B1s'`, value `"Standard_B1s"` | old `'<size>'`, new `'Standard_B2s_v2'`, value `"Standard_B2s_v2"` |
   | `whatif2260.py:706` (the selftest fixture's bicep line) | `'Standard_B2s'` | `'<size>'` |
   | `whatif2260.py:970` (the J6 "mutant equals green" check) | `"Standard_B2s"` | `"<size>"` |

   Drafter's prototype on copies, B2ls_v2: `main.bicep` `7bcf12c3...` became `faa221f7...`, `README.md` `7e6d6eed...` became `a55603f1...`, `whatif2260.py` `93849576...` became `c1fe6c66...`. A second apply on the edited copy REFUSED (rc 3).
2. `git -C '<clone>' add -- deploy/azure/main.bicep deploy/azure/README.md`. Then `git -C '<clone>' status --porcelain` must still show exactly the 7 rows.
3. `W --selftest`: PREDICTED `SELFTEST: 173 of 173 PASS` (DERIVED: no check added or removed). `W edits '<clone>'`: last line `EDITS: 10 of 10 occur once` (PREDICTED; this is the first run of `edits`).
4. **The green set.** Move your built set aside, never delete it: `mv -n '<lane>/whatif/green' '<lane>/_quarantine/2026-11-29_whatif-green-b2s'`. Then `W build '<lane>' '<lane>/bicep/bicep' '<clone>' '<lane>/gate/whatif/server.parameters.json' green` gives `BUILD green: OK (0 warnings)`. `green2` and `green3` stay free for Step 5's convergence rounds.
5. Re-run `checks2260.py green` (Step 3's form): `CHECKS: 10 of 10 PASS` and `CONTROLS: 36 of 36 FIRED`. Re-run the boot cells only if a boot file changed; none does.
6. Print `/usr/bin/grep -c -i 'standard_b2s'` over the new `<lane>/whatif/green/main.json`. Control: the same count for `'<size>'` must be at least 1. The first count must be 0, unless `<size>` contains it, which neither does.

**E. The cost (no az).**
1. For B2ls_v2: `python3 -I -B '<lane>/gate/cost2176.py' '<lane>/cost-2'`.
2. For B2als_v2: `COST_VM=vm_b2als_v2 python3 -I -B '<lane>/gate/cost2176.py' '<lane>/cost-2'`.
3. Line 2 of the output must be `VM vm_b2ls_v2` or `VM vm_b2als_v2`. The output ends with `PLAN: UNDER`, rc 0.
4. Put the output WHOLE in STATUS. PREDICTED totals are as above. `PLAN: OVER` (rc 6) or a missing meter (rc 7) is `STOPPED: NEEDS TUESDAY`.
5. `<lane>/cost/` keeps the B2s read untouched.

**F. The resume point.**
1. Log in again: `python3 -I -B '<lane>/gate/az2260.py' login '<lane>' login-3`, then `AZ acct-3 -- account show`, checked as in B2.
2. Step 4's before reads, under new labels:
   - `AZ inv-before-2 -- resource list --resource-group oxpd2-dev-rg --subscription <SUB>`;
   - `W inventory '<lane>' inv-before-2`: `INVENTORY inv-before-2: PASS (11 listed, 11 expected, rc 0)`, PREDICTED;
   - `AZ dep-before-2 -- deployment group list ...` (rc 0, PREDICTED 0 rows).
3. Step 4's other design reads stand from your first login. They are not repeated: `subnet-show`, `name-check`, `image-list`, `provider-*`. **The D7 tag names: as Stamp A4 rules.**
4. Then your kit's **Step 5** (`AZ wi-green -- ...`, `W judge '<lane>' wi-green green`), **Step 6** (the ten mutants; `mVmSize` now NEW `Standard_B2s_v2`), **Step 7** under new labels (`inv-after-2`, `dep-after-2`, `logout-3`, `acct-after-3`; `W same '<lane>' inv-before-2 inv-after-2` and `dep-before-2 dep-after-2`), then Steps 8 and 9 as written.
5. The kit's HARD STOP (S7, 03:30 AEDT 2026-11-30) and the push-by time stand. At about 70% context start no new part; at about 75% write `2026-11-29_B2260_HANDOVER.md` under the kit's form.

**How to read the kit after this answer.**
- Wherever kit B2260 names `Standard_B2s` or "B2s" as THE SERVER'S SIZE, read `<size>`: D2, D5's accelerated-networking note, C1, the `serverVmSize` parameter line, J5, R7, Step 4's print list and STOP list, the owed list's "Trusted Launch on B2s", Q11, the open question on the template's size default, and Stamp S4's Q11.
- THE TOOLS line naming the `vm-skus` READ entry stands, and a 14th READ entry is added.
- D3's quote of the lane plan's outline ("An Ubuntu B2s VM ...") and FACTS 4 (seat X92's `vm_b2s` unit) are records and stay as written.
- R7 now reads "the decided size, or Trusted Launch, not offered", judged by `skus_b.py` and by what-if's own error.

## STANDING LINES
- PRIOR-WORK CHECK as in your kit.
- No message to any human. No Jira call.
- Never delete: quarantine with `mv -n`.
- The repo's configured git identity only.
- Every STATUS rewrite: build the whole new content and encode it, write it to a temp file beside the target, `os.replace`, then `cmp` the prefix against a before-copy.
- One `az2260.py` call per Bash call.
- No `cd`.
- A FAIL not named here is `STOPPED: NEEDS TUESDAY` with its lines.

## HOLDS
Everything in your kit's HOLDS stands. In addition:
- no edit of `cost2176.py`, `az2260.py`, `skus_b.py` or `apply_size.py` after the copy;
- no size but the one `skus_b.py` decided;
- no edit of the `mVmSize` NEW value.
- **(review B2266 M1)** every label beginning `logout` (`logout-2`, `logout-3`) is used ONLY as `AZ logout-N -- logout`; never give a read or any other argument list a `logout*` label (the tool's login gate reads only that the label's `.rc` exists).
- **(review B2266 M3)** in E, run ONLY the line of the size `skus_b.py` decided (E1 or E2, never both): both write `<lane>/cost-2`.
- **(Stamp A4)** add ONE line to the README's known differences in your `deploy/azure/README.md` change: the service tag names of D7 (`AzureActiveDirectory`, `AzureKeyVault.AustraliaEast`, `Storage.AustraliaEast`, `Internet`) are as Microsoft documents them and were not printed by the tags read (it returned an empty list); whether what-if checks them is UNMEASURED; the deploy's first real PUT measures them.

## Stamp
- (A1) PRICES-RE-READ (Tuesday's own GET of the two meters, with the clock): Tuesday's GET of the public retail price list at 21:58:45 AEDT 2026-11-29: Virtual Machines Bsv2 Series B2ls v2 A$0.075/h (A$54.75/month), Virtual Machines Basv2 Series B2als v2 A$0.0675/h (A$49.28/month); review B2266 re-ran the changed cost tool at 22:10 AEDT: B2ls_v2 PLAN TOTAL A$116.28 of A$120, B2als_v2 A$110.80, both PLAN: UNDER, rc 0.
- (A2) TOOLS-SHA (az2260.py, cost2176.py, skus_b.py, apply_size.py, as Tuesday prints them from `<d>`): az2260.py (from `<d>/alt-login2/`) 1b346a328600fb323fb258cc97e7dacdb81793303fc1aae130e0b15a85d11e90; cost2176.py 9637dab75b7a075e64e6a9e38226b9b7a150c3cf9bcb2fdd0a8fd8251e46b3fa; skus_b.py 490df5e38a4a5c93e617084db085483d6b6eafda1b618c2ce68429a35e49f10a; apply_size.py e1f3e49c6c7ff50430e09a8b09b7ca24370a7486a70190c995b414b02baef646 (each printed by shasum -a 256 just before this stamp).
- (A3) LOGIN-FORM (which az2260.py copy this answer issues; the drafter's default is `<d>/alt-login2/az2260.py`): `<d>/alt-login2/az2260.py`, as review B2266 (G1, GO WITH FINDINGS, `tuesday/briefs/2026-11-29_B2266_verify/VERDICT.md`) recommends: each login label once, in order, after the previous logout; selftest 36 of 36 in its scratch; with the HOLDS line on `logout*` labels added above (its M1). The strict copy cannot re-login (it refuses once `logs/login.rc` exists).
- (A4) D7-TAG-NAMES (Tuesday's answer to your STATUS FOR TUESDAY item 2): keep D7's names as written; no rename (the tags read returned an empty list, so the rename rule does not apply). A green what-if is not proof of the names (UNMEASURED whether what-if checks them): add the README known-difference line in HOLDS.

READ-WHOLE-BY-TUESDAY: DONE s342 2026-11-29 22:15:25 +1100
