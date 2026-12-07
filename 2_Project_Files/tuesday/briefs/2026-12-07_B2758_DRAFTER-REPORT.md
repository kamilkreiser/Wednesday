STARTABLE A: YES after the stamp, once S3 answers Q-1 (the new blob is another recurring cost of about A$0.01 a month; the commission makes any added recurring cost a STOP, so the kit stops unless S3 rules it)
STARTABLE B: YES after the stamp, after A's READY, and with the HOUR in S7 (from the product owner's answer to the board message)

# B2758, drafter report: seat X331 (test server to afe5ebfa) and seat X332 (the phone sign-in window)

Scratch `<d>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s467/d2758`. No az, no printer call, no server call, no deploy, no GitHub write (GETs only, the project's GH_CONFIG_DIR, through `<d>/compare.py`). Never opened a file under `3_Access_Keys/` or `4_Credentials/`. Anything I did not run myself is written RELAYED, DERIVED, NOT RUN or NEVER RUN in the kits.

## Files
| File | What |
|---|---|
| `briefs/2026-12-07_B2758A_SEAT-X331_oxpd2-test-server-afe5ebfa.md` (+ `.measured`, 33 of 33) | kit A, 17.5 KB |
| `briefs/2026-12-08_B2758B_SEAT-X332_oxpd2-m577-phone-signin-window.md` (+ `.measured`, 36 of 36) | kit B, 18.0 KB, with the five-step sheet and the board message |
| `<d>/seat-tools/` `vm2758.py` `9d8df27b...`, `stamp2758.json` `202f25be...`, `dep2339.py` `d6b09c23...` (unchanged), `dllprobe.py` `458d80ec...` | kit A's tools |
| `<d>/seat-tools-b/` `m577_x332.py` `0f0a6f6a...`, `probe_x332.py` `0ef21072...` | kit B's two new tools |
| `<d>/mk2758.py`, `pins.py`, `mk_b.py`, `mutants.py`, `mutb.py`, `compare.py`, `probe_walk.py`, `chk_out.py`, `meas.sh` | how they were cut and measured |

## What is measured (instrument in the sidecars)
- Main is `afe5ebfa6e716837b324f40d85d1602e7dea7b38` now (`compare.py main`). Compare f25abc4c...afe5ebfa: ahead 1, behind 0, 4 files, `INPUTS: 0 changed, 0 setting lines, 0 no-patch`. `PhoneSignInPage.cs:65` ends `"login.microsoft.com"];`. Both stamp texts still occur once each at that sha. `boot.sh` there = BOOT_PIN.
- Kit A tool `vm2758.py`: `SELFTEST: 336 of 336 PASS`; `LIST` line unchanged (39 entries, 5 writes, 7 of 7 read scripts and 2 of 2 write templates on their pins); `PLAN: 48 az commands (3 writes)`; fake-az dry runs fire 53 of 53, refuse 312 of 312; 5 mutants of the changed rules: 3 killed, 2 survived (named in the kit).
- V-QR-1 (new, offline): `dllprobe.py` on X325's own f25abc4c build prints `login.microsoft.com utf16 0` and `DLLPROBE: QR HOST NO`; the new build's YES is PREDICTED. `--selftest` 5 of 5.
- Kit B tools: `m577_x332.py` 58 of 58 (new read-only `check` of both buttons), `probe_x332.py` 24 of 24 (the QR host list now has `login.microsoft.com`; a stand-in answering that address passes P2 and P3, a lookalike host fails P2); 8 of 10 mutants killed, the two survivors are an equivalent form and a weak label cell.

## Different from the commission, and what I could not measure
- **Size:** 17.5 KB and 18.0 KB against 6 to 10 KB. Kit A keeps X325's twelve steps (it must stand alone) and kit B inlines the azbridge recipe; I cut the verify table and partition once and stopped before cutting a safety line.
- **Kit A could not re-use `vm2748.py`** (its before state is X314's image, it demands the phone entry ABSENT, its backup folder exists); re-cut by 35 counted replacements, then re-pinned. NEVER RUN on Azure; its az lines are X325's.
- **V-QR-2 (the live QR row) is NEVER RUN in kit A** and named in kit B's dry run (Step 5, `probe_x332.py` P2 and P3: it presses at the server through the lab forwarder, starts ONE real device code at Microsoft, makes no printer call). Kit A has no forwarder and no key. Kit A measures the QR host offline instead (V-QR-1).
- **"ON" has no field.** The button record carries nothing but listing; the kit defines ON as listed and the fields as registered. The digests X326 read (16-hex prefixes, RELAYED) are printed as a NOTE, not a FAIL.
- **UNMEASURED:** every new line on Azure, the server, the printer or Microsoft; whether the device returns the same record bytes tomorrow; the printer's browser drawing the QR; the phone's camera; Microsoft redeeming the code; the server-side log of any window step (kit B has no az: a read-only journal read would be a separate Tuesday lane); whether 15 minutes holds for the QR path.
- Both kits' `.measured` hold a few `tokenizer artefact` lines for literals the stamp tool mis-paired on one line; the literals themselves are measured in their own lines.

## Questions (each with a default)
- **A Q-1 (STOP-class): upload the new blob (about A$0.01 a month; environment about A$116.32 of A$120; seven blobs on the account, none deleted).** Default yes, as S3 ruled for X325. It is another added recurring cost; every redeploy adds one. Alternative: a card first.
- **A Q-2:** the seat runs the way back itself if the image does not boot or serve. Default yes.
- **B Q-1:** the window holds him at most 45 minutes. Default 45 (the sheet takes about 15).
- **B Q-2 (STOP-class): the dry run starts ONE real device code at Microsoft.** Default yes, as X326's. Alternative: skip it and let the window be the first sight.
- **B Q-3:** no `azb-r`. Default yes. **B Q-4:** the board message says "about 15 minutes". Default 15.
- **For you:** in the board message, option b "11:00 tomorrow" and the 10:00 default are the commission's wording; I wrote them as given. Tuesday fills S7 from his answer.

## WAIT LINES (whole-file grep keys)
A: `STOPPED: NEEDS TUESDAY way back run,`, `STOPPED: NEEDS TUESDAY`, `BLOCKED:`, `HANDOVER B2758A-X331:`, `READY B2758A-X331:`.
B: `NEEDS KAM: PATH OPEN X332`, `STOPPED: NEEDS TUESDAY buttons check`, `STOPPED: NEEDS TUESDAY dry run failed`, `STOPPED: NEEDS TUESDAY`, `BLOCKED:`, `HANDOVER B2758B-X332:`, `READY B2758B-X332:`.
