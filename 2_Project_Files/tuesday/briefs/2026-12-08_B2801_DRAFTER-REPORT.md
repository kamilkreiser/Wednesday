STARTABLE: YES (kit X347, after the Stamp; G1; item 1 only; item 2 NOT in the kit, evidence confounded)

# B2801 drafter report: OXPd phone sign-in fixes after the 2026-12-08 printer test

**BLUF.**
- **The kit.** `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-08_B2801_SEAT-X347_oxpd2-phone-page-no-flicker.md` (10091 B). Its sidecar `.measured` has 12 of 12 lines; `stamp_check.py` rc=0.
- **The plan note.** `2026-12-08_B2801_PHONE-SIGNIN-PLAN.md` (all four items, the evidence and the card texts).
- **The fix.** The flicker is the page's 5 s whole-page refresh. The kit removes it while waiting. A script polls a non-taking state route `GET /panel/hub/phone/state` as an image (404 while waiting, 200 PNG after), then navigates once.

## Facts re-measured (instrument, clock)
- **Seat.** X347 is free: `ls Briefs | grep -i -c x347` -> 0 (control x345 -> 3); `b2801` -> 0. Lane `.tools/b2801*` -> 0 (control b2800 -> 1), at 11:08-11:13.
- **BASE.** Main `edf85d1e4ea47ede247aad5c99424ed8a5f2d93c`, read by GET at 11:03 (PR 237's squash).
  - Check-runs: 7, all success.
  - Push-run logs: Linux total 5766, skipped 4; Windows 5766, skipped 21; guards 48/46 (Linux) and 49/47 (Windows); `UNIT-TEST FLOOR: ran 162, floor 162`; `RULES: clean (1165 files)`.
  - The kit's `--total 5771` = 5766 + 5 (PREDICTED).
- **Open PRs at 11:11.** One: 238 (X345, `b2798/x345-oxl-lab`, head ce736978, 4 Lab files).
- **Partition** (`s482/d2801/disjoint2801.py`, output `disjoint2801.out`). The 8 owned rows are all at BASE. Against X345's 4 rows and PR 238's 4 files: 0 shared both ways; 0 under the Lab prefixes. Both controls FIRED.
- **Slots.** `heavy-slots` reads `2\n` (od -c), and 0 `wave1-heavy` locks were held at 11:08.
- **Status line.** `status_watch.sh:56` holds `"READY B"[0-9]*`. `READY B2801-X347: <40 hex>` matched it in a bash `case`; the control `READY: x` did not.
- **Read list.** 77755 B by program (`wc`-equivalent byte sums of named ranges), about 88 KB with the kit.
- **Frozen AFTER files** (`s482/d2801/after/`, built by `mkafter2801.py` from BASE blobs with counted, exactly-once replacements; ASCII, no CR; `words.py` clean):

| file | sha256 |
|---|---|
| PhoneSignInPage.cs | `1dc1d427...` |
| HubPaths.cs | `9cd95ff7...` |
| PanelPhoneSignIn.cs | `03d98e54...` |
| ServerHost.cs | `d56adf0c...` |

- **Tools.** Full sha256s are in `s482/d2801/tools_sha256.txt`, for S6.
  - clone, heavy, hosted3, mutants_c3 and words are byte copies of d2798's (`cmp`).
  - New: `owned_x347.txt`, `mutants_x347_frozen.json` (`--list` rc 0: 3 mutants, 2 suites, 6 cells; each OLD occurs once in AFTER and 0 times at BASE), `commit-message-x347.txt` (`words.py` clean) and `phone_script_x347.js` (22 lines).
- **Script and PNG.** A node simulation of the script with a fake `Image`: "done" navigates once after 3 probes; "never" stops at 400. `sips` reads the 67-byte PNG as 1x1; the control (a non-PNG) reads nil.

## D-decisions (drafter's)
- **D1: image probe, not XHR.**
  - The M577 has no `fetch`, and XHR was never measured on it (C-336).
  - Every page's CSP is `default-src 'none'` with no `connect-src`.
  - A local image load is MEASURED on the M577.
- **D2: the state route reuses `QrAddress`.** It is non-taking: `TryLook` would consume the entry. So `PanelPhoneSignIn` gains no new member, and the route reveals nothing the QR route does not.
- **D3: at or after the code's end, one refresh line and no script.** Otherwise a page drawn in the gap before the wait's own Expired would sit still for good.
- **D4: item 2 is left out of the kit.** The camera-versus-typed path and the address changed together.

## Q-questions for Tuesday (defaults)
- **Q1 (kit):** the poll address takes no query string (the folder's rule, `H/README.md:51`). Default (a).
- **Q2 (kit):** the at-end refresh. Default (a).
- **Q3:** PR 238 may land before X347 pushes. Pre-rule in S2: a main that moved by that squash alone (4 Lab files) is not a STOP for numbers, and `--total` = that main's Linux total + 5. Default yes.
- **Q4 (stamp correction):** the commission's "top row" of EXPIRING-GRANTS is the SPENT 2026-12-07 switch (line 9). The 2026-12-03 OXPd grant is line 12, and neither covers Graph reads or fixes (plan note, item 3).

## Needs Kam (cards; text in the plan note)
- **datasec-oxpd-phone-qr-address:**
  - (a) QR to `microsoft.com/devicelogin` for the global cloud. **Default.**
  - (b) A two-minute phone check first.
- **datasec-oxpd-phone-access-diagnose:**
  - (a) An agent runs 7 read-only calls under his stored sign-in. **Default.**
  - (b) He assigns the test account in Entra.
  - (c) Both.
- **datasec-oxpd-phone-short-code:**
  - (a) Our own 6-digit pairing.
  - (b) Microsoft's code, larger.
  - (c) (b) now, (a) after a reachability check. **Default.**

## UNMEASURED / never run
- No build, compile or test (the kit's Step 3 compiles and mutant-compiles).
- No az, Graph, printer, relay or deploy; no HTTP to any hosted host.
- Not measured:
  - The M577's re-request of a failed image address.
  - Microsoft's user_code length.
  - The sign-in log's error code.
  - Whether a phone can reach the server.
- The GitHub code-search census (index of the default branch) was used for the reference counts; the controls fired (`phone/qr` 4).

## Outside the fences
None.
- Writes: this report, the kit and its `.measured`, the plan note, and scratch under `fleet/state/s482/d2801/`. A first `.measured` and 4 misplaced copies were moved there to `_quarantine/`.
- OXPd reads: GitHub GET under OXPd's `GH_CONFIG_DIR` plus plain file reads.
- Microsoft Learn: 4 pages read by WebFetch.
