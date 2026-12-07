STARTABLE A: YES after the stamp, once S3 answers Q-1 (the new blob is an added recurring cost of about A$0.01 a month: the commission makes that a card, your call)
STARTABLE B: YES after the stamp and X325's READY, once S3 answers Q-1 and Q-2; the window (the product owner's part) waits for ANSWER-1, because X324 STOPPED and the public client switch is not on

# B2748, drafter report: seat X325 (test server to f25abc4c) and seat X326 (a second M577 button for the phone sign-in)

Scratch `<d>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s465/d2748`. No az, no printer call, no server call, no deploy, no git write. GitHub GETs only (the project's GH_CONFIG_DIR, as `stamp_x314.py` does). Never opened a file under `3_Access_Keys/` or `4_Credentials/`.

## Files
| File | What |
|---|---|
| `briefs/2026-12-07_B2748A_SEAT-X325_oxpd2-test-server-f25abc4c.md` (+ `.measured`, 24 of 24) | kit A |
| `briefs/2026-12-07_B2748B_SEAT-X326_oxpd2-m577-second-button.md` (+ `.measured`, 27 of 27) | kit B, with the phone step sheet |
| `<d>/seat-tools/vm2748.py` `c6522c3c...`, `stamp2748.json` `81af8641...`, `dep2339.py` `d6b09c23...` | kit A's tool |
| `<d>/seat-tools-b/m577_x326.py` `56cd035a...`, `probe_x326.py` `1231cd2f...` | kit B's two new tools |
| `<d>/mk2748.py`, `<d>/pins.py`, `<d>/vm2729_to_vm2748.diff` (63 hunks) | how vm2748.py was cut |
| `<d>/compare.py` | the GitHub reads (main, compare, inputs, raw) |

## Kit A: the tool could not be re-used as it stands
`vm2729.py` does take the target sha from its stamp file (`:7`-`:9`, `:113`-`:117`), but: its before state is X307's image (`:82`-`:88`; precheck FAILs on X314's values); its PAGES-BEFORE needs both texts ABSENT (`:1538`-`:1542`; c3f26116 already shows them, so it FAILs before any write); its backup folder `x314` now exists on the VM (`:209`, `:324`, `:1148`), so precheck and `upd` refuse. `mk2748.py` re-cuts it with 47 counted replacements; `pins.py` re-pins `jf`, `jp`, `upd`, `back` (the other five scripts keep their pins: their az lines ran for X314).
- **New in the `jp` read:** `POST /panel/entry` and `POST /panel/entry/phone`, each with an EMPTY urlencoded form. At f25abc4c both answer 400 SignInAgain to that and start nothing (`PanelRoutes.cs` byte-equal at both shas; `PanelPhoneSignIn.cs:424`-`:435`). Before: the phone entry must be absent (404/405), the existing entry 400 and recorded. After: both 400 SignInAgain, the existing entry equal to its before answer. This is the live read-only check the commission asked for. NEVER RUN on Azure; the template ran under the fake's /bin/sh (macOS), not Ubuntu's dash (POSIX forms only).
- **Measured:** `SELFTEST: 334 of 334 PASS` (TMPDIR outside the project); `LIST: 39 entries, ...` unchanged; `PLAN: 48 az commands (3 writes)`; dry runs fire 53 of 53, refuse 312 of 312; 6 mutants of the new rules, 5 killed, 1 equivalent (an absent before record still FAILs by the comparison).
- **New settings: none.** compare c3f26116...f25abc4c: ahead 2 (PR 222, PR 223), 20 files under `src/` and `tests/`; `INPUTS: 0 changed, 0 setting lines, 0 no-patch` (X314's rule); boot.sh = the pin; the phone entry uses the existing `EntraOptions` (ServerHost.cs patch). Main is f25abc4c now (`compare.py main`).
- `stamp2748.json` is pre-written by me with base f25abc4c and X314's two texts (both still on one line each at f25abc4c, MEASURED). Check it or rewrite it at the stamp.

## Kit B
- **The existing button:** id `864b6ab7-1af2-4d02-9a90-3b940086c7d1`, target `https://printsuite.mock.datasec-rd.com/panel/entry` (X308 STATUS lines 67, 78; BUTTON PASS by X315 09:51 and X321 11:33). Same host as the new target.
- **`m577_x315.py` assumes one button:** `:76` (`len(recs) == 1`), `:30` (TARGET), `:87`, selftest `:235`. `m577_x326.py` judges two buttons and compares the Datasec record BYTE FOR BYTE: sha256 of its raw bytes as the printer sent them, and of its parse, before and after. 37 of 37; its envcheck parsed X308's real `b2-dry.out` correctly.
- **The register:** X308's proven lab path (`panelkey_x308.py lab`, the key in-process), title `Datasec phone`, position 2, post `device=$DEVICE_SERIAL_NUM$&panelkey=<key>` (X323 FOR TUESDAY). A new lab build at BASE: the lab sources are unchanged since X308's build, but `lab_run_env2.py` runs `<lane>/clone`'s dll.
- **`probe_x326.py` (21 of 21; 12 of 12 mutants of both new tools killed):** the press as the button makes it, the phone page, the QR PNG, the script, and the page again after 12 s. The press starts ONE real device code at Microsoft (Q-2). P5 is the first read that can show the public client switch is off ("Sign-in did not work" after the server's polls). Which Microsoft call refuses a confidential app is UNMEASURED.
- **Window:** no `azb-r` (the phone sheet makes no server-to-printer call). The product owner is told to walk only on ANSWER-1.

## Questions (each with a default)
- **A Q-1 (STOP-class):** upload the new blob (about A$0.01 a month, environment to about A$116.32 of A$120). Default yes. The commission says an added recurring cost is a card. X314 made the same upload without one.
- **A Q-2:** the seat runs the way back itself if the image does not boot or serve. Default yes, as X314.
- **B Q-1 (STOP-class):** title `Datasec phone`, position 2, the button STAYS. Default yes.
- **B Q-2 (STOP-class):** the dry run starts one real device code. Default yes.
- **B Q-3:** no `azb-r`. Default yes.
- **For you:** X324's last line is `STOPPED: NEEDS TUESDAY agent login refused at read; the switch needs the product owner's sign-in`. Kit A does not depend on it. Kit B registers and dry-runs without it, but its window waits for your ANSWER-1.

## WAIT LINES (whole-file grep keys)
A: `STOPPED: NEEDS TUESDAY`, `STOPPED: NEEDS TUESDAY way back run,`, `BLOCKED:`, `HANDOVER B2748A-X325:`, `READY B2748A-X325:`.
B: `NEEDS KAM: PATH OPEN X326`, `STOPPED: NEEDS TUESDAY phone start refused at`, `STOPPED: NEEDS TUESDAY`, `BLOCKED:`, `HANDOVER B2748B-X326:`, `READY B2748B-X326:`.

## Different from the commission
- **Size:** A is 15 KB and B is 17 KB, not 6 to 10 KB. A carries the re-cut's reasons. B carries two new tools and the window. I did not cut a safety line to reach the size.
- Kit A needs a re-cut tool (above), not the landed one. Kit B needs two new tools, and kit B's dry run starts a device code (Q-2).
- The phone sheet's steps come from the landed page texts (`HubStrings.cs` at f25abc4c), not from a measured screen.

## UNMEASURED
Every new line of both kits on Azure, the server, the printer or Microsoft. Whether the device's GetTopLevelButtonRecords returns the Datasec record in the same bytes on two reads (if it does not, AFTER FAILs safely and stops). Whether `login.microsoft.com/device` instead of `microsoft.com/devicelogin` comes back (that host is not on the QR list, so P2 FAILs).
