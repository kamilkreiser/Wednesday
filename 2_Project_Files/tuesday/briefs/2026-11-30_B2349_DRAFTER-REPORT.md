# B2349 DRAFTER REPORT (in-session drafter, Opus, READ-ONLY): the S4 OPEN kit, seat X149

Drafted for Tuesday s351. Clocks by `date`: start `Mon 30 Nov 2026 20:13:33 AEDT`, last check `20:41:34 AEDT`. Scratch `<d>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s351/d2349` (every print under `<d>/ev/`).

## Written
- Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-11-30_B2349_SEAT-X149_oxpd2-s4-open.md` (130 lines, sha256 `4de72d16...`, 10 stamp slots unfilled as designed: `grep -c` printed 10).
- Sidecar: `...B2349_SEAT-X149_oxpd2-s4-open.md.measured`. `stamp_check.py`: `91 claims, 91 measured, 0 not measured`, rc 0. Every right-hand side was printed by a program (`<d>/sidecar2349.py`). Three of the lines are zero counts on purpose, each with a control: the lane is absent (0, control 1), and `listKeys` appears 0 times in the entry list.
- Tool, in `<d>/seat-tools/`:
  - `open2349.py`: 1157 lines, sha256 `4177d9a66efed893e1c0c98c53607393c28a4cb7ac23045bd5c9d981ab55aee4`.
  - `dep2339.py`: kit B2339's tool copied unchanged, sha256 `d6b09c23...` (its pin). `open2349.py` loads it by that pin.

## Proofs (MEASURED)
- **Selftest:** `SELFTEST: 144 of 144 PASS`, run three times (`ev/selftest-1..3.txt`).
- **`list`:** `LIST: 17 entries (agent 17), 2 write entries (open, rollback: the namespace PATCH only), 8 refused entries, 0 write verbs in a read entry, 0 key verbs in any entry`.
- **`azprocs`:** `AZPROCS: 0 running az CLI processes of 1043 processes read`.
- **Mutants:** `MUTANTS: 33 made of 33, 33 made the selftest FAIL` (`ev/mutants.txt`). This covers the commission's five: the rule set written (m01 to m03), a second write (m04 to m06), no rollback on a FAIL (m07, m08), the precheck skipped (m12, plus m13 to m17 for lax prechecks), and a key read (m18 to m20).
- **Real answers:** `REAL: 11 of 11 as required` (`ev/realshape.txt`). The tool's judges ran in-process over scrubbed copies of the seats' real saved answers:
  - The precheck PASSes on X143's `ns-now`, `nrs-now` and `rules-before` with X146's `hyco-a1`.
  - The precheck FAILs on X142's pre-stage answers: `defaultAction Allow; rule set holds 0 IP rules`.
  - The postcheck PASSes on the real namespace answer turned Enabled, and FAILs as required on a namespace still Disabled, a rule set of default Allow, and a second planted rule.
  - The rbcheck PASSes on Disabled and FAILs on Enabled.
- **The address:** read in-process from X142's `whatif/green/parameters.json` (sha256 `9c4c4944...` = `dep2339.STAGE_PARAMS`). It is one global IPv4 equal to X142's `egress.json`. Its value was never printed (`ev/realaddress.txt`).
- **The ruling:** `decision_queue.sh show datasec-oxpd-relay-root-key-1130` printed `ruling:  choice='b'  ruled_ts=2026-11-30T18:09:49.729450+11:00` (`ev/card.txt`). The same ruling is in `CLARIFICATIONS.md:2120`.

## Q1: the narrowest form (MEASURED in az 2.92.0's source, never invoking az; `ev/forms.txt`, `ev/azlines.txt`)
**Recommended: (a) `az resource patch --ids <namespace id> --api-version 2021-11-01 --properties {"publicNetworkAccess":"Enabled"}`.** It is one HTTP PATCH of the namespace by id, and it names no other resource:
- `resource/_help.py:2059` says "Update a resource by PATCH request."
- `custom.py:2176` builds `GenericResource(properties=res)`.
- `custom.py:4239` calls `begin_update_by_id`.
- The SDK at `v2024_11_01/operations/_operations.py:796` sends `method="PATCH"`.

The other forms:
- **`az relay namespace update`** cannot do it. It uses api `2017-04-01` (`_update.py:25`), takes only `--name` and `--tags`, and does a GET then a full PUT. The whole relay module has 0 files that name `publicNetworkAccess` (control: `listenerCount` in 16 files). There is no network-rule-set command group.
- **`az resource update`** does a GET then a PUT of the whole namespace (`_help.py:2040`, `custom.py:4226`). That is broader.
- **The full template fails the commission's own test.** X142's compiled green rule set carries `publicNetworkAccess Enabled`, but the stage holds `Disabled`. So a what-if from today's state must also show the rule set changing, not "+1 leaf on the namespace and 0 other changes". This is DERIVED; no what-if was run.

**NEVER RUN:** how the Relay provider handles this PATCH. If the PATCH does nothing, the postcheck reads Disabled, the tool rolls it back (harmless), and the seat stops.

## Found while drafting (for Tuesday)
1. **X145 has ENDED** with `STOPPED: NEEDS TUESDAY unpack REFUSED ...` (MEASURED 20:29:02). Commission B2352 plans its resume seat, X150.
   - The tool requires X140 to X146 ended, and requires X150's STATUS to be absent or ended.
   - The panes of X142 to X146 and X150 are refused even if `beside.txt` lists them.
   - X150's kit should list `Datasec/OXPd2-X149` as never beside (Q5: the order is Tuesday's choice).
2. **The old az-process check is wrong both ways.** At 20:29 `pgrep -fl 'Caskroom/azure-cli'` matched other sessions' shell commands and `sleep 8; : .../bin/az` lines, so it shut the gate on processes that were not az. The az wrapper ends `exec "$PYTHON" -sm azure.cli` (`bin/az:73`), so a running az does not carry the Caskroom path once it has started, and the old pattern would miss it (DERIVED).
   - `open2349.py` uses the argv judge `az_cli` from the B2352 drafter's `lab2352.py` (unstamped, read at 20:30). It is proved here: four running-az shapes shut the gate, and five look-alikes do not.
   - On real `ps`: 5 of 1048 command lines named the az install, and 0 were judged a running az.
   - The kit's REFUSE line uses `open2349.py azprocs`, not `pgrep`.
3. **L2: the rule set has its own `publicNetworkAccess`** (Disabled at the stage). Whether Azure syncs it with the namespace's, and whether the endpoint admits the lab with only the namespace's setting Enabled, is UNMEASURED. The postcheck records it and does not judge it (Q2). The tunnel kit's sign-in will settle it.
4. **The stage-deploy tooling faults** (the `vm-id` label and the etag) do not apply here. This tool reuses only `dep2339.py`'s login, identity check and four read entries; it has no `principals` or `postjudge` path.

## Needs the product owner
Nothing. Ruling b covers the open and the kept key, and L9 is written into the kit, the BOARD line and FOR RECORDS.

## Not run by the drafter
No az command of any kind, no gh, no login, no Azure call, no what-if. Nothing read under `3_Access_Keys/` or `4_Credentials/`. No project write. GitHub BASE was not read (the kit reads nothing from the repository; Stamp S2 records it).

STARTABLE YES (after Tuesday's stamp; at 20:41 the gate's preconditions held: X140 to X146 ended, X150 absent, 0 OXPd2 panes, 0 running az)
