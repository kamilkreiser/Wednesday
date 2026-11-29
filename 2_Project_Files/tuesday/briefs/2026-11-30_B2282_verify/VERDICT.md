GATE B2282: GO WITH FINDINGS

Gate B2282, tier G1 (credential handling), one reader (Opus), read-only. Lane under review: B2279 seat X130, Datasec / OXPd lab. Clock at gate start: `date` printed `Mon 30 Nov 2026 02:47:27 AEDT`. Scratch: `fleet/state/s344/g2282/`.
**Fences kept:** I did not read, grep, hash or list `4_Credentials/.env` or anything else under a `4_Credentials/` folder. I opened nothing under `/private/tmp/b2279-x130`. I made no network call (no Graph, no az, no browser, no curl), did not run `leak2279.py scan`, used no `cd`, deleted nothing and sent no mail or card. The only files I wrote are in my scratch folder and in this folder.

**What I read whole:** the commission; the kit `2026-11-30_B2279_SEAT-X130_oxpd-test-user-oath.md` (157 lines); ANSWER-1 (11 lines); the X130 STATUS; `REPORT.md`; `UNDO.md`; all 37 files in `logs/`; both `shots/*.json.refused`; the three files in `state/`; and the four tools plus B2166's `totp.py`, read as code. Hashes, MEASURED with `shasum -a 256` on `<lane>/tools/*`: `lab2279.py c309f967...`, `cdp2279.mjs 2bd4080a...`, `pngmask2279.py d3eced91...`, `leak2279.py c3b34fb1...`. Each equals THE TOOLS, and byte counts 9832/23613/6531/3094 also equal it. `totp.py d67429c5...` equals SOURCES. The Step-0 kit copy against Tuesday's kit: `cmp` rc 0.

## Judgement by question

**(1) Did a secret reach anything but the credentials file? No evidence that one did.**
- In the code, every secret path goes by NAME. `type-env` reads the value in-process and types it with `Input.insertText` over the loopback WebSocket. `type-totp` takes the code from the child's stdout and never prints it. `seed-store` sends the page's key straight to `envPut`. `tap-new` pops `temporaryAccessPass` from the response before it prints the row (lab2279.py:154-155). The token is never printed: `whoami` prints claims only.
- No secret is on a command line or in an env var. The only argv values are tags, element numbers, env NAMES and method ids. The `X130_*` env values are paths.
- `look` prints input values only for `type=submit` (cdp:144).
- Sidecars hold rect geometry only (read).
- `state/totp-last-step` holds a step number, `59865556`, not a code.
- Seat's scan: `logs/leak.txt` printed `LEAK SCAN: 0 hits in 56 files (5 values)`, and its control printed `CONTROL FIRED`. RELAYED: Tuesday's reading is the same.
- **My own shape scan** (no env read; `g2282/shape_scan.py`; 56 files, lane `tools/` excluded) over the lane and STATUS: JWT 0, `access_token` 0, `client_secret` 0, `"temporaryAccessPass"` 0, `#code=`/`#id_token=` fragments 0, unbroken base32 run of 16+ chars 0, lone 6-digit line 0. Control: a planted file fired 8 of 8 patterns. The grouped-base32 pattern hit 22 times. I printed every hit: all 19 outside the scratch folders are English words (e.g. `cess Pass\nShow Temporary`, `ines kept byte for`), and the other 3 are the leak controls' synthetic `planted.txt`.
- I listed the scratch folders. The selftest `env` files hold synthetic `A=1/B=café/C=3/NEW_ONE=v3`. `_quarantine/` is empty.
- **Not covered (UNMEASURED, fenced):** the two browser profiles. See finding m4.

**(2) Are P1 and P2 real evidence? YES. A TOTP sign-in with no pass is PROVEN on the look files.**
- Order (MEASURED from the files and mtimes): `05-tap-del.txt` printed `status 204` and `06-taps-after.txt` printed `rows 0`, both at 02:34. `state/chrome-proof.json` printed `started 2026-11-29T15:36:57.586Z`, which is 02:36:57 AEDT. `proof-01` is at 02:37. Step 4 came before Step 5.
- `proof-02` shows "Enter password" and no pass prompt. In contrast, `reg-02` showed "Enter Temporary Access Pass" directly while a pass was alive. That corroborates that no pass existed.
- **P1** (`proof-04`): `Enter code` / `Enter the code displayed in the authenticator app`, `input/tel #idTxtBx_SAOTCC_OTC`, at the tenant authorize URL.
- After the code, `proof-05` (`/common/SAS/ProcessAuth`) shows no refusal text.
- **P2** (`proof-06`): `mysignins.microsoft.com/security-info`, with `Authenticator app` / `Time-based one-time password (TOTP)`.
- All 19 look files are on allowed hosts: 9 `login.microsoftonline.com`, 10 `mysignins.microsoft.com`. `host outside` appears 0 times (`grep -ci`; control: the tool source counts 1).
- Limits (Info i1): the evidence is page text only, with no saved image and no Entra sign-in log. Why "Stay signed in?" came before the code prompt is UNMEASURED.

**(3) Were only the stated tenant objects touched? YES, on every record that exists.**
- The only mutating results in the logs (`grep -l '^status 20[14]'`) are `03a` (DELETE `c190de05`, 204), `04` (POST, 201, `58c80e68`) and `05` (DELETE `58c80e68`, 204). Both lists afterwards show `rows 0`.
- `lab2279.py` can only list, mint or delete passes for the one hard-coded user (code read). It cannot reach policy, user or app objects.
- The security-info list (`reg-15`, `proof-06`) shows exactly Password plus one Authenticator app (TOTP), so there is no duplicate registration. Password `Last updated: 2 days ago`, so it was not changed here.
- Limit: calls the seat made without logging them cannot be ruled out from files (RELAYED from STATUS: "only one pass was minted").

**(4) ANSWER-1's use: correct.**
- Both rc 1 cases (`reg-16`, `proof-07`) are rect 0, `x 312`, `w 506.203125` (right edge 818.203), `h 27`, dpr 1, with `27 pixels differ`, which equals one column of the rect's height. Rect 1 (edge 538.609) is BLANK.
- **TESTED** (`g2282/round_test.py`, using the lane's own `pngmask2279.write_png` and `check`): a synthetic image with the overlay painted to the nearest pixel (818, 539) reproduces the run's lines exactly: `MASK 0 key-text 507x27 device px: NOT BLANK (27 pixels differ from 0,0,0)`, `MASK 1 ... BLANK`, `FAIL`, rc 1. Painted outward (819) it prints `PASS (2 of 2 rects blank)`, rc 0.
- Both masked runs are English text that the key pattern over-redacted (`use to [REDACTED] or reset`, `Sign-in me[REDACTED] is unavailable`), not a key.
- No image was written, no shot was retried and no tool was edited (hashes unchanged).
- The rc 4 on `reg-key` is the kit's own case.

**(5) Defects to fix before the tools are reused:** see the findings below.

## Findings

**Blocker:** none.

**Major (fix before any reuse of the tools; none was hit in this run)**
- **M1. Mask rounding mismatch.** FOUND by code, TESTED by synthetic PNG. `PAGE_MASK` (cdp:248, 259) writes fractional CSS rects. Chrome paints them snapped, nearest-rounded (DERIVED from 818.203→818 and 538.609→539). `pngmask2279.py` (lines 52-53) checks floor..ceil. The same applies on the y axis and when dpr is not 1. **Fix:** compute the rect once in device px, outward (floor left/top, ceil right/bottom), paint exactly that integer rect divided by dpr, and write the same integers to the sidecar, so both tools read one geometry. This is ANSWER-1 item 4, confirmed.
- **M2. `look` logs URL fragments.** FOUND by code at cdp:156, TESTED. `v.url.split("?")[0]` strips the query but not a `#` fragment. `https://mysignins.microsoft.com/#code=…&id_token=…` printed `CARRIES the code`; the query form printed `code stripped`. An OAuth fragment response captured by `look` would put an auth code or id_token in a log in clear. Not hit: the fragment shape scan counted 0 in 56 files. **Fix:** print `origin + pathname` only.
- **M3. Typing does not check the host.** FOUND by code. `HOST_OK` is used only as a marker in `look` (grep: 2 hits, the definition and line 155). `type-env`, `type-totp` and `click` act on whatever page is current, so a navigation between `look` and `type-env` could put the password on a non-allowed host. The kit's "the driver refuses others" holds for `goto` only. Not hit: 0 off-host look files. **Fix:** re-read `location.href` in the same `evalJs` as `centre`, and refuse unless `HOST_OK` matches.

**Minor**
- **m1. Redaction and the leak scan miss a key split across lines or tabs.** FOUND by code, TESTED. `redact` returned 0 runs for `JBSW\nY3DP\nEHPK\n3PXP` and for the tab-separated form (controls: one-line form 1, space-grouped form 1). `leak2279.forms` (line 28) adds only the space-grouped form. Not hit: `reg-08` held the key in one node, and `seed-store` saw `whole-text key-shaped nodes 1`. **Fix:** add `\s` to `KEY_GROUPS` and newline/tab-joined forms to `forms`.
- **m2. The key view can never be shot.** DERIVED from code at cdp:255 and 274 and from `reg-08`/`reg-10`. The key view's own wording ("Open the QR code scanner…") trips `qrWords` while it shows no QR image, so `shot` refuses with rc 4 on exactly the view the mask proof is for. As designed, the mask proof can only ever be PARTIAL there. **Fix:** decide the rule (for example, require a QR candidate only when a QR-sized image is present) and give it a selftest cell.
- **m3. Off-viewport masks are not clipped.** FOUND by code at cdp:248 and pngmask:52-61; first noted by the seat in obs (b). A rect outside the viewport makes `shot` refuse. It fails safe, but it can block a shot for no reason. **Fix:** clip to `innerWidth`/`innerHeight`.
- **m4. The browser profiles may hold copies of secrets: UNMEASURED and fenced.** `profile-reg` loaded the page that delivered the secret key. Whether Chrome's cache or storage there keeps the key is UNMEASURED. The launch flags `--password-store=basic --use-mock-keychain` (cdp:94) mean the profile's stored data is not protected by the login keychain (DERIVED from the flags). KMSI was answered No both times (`reg-03`, `proof-03`, `proof-05`). The folder is off the synced drive (Q4). **Action:** remove U3 (both profiles) promptly, with U2, rather than leaving it open-ended. In any rerun, drop `--use-mock-keychain`, or take the profile's removal into the lane's own end.

**Info**
- **i1.** P1 and P2 are page-text evidence. No saved image exists (`shots/` has two `.refused` sidecars), and no independent Entra sign-in-log read was made (fenced). The order KMSI, then code prompt, is UNMEASURED as to why.
- **i2.** The UPN appears unredacted in every look file from `reg-02`/`proof-01` on (seat's obs (a)). It is an identifier, not a credential. The OXPd_2 root is not a git repository (`git rev-parse` rc 128), so it is not committed, but it travels with the drive sync.
- **i3.** The kit's whole-file count `grep -c '^[A-Z_]*='` cannot match names with digits (`..._X130`). That is a kit-wording defect, and the seat explained it (13 → 13 → 14).
- **i4.** `logs/leak-final-records.txt` (`0 hits in 3 files`, 02:40) is named in neither STATUS nor REPORT. Which 3 files it scanned is UNMEASURED. Its result is clean.
- **i5.** `lab2279.env_put` with `replace=True` (always the case for `tap-new`) skips the old-prefix check (line 61). Kept lines are still verified by `back.startswith(kept)`. Harmless here. Note it for the rewrite.
- **i6.** `stop` sends SIGTERM to a recorded pid without checking it is still that Chrome (pid reuse). The seat checked with `ps` after each stop.
- **i7.** Two items stay outstanding, as the kit and UNDO say: the dead `.env` names `OXPD_TEST_USER_TAP` and `OXPD_TEST_USER_TAP_X130`; and U2 (the OATH method plus `OXPD_TEST_USER_TOTP_SEED`), which is only needed if the factor is retired. The lab secret expires Fri 04 Dec 2026 18:13:17.

## Why GO WITH FINDINGS
- The run did what the kit allowed and nothing more:
  - one pass minted, one stale pass deleted, the new pass deleted before the proof;
  - one TOTP registration;
  - a TOTP-only sign-in proven on look-file evidence with no pass alive;
  - no secret found in any file I could read, including by an independent shape scan with a control.
- The mask proof is honestly marked NOT PROVEN, and no image was written.
- The three Majors are latent tool defects that this run did not trigger. They must be fixed, with selftest cells, before the tools are reused.
