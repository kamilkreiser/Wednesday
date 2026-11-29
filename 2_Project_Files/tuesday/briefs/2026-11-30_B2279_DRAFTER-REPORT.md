STARTABLE: YES (once Stamp S4 answers Q1 and Q5 in words; the browser driver is NEVER RUN against a browser, see Q1)

# B2279 DRAFTER REPORT: kit for SEAT-X130 (OXPd lab, the test user's software OATH registered and proven)

Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-11-30_B2279_SEAT-X130_oxpd-test-user-oath.md` (40823 bytes, 0 non-ASCII characters). Sidecar: the same path plus `.measured` (86 claims, 86 measured; `stamp_check.py <kit>` exit 0). Seat tools (frozen, the seat copies them): `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s344/d2279/seat-tools/`. Drafter's logs: `.../s344/d2279/logs/`. Drafted from 02:03:27 AEDT, Mon 30 Nov 2026 (each clock printed by `date`).

## BLUF
- The kit drives a cockpit seat (`Datasec/OXPd2-X130`, Opus, G1 review) through these steps: the lab app's token, checked against the tenant and app ids. Then ONE new 60-minute one-time Temporary Access Pass, stored only as `OXPD_TEST_USER_TAP_X130`. Then registration in headless Google Chrome 157 at the security-info page by "a different authenticator app". The secret key is read in the page into `OXPD_TEST_USER_TOTP_SEED`, and the code comes from B2166's `totp.py`. Then the pass is deleted, then a fresh-profile sign-in with password and TOTP, which is the proof. The masked screenshots are checked by pixel in memory before they are saved and again from the saved file. A leak scan of every lane file follows. REPORT and UNDO list ids only.
- **Browser tooling found:** Google Chrome `/Applications/Google Chrome.app/Contents/MacOS/Google Chrome`, `Google Chrome 157.0.8103.39`. Node `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tools/node-v24.22.2-darwin-arm64/bin/node`, `v24.22.2`, with built-in `WebSocket` and `fetch`. Playwright's browser cache is at `~/Library/Caches/ms-playwright/` (chromium-1208/1234/1243, chromium_headless_shell-1234/1243, ffmpeg-1011). **No Playwright or Selenium library is installed for general use**: Python `find_spec` returns None for both, and the global npm root holds `npm` only. `playwright-core` 1.62.1 exists only inside other projects' clones under `fleet/state/` and is not used. So **nothing is installed**. The kit's driver is the drafter's own `cdp2279.mjs`: the DevTools protocol over Node's built-in WebSocket, no package.
- The commission's STOP-CLASS install question does not arise, because an installed browser exists. Instead Q1 asks Tuesday to accept a driver that has never run against a browser.

## Facts re-measured (instrument; control)
| Fact | Instrument | Result | Control |
|---|---|---|---|
| Card ruling | `decision_queue.sh show datasec-oxpd-test-user-second-factor-1127` into `d2279/card.txt` (the id counted 1 in the file) | option a "Agents do it via our own admin app"; detail and default as the commission quotes; `choice='a' ruled_ts=2026-11-27T18:11:06.518212+11:00` | the id filter counted 1 |
| `.env` names | `/usr/bin/grep -c '^NAME='` per name (`logs/env-names.txt`) | APP_ID, TENANT_ID, SECRET, TAP (B2166's), UPN, PASSWORD each 1; TOTP_SEED 0; TAP_X130 0 | whole-file `^[A-Z_]*=` 13; B2166's name `OXPD_TEST_USER_TAP` 1 |
| `.env` ignored and private | `git check-ignore -v`; `ls -l` | `.gitignore:3:4_Credentials/`; `-rw-------@` | n/a |
| B2166 lab app, secret expiry, policy | `cat -n` of `d2166/REPORT.md` and `UNDO.md` | tenant ec01829b (line 5); appId d3536a51 (10); secret expires Fri 04 Dec 2026 18:13:17 AEDT (14); old TAP c190de05 expired Sat 28 Nov 02:13:53 (15); software OATH and TAP enabled for all users, TAP min 60 / max 480 (28, 30); methods list 403 by design (40) | RELAYED, not re-checked against Graph (fence) |
| `totp.py` | `shasum -a 256`; `totp.py selftest` | `d67429c5...6dfd`; `RFC6238 SHA1 vectors: PASS` | the driver refuses any other sha |
| Seat tools | four selftests on empty scratch folders (`logs/selftest-*.txt`, `logs/control-leak.txt`) | lab 3 of 3 cells, controls 3 of 3; cdp 9 of 9 cells, controls 3 of 3; pngmask PASS, controls 2 of 2; leak `CONTROL FIRED` | each control is a planted fault that must fail |
| Model | `grep -n` models_latest.json; `awk 'NR==7'` OXPd CLAUDE.md; `awk` rows 93 and 108 of model-routing.md | `claude-opus-5-5` line 17; "every agent on this project runs on the newest Opus"; C3 row 93, G1 row 108 | n/a |
| Lane, profiles, STATUS absent | `ls -d`; `ls Briefs/` then `grep -c -i B2279` | absent; 0 | `.tools/` lists other b-folders |
| Seat name X130 free | `grep -l -E` with a non-alphanumeric boundary around X130, over the 11-29 and 11-30 SEAT kits | 0 files | the same pattern for X128 found 2 files |
| Panes | `tmux list-panes -a` on the default server | 3 panes: `tuesday` and two unnamed; none OXPd | `tuesday` matched (this may not be the cockpit's server: Stamp S3 re-reads) |
| Newest browser kit | `grep -l -i` playwright/headless/chromium over SEAT kits, `ls -t` | B2256 (N192) is the newest that runs Playwright (12 hits); B2261 is newer but has 0 Playwright hits | counts per file printed |

## D-decisions (the drafter's, each a Q at the stamp)
- D1 (Q1): no library. A purpose-built DevTools-protocol driver with one action per call, so an agent seat can `look` at Microsoft's changing pages and then act. A scripted end-to-end flow would assume selectors nobody has measured.
- D2: secrets never cross a command line or the transcript. `type-env` reads the value by NAME. `type-totp` runs `totp.py code` as a child process and types its output unseen. `seed-store` reads the key in the page and writes `.env` by temp file and `os.replace`. `look` redacts key-shaped text, deliberately over-redacting, which the selftest shows.
- D3: B2166's `labadmin.py` and `totp.py store` are not used, because both open `.env` for writing in place (DRAFTER_RULES MEASURED LITERALS item 6). `lab2279.py` and `cdp2279.mjs` build the whole new content, write a temp file and `os.replace` it, encode only the added bytes, and check the kept prefix.
- D4 (Q3): the pass is deleted BEFORE the proof sign-in. This reverses the commission's literal order, so that the proof cannot have used a pass.
- D5 (Q4): profiles live in `/private/tmp/b2279-x130/`, off the synced drive, because they hold the test user's session cookies.
- D6: the screenshot mask is applied in the page before capture. The PNG bytes are checked in memory by `pngmask2279.py` and written only on PASS. The saved file is re-checked, with a real-file control that must FAIL.
- D7: `leak2279.py scan` is added (the seat runs it; it reads `.env` values in-process and prints counts only).

## Q-questions for Tuesday (defaults)
- **Q1 STOP-CLASS (browser tooling).** Default a: installed Chrome 157, `--headless=new`, with the drafter's `cdp2279.mjs` over Node 24; no install. The driver is NEVER RUN against a browser. Alternative b: the same driver on Playwright's cached `chrome-headless-shell` 1243. Alternative c: a project-local library install under the lane (a download: the commission's STOP-CLASS case; a re-draft).
- Q2 (B2166's expired pass, if still listed). Default: deleted before the new one. This is B2166 UNDO row 1.
- Q3 (order). Default: delete the pass, then run the proof.
- Q4 (profiles). Default: `/private/tmp/b2279-x130/`, left in place, named in UNDO.
- **Q5 STOP-CLASS (a sign-in that asks no second factor).** Default: NOT PROVEN, and STOP. Nothing is changed to force a prompt.
- Q6 (pass). Default: 60 min, one-time, at most 3 mints.
- Q7 (debug port). Default: Chrome's own choice of port on 127.0.0.1 (port 0); no block assigned.
- Q8 (review, level, windows, names). Default: G1, Opus, DONE at Step 0 + 90, hard stop at + 120, pane `Datasec/OXPd2-X130`.

## Chain inputs (DRAFTER_RULES MEASURED LITERALS item 4)
| Step | Inputs | Produced by |
|---|---|---|
| 0 | four seat tools, `totp.py`, Chrome, Node | BASE (hashed and versioned at drafting) |
| 1 | `lab2279.py`; the three `OXPD_LAB_ADMIN_*` names | Step 0 copy; BASE (counts 1) |
| 2 | Step 1 PASS | Step 1 |
| 3 | the pass id and `OXPD_TEST_USER_TAP_X130`; `OXPD_TEST_USER_UPN` | Step 2; BASE |
| 4 | the pass id; Step 3's success view | Steps 2 and 3 |
| 5 | `OXPD_TEST_USER_TOTP_SEED`; `OXPD_TEST_USER_PASSWORD`; `rows 0` | Step 3; BASE; Step 4 |
| 6 | saved shots and sidecars; lane files; STATUS | Steps 3 and 5; Steps 0 to 5 |
| 7 | logs of Steps 1 to 6 | Steps 1 to 6 |

## UNMEASURED (named in the kit)
- Whether Microsoft's sign-in serves headless Chrome without an extra challenge.
- Whether Chrome 157 accepts Node's WebSocket without `--remote-allow-origins`.
- Every page label and element id.
- How the key is displayed: grouped or not, and its length (the driver accepts 16, 32 or 64 base32 characters and refuses anything else).
- Whether Entra still lists the expired pass, and whether it allows two passes.
- Whether the tenant asks for a second factor at password sign-in. Security defaults and conditional access were never read: `Policy.Read.All` is not granted.
- The policy tool's type:id print format.
- The OATH method id (the lab app gets 403 on the methods list).

## NEVER RUN (STOP-severity, for Stamp S8)
- Every `lab2279.py` Graph command: `whoami`, `policy`, `taps`, `tap-new`, `tap-del`.
- Every `cdp2279.mjs` command except `selftest`.
- `leak2279.py scan`.
- `pngmask2279.py check` on a real Chrome PNG. It ran only on synthetic PNGs, which used every filter type, RGB and RGBA.

## Outside-the-fences disclosure
- I ran `'/Applications/Google Chrome.app/Contents/MacOS/Google Chrome' --version` twice. This executes the browser binary, but it opens no page, profile or network. I count it as tool versioning, not a browser run; Tuesday may judge otherwise.
- `lab2279.py` was written with the Write tool directly into the scratch folder, not by temp file and `os.replace`. Every other file of mine, including the three outputs and the later tool versions, went through a temp file and `os.replace`. The sidecar was first created by `stamp_check.py --init` (the tool's own write), then rewritten by `os.replace`.
- Scratch outside the named folder: drafts in my session scratchpad. Test folders under `d2279/test/` hold synthetic env files and PNGs, plus one planted file with a public sample base32 string. No real secret is in any of them.
- I read: `tmux list-panes` (default server); `npm root -g`; `ls` of `OXPd_2/.tools/` (top level only) and of `OXPd_2/1_Project_Definition/Briefs/`; `ls -d` of `OXPd_2/2_Project_Files`; and the `package.json` version lines of three `playwright-core` copies inside other projects' clones under Tuesday's `fleet/state/`. That last read is a sibling-project tree read, version lines only.
- No Graph call, no az, no sign-in, no `.env` value read, no write in the OXPd project, no mail, cards or board posts, no delete.
