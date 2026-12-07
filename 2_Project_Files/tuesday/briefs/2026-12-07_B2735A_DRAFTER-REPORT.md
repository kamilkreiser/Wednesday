STARTABLE: YES - after the stamp (S1 to S7); no other seat needed first. Kit 16093 bytes.

# B2735 drafter report: seat X317, the M577 browser capability test

**In short.** The kit and three small tools are ready to stamp. The seat reads the printer's settings, serves one page from this Mac, adds a second button "Datasec test", the product owner presses it once, the page reports its own results back, then the button is removed and the page stopped. Two device writes. One thing is decided by the stamp: Q-1, plain HTTP and a new button tool instead of the lab.

## Decisions the drafter made
- **Plain local listener, not azbridge (measured, not assumed).** This Mac is 192.168.20.220/24 and the printer 192.168.8.157, so the path is routed. X315's watch counted sockets whose peer was 192.168.8.157 on this Mac's 443 at 10:10 and 10:12 today, so the printer reaches this Mac's 443 directly. Other ports are UNMEASURED, so the page is served on 443. The azbridge forwards only to the test server and cannot serve a page from this Mac.
- **Plain HTTP on 443** (`http://192.168.20.220:443/x317/cap`). No certificate the printer trusts can be made here: the issuing CA key is in Key Vault, and the server key is on the VM. HP allows an HTTP target (`uiconfiguration.xsd` line 357). The user can bind 443 only on 0.0.0.0: 127.0.0.1:443 got errno 13 and 0.0.0.0:443 bound (MEASURED). The firewall is off (MEASURED).
- **A new button tool (`button_x317.py`).** The lab's `oxpd1 write` takes https targets only (`Oxpd1Command.cs` `Address`, X308's clone at `89f9a3b5`). The tool sends the lab's own envelope of 2026-12-06, with no post string. It will not write the Datasec button 864b6ab7, and `remove` only removes a button titled "Datasec test". The Datasec button is checked with X315's `m577_x315.py button` before and after.
- **Two CDN hosts.** Microsoft's sign-in page, fetched from this Mac at 10:24, names `aadcdn.msauth.net` 13 times and `aadcdn.msftauth.net` 3 times, so both are tested. For each host there is an image (favicon .ico, 17 KB) and an inert script (the error-strings bundle). All four returned 200 at 10:27 (`cdncheck` PASS). The SVG logo was not used, because an old browser may not draw SVG in an `<img>`.
- **Added rows beyond the commission:** PROMISE, COOKIES, a local image and a local script (controls, so a CDN failure is not confused with "no external loads at all"). The page posts its results at 3, 15 and 30 s, inside the printer's 60 s idle limit.
- **EWS paths for network and date are UNMEASURED** (the records hold only DisplaySettings, SignIn, CertificatesTabs and a few others). So `ews_x317.py` walks the printer's own menu links: GET only, at most 30 pages, with a deny list (save, apply, reset, sign, print, test ...). It uses one sign-in through `m577_x315.py`'s flow, then signs out. The serial is blanked from the saved texts.

## Questions (4; one STOP-class)
- **Q-1 (STOP-class):** HTTP page on 443 plus `button_x317.py`, not the lab. Default yes. Whether the M577 accepts an http target is UNMEASURED; Step 7 finds out, and a refusal leaves nothing on the printer.
- **Q-2:** the test button lives only for the window. Default yes.
- **Q-3:** test both CDN hosts. Default yes.
- **Q-4:** the EWS menu walk after one sign-in. Default yes.

## Tools (`/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s464/d2735/seat-tools/`)
| Tool | sha256 | Selftest last line (one recorded run, `selftests.out`, TMPDIR in the scratch) |
|---|---|---|
| `cappage_x317.py` | `6ac69ced1f384989683226431f9be458946dd4e2c5238a582ba7e33522d8fdf1` | `SELFTEST: 31 of 31 PASS` (this includes running the page's scripts in node against a stand-in document, ES5-only and ES2015-failing cases) |
| `button_x317.py` | `ed76dcff9c25ad8d8e178ccce60ada074ef82d37a164975056cb91bd16e1edd1` | `SELFTEST: 21 of 21 PASS` |
| `ews_x317.py` | `ec14a78d316166ffb83901cc9ddfcea3184fa3c7fa7a7f7b19f57d77e78285e5` | `SELFTEST: 15 of 15 PASS` |

## What was never run
- Each tool against the printer: the EWS read, `button_x317.py list/add/remove --execute` and `m577_x315.py`. No call was made to the printer, the test server or Azure, and no azbridge was started.
- Run from this Mac only: `cdncheck` (4 GETs to Microsoft's CDN), one GET of Microsoft's public authorize page (to learn the asset names), a 3-minute loopback test of `serve` with one `selfget` on 127.0.0.1:18317, and a bind-only check of 443 (no listen). Their outputs are in `<d>/measure/`.
- No mutant runs. During development the button selftest had a fake-transport bug and the EWS deny list blocked "Information" (it matched "format"); both were fixed before the recorded run.

## Notes for the stamp
- S6 must be later today and within 4 hours of the start, or the listener refuses to start (`end_time`).
- The `<info>` serial was found in-process at 10:30 (10 characters, sha256 prefix f50ea2425e34; not printed).
- The kit's NEEDS KAM line tells him to wait 30 s and then photograph the screen. The 60 s idle timeout then returns the printer to Home.
- `__pycache__` from one drafter import was moved to `<d>/_quarantine/pycache-1030`.
