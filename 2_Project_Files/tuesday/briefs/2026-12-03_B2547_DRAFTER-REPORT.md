STARTABLE: PARTIAL. Three kits are drafted. X227 (D2) and X228 (D3) are complete; each starts once the kit before it is READY. X226 (D1) Part A can start on the stamp. X226 Part B is NOT startable until its Azure tool `vm2547.py` is built (Q1, default: a tool drafter B2547T tonight).

## BLUF
1. **D1, X226** (`2026-12-03_B2547A_SEAT-X226_oxpd2-vm-server-to-main.md`). This is a deploy kit, as ADDENDUM-1 requires. Part A builds the server image from main and saves it as a new tarball. It makes no Azure call. Part B uses the OXPd agent login inside `oxpd2-dev-rg`, and `az account show` must match the project's pinned tenant `ec01829b` and subscription `a6b8fe11` before every call, or the seat stops. Part B then does:
   - one blob upload under a new name, never overwriting;
   - one run-command that backs up the VM's boot script and three boot keys, then replaces them with main's;
   - one VM restart, after which the boot, health and listener are measured;
   - one DNS A record, `printsuite.mock.datasec-rd.com` -> the lab Mac `192.168.20.220`.
   Cost is about A$0.01 a month (ESTIMATE). The kit carries a board line and an undo list.
2. **D2, X227** (`..._B2547B_SEAT-X227_oxpd2-m577-to-azure-server-tls.md`). The lab's azbridge listens on `<mac>:443` for `lab-to-server`, using X159's proven recipe with only the bind address changed. The mock root CA goes into the M577's store by OXPd import. Two Print-URI requests go to `https://printsuite.mock.datasec-rd.com/health`: one before the import as a control, one after. Zero pages are expected. The kit makes no Azure call.
3. **D3, X228** (`..._B2547C_SEAT-X228_oxpd2-m577-onboarding-one-button.md`). The kit runs the lab's own writes in onboarding's order: the CA (found present), one sign-in agent pointing at `/oxpd1/agents/authentication`, and one button pointing at `/panel/entry`. It carries BACKLOG item 284's five differences, each either carried or recorded. Kam looks at the panel while azbridge is up.

## Why three kits
- D1 is the only part that touches Azure.
- D2 and D3 are device runs with different writes and different undo lists.
- D3 needs D1's agent route. That route landed after the VM's image `ca735b72`.

## Facts re-measured (instruments)
- Main is `7618be4a` (`gh api git/ref/heads/main`, 16:04). `compare ca735b72...7618be4a` reads ahead_by 64. Under `packaging/` it lists only `boot.sh` and `README.md`, so `compose.json` is unchanged.
- The VM runs `datasec-suite-server:ca735b72b521`, read from X129's `deploy.parameters.json` (printed with the sensitive values masked).
- The VM gets its boot env only as custom data (`main.bicep:539`, `:413`-`:415`).
- The credentialed onboarding run has no entry point (`Onboarding/README.md:87`, `:124`). The agent route checks the callback credential and refuses a caller without one with 401 (`AgentRoute.cs:11`-`:16`).
- The mock root's DER sha256 is `490b695d...`, which matches C-155.
- The azbridge binary's sha256 is `be57da39...` and the lab key path exists (checked with `test -e` only).
- Port 443 on this Mac was free (`lsof` rc 1).
- `ci.yml:79` publishes the full edition and `:85` the `SuiteEdition=oxpd1` edition (Q6 in the D1 kit).
- `stamp_check.py` exits 0 on all three kits (55, 27 and 16 claims).

## Run order and earliest start (Fri 2026-12-04, ESTIMATES)
1. **B2547T**, the tool drafter for `vm2547.py`, tonight. It waits on Tuesday's commission.
2. **X226 Part A** from 08:00. It waits on the stamp only.
3. **X226 Part B** from about 09:00. It waits on the tool's sha256 in Stamp S8. READY about 12:00 (180-minute window).
4. **X227** from about 12:30. It waits on X226 READY with `RESOLVES`. READY about 14:00.
5. **X228** from about 14:30. It waits on X227 READY and Kam's window (Stamp S7). READY about 16:30.

## NEEDS KAM (each with its default)
- **K1, Fri about 14:30-16:00:** look at the M577 home screen for the "Datasec X228" button and tap it once. Default: no answer within 30 minutes is recorded as `NOT ANSWERED`, and the kit goes on.
- **K2, same window:** press Sign In and say what the panel shows. Default: the same as K1.
- **N1, only if the printer cannot print:** check the printer. Default: the seat stops.
- **Window card for X228's Stamp S7.** Default: Friday afternoon.

## Questions for Tuesday (each with its default)
- **D1 Q1:** build the tool. Default: commission B2547T tonight.
- **D1 Q3:** route a is a run-command, not a redeploy. Changing custom data on the existing VM is UNMEASURED; I have only my memory of the docs. The drift is named as a limit for the records.
- **D2 Q1 / D3 Q2:** the CA, agent and button stay on the printer for Kam's testing. Their undo commands are named in the kits.
- **D3 Q1:** run D3 without the callback credential, so the 401 is expected and recorded. The credential's entry point needs a separate code lane, which is not drafted here.
- **D3 Q3:** the button target is `/panel/entry`, which the server maps as a POST. Whether the device opens a button's target by POST is UNMEASURED.

## UNMEASURED
- Whether the registrar's delegation of `mock.datasec-rd.com` answers.
- Which DNS server the printer uses.
- Whether azbridge can bind 443 as a normal user.
- How the M577 handles a button with no icon.
- Whether the VM's current boot script equals `ca735b72`'s.

## Outside the fences
- Workspace hard rule 4's list of environments does not name tenant `ec01829b` or subscription `a6b8fe11`. The project's records do. This is for Tuesday to reconcile.
- Each kit says it runs no gate. The B2544 kits and X219 share no path with these kits.
- I wrote only the three kits, their three sidecars, this report and scratch under `fleet/state/s371/d2547/`.

DONE B2547: /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-03_B2547A_SEAT-X226_oxpd2-vm-server-to-main.md /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-03_B2547B_SEAT-X227_oxpd2-m577-to-azure-server-tls.md /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-03_B2547C_SEAT-X228_oxpd2-m577-onboarding-one-button.md
