# B2260 ANSWER-1 (DRAFT, drafter B2263) -- seat X126, lane N2: the VM size. THIS DRAFT IS A HOLD, NOT A SIZE

**Status of this draft: HOLD.** No VM size meets the whole frame Tuesday set (2 vCPU and at least 4 GiB; listed in your `vm-skus.out` with no `Location` restriction; cheapest Linux pay-as-you-go in australiaeast; the whole plan always on within A$120 a month). The one usable size your read lists prices the plan OVER the ceiling. The size is therefore not chosen in this answer. Tuesday publishes this file (as `2026-11-29_B2260_ANSWER-1_vm-size.md`) only as a hold, or replaces it with a size answer after the step named in "What comes next".

`<d2263>` below is `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s342/d2263` (the drafter's scratch, read only for you); `<lane>` is your kit's.

## Your STOP, confirmed (MEASURED by the drafter, by program over your saved read)
`python3 -I -B <d2263>/skus.py '<lane>/logs/vm-skus.out'` (file sha256 `00f45ea8a2f411c6163b46b29abd39abb0d23faeec1ae30d6421a587cbf69b43`, 7000 bytes; `vm-skus.rc` `0`, `vm-skus.err` empty) printed `ROWS 2`:
```
SKU Standard_B2s | tier Standard | size B2s | family standardBSFamily | type virtualMachines | locations ['australiaeast']
  vCPUs 2 | MemoryGB 4 | HyperV V1,V2 | TrustedLaunchDisabled None | CpuArch x64 | PremiumIO True | MaxDataDiskCount 4 | AcceleratedNet False
  RESTRICTION type Location | reason NotAvailableForSubscription | values ['australiaeast'] | info {'locations': ['australiaeast']}
  RESTRICTION type Zone | reason NotAvailableForSubscription | values ['australiaeast'] | info {'locations': ['australiaeast'], 'zones': ['1', '2', '3']}
SKU Standard_B2s_v2 | tier Standard | size B2s_v2 | family standardBsv2Family | type virtualMachines | locations ['australiaeast']
  vCPUs 2 | MemoryGB 8 | HyperV V1,V2 | TrustedLaunchDisabled None | CpuArch x64 | PremiumIO True | MaxDataDiskCount 4 | AcceleratedNet True
  RESTRICTION type Zone | reason NotAvailableForSubscription | values ['australiaeast'] | info {'locations': ['australiaeast'], 'zones': ['3']}
```
Control: `/usr/bin/grep -c -i 'standard_b2s'` over the same file prints `2` (lines 150 and 326, `"name": "Standard_B2s"` and `"name": "Standard_B2s_v2"`). One correction to your STATUS line: `Standard_B2s_v2`'s zone restriction names zone `3` only (not zones 1, 2, 3); it changes nothing here, the template declares no zone.

## Why the one usable size is not the answer (MEASURED, public retail price list, GET only)
Read `2026-11-29T21:54:54+11:00` by `<d2263>/price_vm.py` (output `<d2263>/price_vm.out`):
```
QUERY b2s_v2 | GET https://prices.azure.com/api/retail/prices?currencyCode='AUD'&$filter=armRegionName%20eq%20%27australiaeast%27%20and%20priceType%20eq%20%27Consumption%27%20and%20serviceName%20eq%20%27Virtual%20Machines%27%20and%20armSkuName%20eq%20%27Standard_B2s_v2%27
  ROW | Virtual Machines | Virtual Machines Bsv2 Series | B2s v2 | B2s v2 | 1 Hour | 0.1506 | australiaeast | type Consumption | sku Standard_B2s_v2 | eff 2023-09-01T00:00:00Z | primary True
```
(8 rows in all; the other 7 are Windows, Cloud Services, Spot or Low Priority meters.) The Linux pay-as-you-go meter is `Virtual Machines Bsv2 Series` / `B2s v2`, A$0.1506 an hour, **A$109.94 a month at 730 h**.

Re-priced plan (`<d2263>/replan.py`, output `<d2263>/replan.out`): the B2s line of the plan replaced, every other line as your `cost2176.py` run printed it at `2026-11-29T21:46:45+11:00` (`<lane>/logs/cost.txt`, RELAYED from your run, which re-read every meter):
```
PLAN Server VM B2s_v2 (730 h)                                       A$ 109.94   (REPLACED: was 54.75)
PLAN OS disk E4                                                     A$   4.64
PLAN Data disk E6                                                   A$   9.28
PLAN Server public IP, Standard static (730 h)                      A$   5.18
PLAN Public DNS zone (the mock-client subdomain)                    A$   0.71
PLAN Backups (ESTIMATE, not a meter)                                A$   2.88
PLAN Relay listeners x2 (730 h each, when connected)                A$  27.74
PLAN Private endpoint for Relay (730 h)                             A$  10.37
PLAN Private DNS zone privatelink.servicebus.windows.net            A$   0.71
PLAN Key Vault x2 (operations ESTIMATE)                             A$   0.02
PLAN Log Analytics (daily cap 0.16 GB, under the 5 GB free tier)    A$   0.00
PLAN TOTAL: A$171.47 of A$120 (always on)
PLAN OVER BY: A$51.47
```
Control that can fail: the same program re-priced `Standard_B2s` from the same read (`Virtual Machines BS Series` / `B2s`, A$0.075 an hour) and printed `CONTROL B2s 0.0750/h -> plan A$116.28 (seat printed 116.28): OK`.

A plan over A$120 is outside the product owner's spend ruling. That is not a seat's or a coordinator's choice.

## What you do now
1. **Nothing in Azure, and no new login.** Your STOP stands; this answer does not resume you.
2. Keep every tree exactly as your STATUS "Trees left" names it: `<clone>` on `b2260/x126-server-vm-template` at BASE `3f9d411a5cf5175e7688c7f988c7fed92a785673` with the 7 paths staged and nothing committed; `<lane>/whatif/green/` as built. Delete nothing; do not rebuild.
3. No edit of `serverVmSize`, C1's pin, J5's `mVmSize`, or `cost2176.py` until a size answer names the exact replacements.
4. Append one line to your STATUS under "FOR TUESDAY": `ANSWER-1 read` followed by the clock `date` prints, then `: HOLD, no size; waiting for a size answer.` (build the new STATUS content first, write it to a temp file beside it, `os.replace`, then `cmp` the prefix against a before-copy). Then keep your last line `STOPPED: NEEDS TUESDAY vm-skus: ...` as it is.

## What comes next (Tuesday's, not yours)
A size answer (ANSWER-2) will follow one of two routes: a wider read of the sizes this subscription is offered (a re-issued read tool or a fresh lane folder, since `az2260.py` refuses a reused label and its `vm-skus` entry is fixed to `--size Standard_B2s`), or a spend ruling by the product owner. It will name the size, every price line with its query, the re-priced plan, the exact replacements (the template's `serverVmSize` default, C1's pin, J5's `mVmSize` OLD and NEW, the kit sentences that name B2s), whether `cost2176.py` changes and its new sha256, and the resume point (your STATUS "How to resume").

## Stamp
- (A1) TUESDAY-READ: ____
- (A2) PUBLISHED-AS: ____

READ-WHOLE-BY-TUESDAY: ____
