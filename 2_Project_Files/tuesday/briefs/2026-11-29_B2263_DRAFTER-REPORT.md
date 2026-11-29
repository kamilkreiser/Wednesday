STARTABLE: NO (no size meets the frame; the draft answer is a HOLD)

# B2263 DRAFTER REPORT: the VM size amendment for seat X126 (kit B2260, lane N2)

Drafter: an in-session read-only Opus drafter commissioned by Tuesday s342 (commission written 21:53:36). Clock at the first read: `Sun 29 Nov 2026 21:54:10 AEDT`; at writing: `Sun 29 Nov 2026 21:56:07 AEDT` (both from `date`).

## BLUF
1. **No size meets all four conditions of the frame. STOPPED, and it is a money question for the product owner.** Seat X126's `vm-skus.out` lists exactly two sizes (`ROWS 2`). `Standard_B2s` is `Location: NotAvailableForSubscription`. `Standard_B2s_v2` (2 vCPU, 8 GiB, Zone restriction only, zone `3`) is the only usable size. Its Linux pay-as-you-go meter (`Virtual Machines Bsv2 Series` / `B2s v2`) is **A$0.1506 an hour, A$109.94 a month**. That makes the **plan A$171.47 a month, A$51.47 over the A$120 ceiling** (EXPIRING-GRANTS line 10: "spend above A$120 a month" is NOT granted).
2. **Draft written as a HOLD:** `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-11-29_B2260_ANSWER-1_vm-size_DRAFT.md`. It confirms the stop with the measured rows and the price, and tells the seat to touch nothing in Azure, keep its trees, and wait. It does not name a size.
3. **`cost2176.py` is NOT changed:** no size was chosen, so no changed copy was written. It is still sha256 `3f0e7c4b3658eeee8c8f95e92b99aafe15e7addf37e459426385d45a306b85ec` (MEASURED).
4. **There may be a way out that is not a money question. It is outside this frame, so I did not take it.** Two 2 vCPU / 4 GiB sizes price the plan within A$120 on the same public list: `Standard_B2ls_v2` gives a plan of **A$116.28** (A$0.075 an hour, the same as B2s), and `Standard_B2als_v2` gives **A$110.81** (A$0.0675 an hour). Neither appears in `vm-skus.out`, because `az2260.py:70` reads `--size Standard_B2s`. So whether this subscription is offered them is UNMEASURED. A wider read-only `vm list-skus` (for example `--size Standard_B`) would settle it, and that read is a coordinator's step, not a spend. See Q1.

## Facts re-measured (instrument, then result, then control)
- **vm-skus.out** (`/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/.tools/b2260-x126/logs/vm-skus.out`, sha256 `00f45ea8a2f411c6163b46b29abd39abb0d23faeec1ae30d6421a587cbf69b43`, 7000 bytes, rc file `0`, err empty). `d2263/skus.py` printed `ROWS 2`: B2s with Location and Zone (1, 2, 3) restrictions; B2s_v2 with a Zone (`3`) restriction only. Both rows: vCPUs 2, HyperV `V1,V2`, `TrustedLaunchDisabled` absent, x64. Memory: B2s 4, B2s_v2 8. Control: `/usr/bin/grep -c -i 'standard_b2s'` printed 2 (lines 150 and 326). **One correction to the seat's STATUS:** B2s_v2's zone restriction is zone `3` only, not zones 1-3. It does not matter here, because the template declares no zone.
- **Prices.** `d2263/price_vm.py` read at `2026-11-29T21:54:54+11:00` (`d2263/price_vm.out`, raw `d2263/prices-vm-raw.json`). The query: `armRegionName eq 'australiaeast' and priceType eq 'Consumption' and serviceName eq 'Virtual Machines' and armSkuName eq 'Standard_B2s_v2'`, currency AUD. It returned 8 rows. The one Linux pay-as-you-go row is `Virtual Machines Bsv2 Series | B2s v2 | 1 Hour | 0.1506`. Control: the same query for `Standard_B2s` returned `Virtual Machines BS Series | B2s | 1 Hour | 0.075`, which equals X92's `costs.json` unit `vm_b2s` 0.075 (sha256 `46830490...`, read only).
- **Re-priced plan.** `d2263/replan.py` (`d2263/replan.out`) replaced the B2s line with A$109.94 and kept the other 10 lines as the seat's `cost2176.py` run printed them at `2026-11-29T21:46:45+11:00`. Those 10 lines are RELAYED: the seat's run re-read every meter live, and I did not re-read the non-VM meters. Result: `PLAN TOTAL: A$171.47 of A$120 (always on)`, `PLAN OVER BY: A$51.47`. The 10 non-VM lines sum to A$61.53, which leaves room for a VM of at most **A$58.47 a month (A$0.0801 an hour)**. Control that can fail: re-pricing with B2s printed `CONTROL B2s 0.0750/h -> plan A$116.28 (seat printed 116.28): OK`.
- **Sizes outside the frame, for information only.** `d2263/price_candidates.py` read at `2026-11-29T21:55:40+11:00`, same filter for each `armSkuName`, Linux pay-as-you-go rows only (`d2263/price_candidates.out`). The 2 vCPU sizes, per hour and per month:

  | Size | Per hour | Per month | Against the A$58.47 room |
  |---|---|---|---|
  | `Standard_B2als_v2` | 0.0675 | A$49.28 | FITS |
  | `Standard_B2ls_v2` | 0.075 | A$54.75 | FITS |
  | `Standard_B2as_v2` | 0.135 | A$98.55 | over |
  | `Standard_B2ms` | 0.1506 | A$109.94 | over |
  | `Standard_A2_v2` | 0.1492 | A$108.92 | over |
  | `Standard_F2s_v2` | 0.1577 | A$115.12 | over |
  | `Standard_D2als_v6` | 0.1435 | A$104.75 | over |
  | `Standard_D2as_v5` | 0.1535 | A$112.05 | over |
  | `Standard_D2ls_v5` | 0.1577 | A$115.12 | over |
  | `Standard_D2s_v5` | 0.1705 | A$124.47 | over |

  The 1 vCPU sizes `Standard_B1ms` (0.0375, A$27.38) and `Standard_B1s` (0.0188, A$13.72) do not meet the 2 vCPU shape. Plan totals computed by `ifplan.out`: B2ls_v2 **A$116.28** (headroom A$3.72), B2als_v2 **A$110.81** (headroom A$9.20). For every size in this table, memory, Trusted Launch support and availability to this subscription are **UNMEASURED**: none is in `vm-skus.out`. The 4 GiB figure for B2ls_v2 and B2als_v2 is RELAYED from Microsoft's published size tables, not measured.
- **`az2260.py:70`** (seat's gate copy, `grep -n -F 'list-skus'`): `R("vm", "list-skus", "--location", "australiaeast", "--size", "Standard_B2s", ...)`. That `--size` value is why only two rows came back. The tool also refuses a reused label (seat STATUS, How to resume), so any new read needs a re-issued tool or a fresh lane folder.

## D-decisions (the drafter's)
- D1: the draft answer is a HOLD and names no size. The commission says that if no listed size meets all four, I say so and stop. I did not choose B2ls_v2 or B2als_v2, because neither is "listed in `vm-skus.out`".
- D2: no changed `cost2176.py` was written to scratch, because there is no chosen meter. If a size is chosen later, these replacements will be needed:
  - line 27: `armSkuName eq 'Standard_B2s'` becomes the new size;
  - line 28: the predicate's `productName`/`meterName`, for example `"Virtual Machines Bsv2 Series"` / `"B2ls v2"` or `"Virtual Machines Basv2 Series"` / `"B2als v2"`, as printed above;
  - line 67: the label `Server VM B2s (730 h)`;
  - line 129: the fixture's two rows, so that the selftest predicate still matches;
  - line 147: the selftest's expected 116.28. It stays 116.28 for B2ls_v2 at 0.075 if the fixture keeps 0.075; it becomes 110.81 (plus or minus rounding) for B2als_v2 at 0.0675.

  The key name `vm_b2s` (lines 27, 67, 129, `costs.json` `unit`) is best kept, so that no reader of `costs.json` breaks. Whether anything reads `unit.vm_b2s` is UNMEASURED.
- D3: the seat-facing text names no person and no card id ("the product owner's spend ruling").

## Q-questions for Tuesday (each with a default)
- **Q1 (route). Default: B.**
  - (A) A card for the product owner: raise the ceiling to about A$172 a month for `Standard_B2s_v2`, the only listed usable size.
  - (B) Tuesday, as coordinator, re-issues the seat's read tool (or a fresh lane) with one extra READ entry, `vm list-skus --location australiaeast --size Standard_B --resource-type virtualMachines --all`, and then commissions ANSWER-2. That answer would choose B2als_v2 (A$110.81) or B2ls_v2 (A$116.28) if the read shows either with no Location restriction and Trusted Launch not disabled.

  B is a read, not a spend. B goes to the product owner only if it also comes back empty.
- **Q2 (preference between the two if both are offered). Default: `Standard_B2ls_v2`.** It is Intel, in the same Bsv2 family whose read already came back, at the plan's own B2s price, so the A$116.28 total and the kit's cost lines stand unchanged. The cheaper alternative is B2als_v2 (AMD, A$5.47 a month less, headroom A$9.20).
- **Q3 (the `mVmSize` mutant's NEW value under route B). Default: `Standard_B2s_v2`.** `vm-skus.out` already lists it with no Location restriction, and a mutant is what-if only, never deployed, so its price does not count. B1s is not in any read. If the wider read lists B1s unrestricted, either works.
- **Q4 (publishing the HOLD). Default: publish it.** It records the confirmed stop and keeps the seat from acting. The seat's own deadline is the HARD STOP at 03:30 AEDT 2026-11-30 (seat STATUS Step 0). Re-launching the read and the remaining steps (green, the ten mutants, Step 8, Step 9) may not fit before then: UNMEASURED.

## UNMEASURED
- The availability, memory and Trusted Launch support of every size outside `vm-skus.out`.
- Whether what-if accepts a size that is Zone-restricted only, when the template declares no zone. That is the RELAYED reading of the restriction form.
- The 10 non-VM plan lines: RELAYED from the seat's 21:46:45 live run, not re-read by me.
- Whether any reader depends on the `costs.json` key `vm_b2s`.

## Literals in the draft (stamp_check.py)
`stamp_check.py` on the draft lists 13 claims and exits 1, because no sidecar exists. I did not write one: the commission names only the two outputs. I measured the claims and they are listed here for Tuesday's sidecar:
- `grep -c -i 'standard_b2s'` printed 2 (lines 150 and 326).
- `2026-11-29T21:54:54+11:00` appears once in `price_vm.out`.
- `READ 2026-11-29T21:46:45+11:00` appears once in the seat's `cost.txt`.
- The B2s control row appears once in `price_vm.out`.
- The CONTROL line and `PLAN TOTAL: A$171.47 ...` each appear once in `replan.out`.
- `## FOR TUESDAY` appears once in the seat's STATUS.
- `mVmSize` appears 5 times in kit B2260.

Tuesday's `--init` plus these lines will make it exit 0.

## Outside-the-fences disclosure
- HTTP: only GETs of `https://prices.azure.com/api/retail/prices`, 14 queries (2 + 12).
- No az, bicep, dotnet, tests or gh calls. No `cd`, nothing deleted.
- Read only: the seat's STATUS, `vm-skus.out`/`.rc`/`.err`, `cost.txt`, the logs folder listing, `az2260.py:70` (by grep), kit B2260, `cost2176.py`, X92's `costs.json`, and EXPIRING-GRANTS line 10.
- Written: the two outputs, plus scratch under `fleet/state/s342/d2263/` (`skus.py`, `price_vm.py`/`.out`, `prices-vm-raw.json`, `replan.py`/`.out`, `price_candidates.py`/`.out`, `prices-candidates-raw.json`, `ifplan.out`).
- One harness-side note: an early tool output was spilled by the harness to a file under `TUESDAY/4_Credentials/.claude/...tool-results/`. I did not read that file; I re-read the source with `sed` instead.

## FOLLOW-UP (Tuesday's 2026-11-29 message after the hold; drafted 22:05 AEDT by `date`)
- **Correction:** B2als_v2's plan total is **A$110.80** when computed from X92's exact units (non-VM A$61.5262 + 0.0675 x 730). The A$110.81 above summed already-rounded lines.
- **az2260.py, as asked** (`d2263/az2260.py`, sha256 `8fd649c2def102b511fe341228d14be67bf840d8bf6007ee51583e535a1777e1`): one exact replacement adds the `--size Standard_B` READ entry. `diff` is 2 lines (`70a71`). `list` last line: `LIST: 27 entries (13 what-if, 14 read, 0 write)`. Selftest count unchanged at 36 (DERIVED).
- **BLOCKER in that form:** `do_login` refuses any second login in the lane (`login.rc` exists; `az2260.py:265-266`). So "re-login per Step 4" cannot run with only the READ entry added.
- **The fix:** `d2263/alt-login2/az2260.py` (sha256 `1b346a328600fb323fb258cc97e7dacdb81793303fc1aae130e0b15a85d11e90`) adds labelled `login-2` and `login-3`, each once and each only after the previous logout. Diff: 22 lines against the strict copy, 24 lines against S8. The ANSWER-2 draft issues this copy by default (Stamp A3).
- **cost2176.py** (`d2263/cost2176.py`, sha256 `9637dab75b7a075e64e6a9e38226b9b7a150c3cf9bcb2fdd0a8fd8251e46b3fa`): 6 exact replacements, 37-line diff. It prices B2ls_v2 by default and B2als_v2 with `COST_VM=vm_b2als_v2`. Its 5 selftest checks are unchanged (DERIVED, not run).
- **New helper tools:** `skus_b.py` (sha256 `490df5e3...`, `SELFTEST: 8 of 8 PASS`, control on the saved read gives STOP, rc 8). `apply_size.py` (sha256 `e1f3e49c...`, prototyped on copies under `d2263/proto-*`: all OLD counts met for both sizes; a second apply refused, rc 3).
- `stamp_check.py` on ANSWER-2: 35 claims, no sidecar written (outside the named outputs).

## FOLLOW-UP 2 (seat X126's 22:24:22 STOP, no login label left; drafted 22:28 AEDT by `date`)
- `d2263/alt-login4/az2260.py`, sha256 `8f80e45a32a4de05b7d9e40b0e7ce96d6b8379f84c9d4c8484542a4d7dfd3006`, built from `1b346a32...` by 6 exact replacements (`d2263/make_alt4.py`). The diff is 111 lines against 1b346a32 and 115 against ea146851.
- **What it does.** It accepts `login-2` to `login-9`, in order, each once. A login runs only when the previous logout's `.rc` holds 0 AND that logout's argument list was `['logout']`. Every `run` now writes `logs/<label>.cmd` before az runs.
- **M1, no argument log.** The tool kept NO log of a call's argument list: `CMD:` went to stdout only, and only `.out`, `.err` and `.rc` were saved. The smallest sound check, applied:
  - the new `.cmd` record, for calls made by this copy;
  - for the three legacy logouts only (`logout`, `logout-2`, `logout-3`), rc 0 plus an empty `.out` AND an empty `.err`. Every other list entry answers JSON (for example `dep-before.out` is 2 bytes); only `az logout` leaves both empty. MEASURED: all three legacy logouts are 0/0 bytes with rc 0.
- **M2, selftest.** `SELFTEST: 48 of 48 PASS` (36 + 12 new), run with `TMPDIR` set inside `d2263/alt-login4/tmp`, stub only. Six tool mutants: 5 lowered the count; 1 (no-cmd-written) crashed the selftest.
- Draft: `tuesday/briefs/2026-11-29_B2260_ANSWER-4_login-labels_DRAFT.md`, 18 new labels named. `stamp_check.py` lists 47 claims; no sidecar was written.
