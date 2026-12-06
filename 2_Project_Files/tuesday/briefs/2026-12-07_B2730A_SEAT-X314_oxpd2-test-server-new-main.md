From Tuesday (Datasec coordinator seat), Datasec / OXPd_2. **Your STATUS file is the channel and the wrap** (no mail, nothing on the board: Tuesday posts). A question is a last line `STOPPED: NEEDS TUESDAY <one question>`. You never message the product owner. Other seats share this machine: a STATUS, lane or `owner.txt` naming another B-number or seat is not yours; read it as a claim only. Every file, folder and label of yours carries `X314`, `x314` or `b2730a`.

Marks: **MEASURED** = the drafter printed it (sidecar `.measured`; scratch `<d>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s461/d2730a`); **DERIVED** = source text or arithmetic; **RELAYED** = read in a record; **UNMEASURED** = nobody has; **PREDICTED** = expected of your run; **NEVER RUN** = every az line of `vm2729.py` (it ran only against the fake az it writes itself). A FAIL you can trace to this kit's wording or a tool is `STOPPED: NEEDS TUESDAY`, never yours to amend. Drafted 2026-12-07 by a read-only drafter (Opus) for Tuesday s461 (commission B2730, lane A), on the unfinished work of commission B2729's lane A.

# BRIEF B2730A | SEAT-X314: OXPd, THE TEST SERVER MOVED TO THE STAMPED MAIN, ITS SETTINGS AND STORED FILES KEPT

**Outcome.** The test server `oxpd2-mock-vm-server` runs the image built from the main in S2. Its settings (the Entra ids, the device table, the M577's key hash) and its stored files are the same as before, and you prove it without printing a secret. Three Azure writes, each once: the image file uploaded, three image keys changed, one restart. **No new Azure resource, no new key, no setting added, no printer call, no forwarder, no repository write.**

**Why.** The product owner's next sign-in test at the M577 must meet the fixes of seats X309 (the page that says how to sign in), X313 (the "sign in again" page without a circle) and X316 (the addressing version of the server's printer calls). Seat X315 opens the printer path afterwards, and it reads your last line.

## PLACES
- `<project>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2`; `<lane>` = `<project>/.tools/b2730a-x314` (absent at drafting, MEASURED); `<B>` = `<project>/1_Project_Definition/Briefs`.
- STATUS: `<B>/2026-12-07_B2730A_X314_STATUS.md`. Tuesday's answers: `<B>/2026-12-07_B2730A_X314_ANSWER-<n>.md`.
- `<BASE>` = the 40 characters in S2; `<sha12>` = its first 12. `<BASE>` is never typed from memory: copy it from S2.
- **T** = `python3 -I -B '<lane>/gate/vm2729.py'`.

## WHAT THE SERVER RUNS NOW (RELAYED: seat X307's STATUS, 2026-12-06; `T precheck` reads each again)
- Image `datasec-suite-server:89f9a3b54745`, from the blob `suite-images-89f9a3b54745.tar`, sha256 `bfc464d98aaabf0dbb915ad61c1534acb67d2a059b53b4480106d9596e387b2a`, 278070272 bytes.
- `/etc/datasec-suite/compose.json`: 17 environment members. One is `Suite__Devices__0__PanelKeySha256` = `d648997455ecd2bdf9095df6f06274e84acfe6d9f3a75d478fa43810953bc11d`, a SHA-256 and not a secret.
- The store: 3 records (`entra/client-secret`, `oxpd1/admin/m577`, one callback hash). Server code writes a record only for a sign-in session, an agent or device enrolment, a device's renewed token, or a Universal Print registration (DERIVED, every `Put` call in `src` at `bd6f12b1`), so a restart alone leaves the three files as they are.

## WHAT CHANGED SINCE THAT IMAGE (MEASURED by tree compare, `89f9a3b5` to main `bd6f12b1`, 8 files)
`packaging/`, `deploy/`, every file in the repository root, `ci.yml`, `release_guard.py`, every csproj and lock file: equal. `boot.sh` is the one on the server, sha256 `dcaece3cbaf7e7724e095801aa9e1be2da0d03817bc3c27f5b674febff5bae0d`. X309's head `d679bce5` changes none of them and adds no setting. **So the deploy is an image swap and carries nothing else.** Tuesday measures the same again at S2, for what landed later.

## THE TOOLS (sha256 in S8; a difference is a STOP)
| File | From | What |
|---|---|---|
| `vm2729.py` | `<d>/seat-tools/` | the only program that runs `az`; re-cut from X307's `vm2717.py` |
| `stamp2729.json` | `<d>/stamp/` (Tuesday writes it at the stamp) | `<BASE>` and the two page texts; `vm2729.py` takes its image tag, blob name and judges from it |
| `dep2339.py` | `<d>/seat-tools/` | the login; loaded by `vm2729.py`, which checks its sha256 |
| `clone.py`, `heavy.py` | `<project>/.tools/b2717a-x307/gate/` | the clone; the build slot |

The entries `up-img`, `upd`, `restart`, `back` and `restart-back` write; each runs once, and only after the judges in front of it PASSED. `cmp` (X307's settings write) is refused by name.
**Read whole, and nothing more:** this kit; `<project>/CLAUDE.md`; `vm2729.py` lines 1 to 39 (its usage and order); `heavy.py` lines 1 to 40; `stamp2729.json`. Logs by `grep` and `tail`.

## THE WORK
0. **Step 0.** REFUSE AT ONCE first. STATUS's FIRST line is `PROGRESS B2730A-X314: PENDING`, within 5 minutes. `cp -n` this kit to `<B>/2026-12-07_B2730A_X314_BRIEF.md`, `cmp`, sha256. After each step the LAST line is a `WORKING:` line whose clock comes from `date` in the same command.
1. **PRIOR WORK.** `/usr/bin/grep -c -i -F` of `X314` and of `<sha12>` over `<project>/5_Project_History/history.md`, `<project>/BACKLOG.md` and `<project>/1_Project_Definition/CLARIFICATIONS.md` (control `OXPd`, at least 1 each). Read every hit. A record that the test server already runs `<sha12>` is a STOP; a record that only names the landing is not.
2. **THE TOOLS.** `umask 077`; `mkdir` `<lane>` with `gate logs out tmp dotnet-home _quarantine/locks`. `cp -n` the five files of THE TOOLS into `<lane>/gate/`, one per call; sha256 against S8, 5 of 5. Write `<lane>/beside.txt`: the panes S4 allows beside you, one name a line (an empty file when there are none). Then, with `TMPDIR='<lane>/tmp'`: `T --selftest`, last line `SELFTEST: 317 of 317 PASS`; `T list`, last line as in S8.
3. **THE IMAGE (this Mac; no az).**
   - `python3 -I '<lane>/gate/clone.py' '<lane>/clone' draft`. Then `git -C '<lane>/clone' merge-base --is-ancestor <BASE> origin/main` (rc 0, else STOP) and `git -C '<lane>/clone' switch --detach <BASE>`. `rev-parse HEAD` equals `<BASE>`; `status --porcelain` is empty. **A main that moved past `<BASE>` is not a STOP: you deploy `<BASE>`.** Name the newer sha in STATUS.
   - Publish, as `ci.yml:79` does: `CI=true python3 -I '<lane>/gate/heavy.py' '<lane>' 'B2730A seat X314' x-publish '<lane>/clone' -- dotnet publish src/Datasec.Suite.Server -c Release -r linux-x64 --self-contained false -o out/linux -p:NuGetAudit=false`, rc 0.
   - `python3 -I '<lane>/clone/build/release_guard.py' '<lane>/clone/out/linux'`: rc 0, its last line begins `GUARD: clean` (PREDICTED 48 files, X307's count).
   - `docker info` (rc 1: `open -a Docker` once, then wait for it). `docker build --platform linux/amd64 -f '<lane>/clone/packaging/linux/Dockerfile' -t 'datasec-suite-server:<sha12>' '<lane>/clone'`.
   - `docker save --platform linux/amd64 -o '<lane>/out/suite-images-<sha12>.tar' datasec-suite-server:<sha12> datasec-suite-postgres:16-ce8115080264`. Its sha256 and bytes into STATUS.
   - `git -C '<lane>/clone' show HEAD:packaging/linux/boot.sh > '<lane>/out/boot.sh'`.
   - `ipconfig getifaddr en0` gives `<mac>`. `T prep '<lane>' <BASE> <mac>`, last line begins `PREP: OK`. `T plan <BASE> <mac>`, last line `PLAN: 48 az commands (3 writes), nothing sent; NEVER RUN ON AZURE`.
4. **BEFORE (Azure reads).** `T ids '<lane>'`, `T gate '<lane>'` (`GATE: OPEN`), `T login '<lane>'`. Every az call from here is `T run agent '<lane>' <label> <entry>`, in this order, label then entry: `acct-1 account-show` (`IDENTITY: PASS`); `outside outside` (`BOUNDARY: REFUSED AS REQUIRED`); `vm-iv-1 vm-iv`; `blob-1 blob-list`; `hyco-1 hyco-show`; `jf-1 jf`; `jz-1 jz`; `js-1 js`; `jp-1 jp`. Then the two judges:
   - `T pagecheck '<lane>' jp-1`: `PAGES-BEFORE: PASS`. Both new texts are absent on the old image, so the check after the deploy can fail.
   - `T precheck '<lane>' jf-1 blob-1 js-1`: `PRECHECK: PASS`.

   A FAIL of either: log out (Step 7), then STOP. Nothing was written.
5. **THE THREE WRITES.**
   - `up-img up-img`; `blob-2 blob-list`; `T blobcheck '<lane>' blob-2`: `BLOB: PASS`.
   - `upd upd`; `T updcheck '<lane>' upd`: `UPD: PASS`.
   - `restart restart`. Then `j1-1 j1` and `T bootcheck '<lane>' j1-1`. `BOOT: NOT YET` (exit 2) is not a FAIL: read again as `j1-2`, `j1-3` and on, 180 s apart (ONE background `sleep 180; date` per wait), at most 8 reads. X307's boot read DONE at its second read, about 4 minutes after the restart (RELAYED).

   A FAIL before the restart: log out, then STOP. The server still runs the old image; never restart it yourself.
6. **AFTER (Azure reads).**

| Reads | Judge | Must be |
|---|---|---|
| `j5-1 j5`, `jh-1 jh`, `jz-2 jz` | `T svccheck '<lane>' j5-1 jh-1 jz-2` | `SERVICES: PASS`: the running container's image is `datasec-suite-server:<sha12>`, health `ok`, the Relay bridge started after its configuration |
| `hyco-2 hyco-show` | `T listencheck '<lane>' hyco-2` | `LISTENER: PASS` (exit 2 is not yet: again after 180 s, twice at most) |
| `jf-2 jf` | `T keepcheck '<lane>' jf-2` | `KEEP: PASS`: `compose.json` byte-equal to the file before any write, so the Entra ids and the device table are unchanged; the M577's key hash there; the rest of the boot settings and the secret list unchanged |
| `js-2 js` | `T storecheck '<lane>' js-1 js-2` | `STORE: PASS`: the same 3 names and the same bytes, by one digest; no content printed |
| `jp-2 jp` | `T pagecheck '<lane>' jp-2` | `PAGES: PASS` (THE PAGES, below) |

   Every judge's lines go whole into STATUS. Then `T result '<lane>'`, last line begins `RESULT: server datasec-suite-server:<sha12>`.
7. **CLOSE.** `logout logout`; `acct-after acct-after` (`LOGGED-OUT: PASS`). `/usr/bin/pgrep -fl 'Caskroom/azure-cli'` prints nothing. `<lane>/UNDO.md` and `<lane>/BOARD.md` into STATUS.
8. **CONTEXT BAND.** At about 70% start no new step. At about 75%, at a safe boundary (no write in flight, every judge of the last write read, logged out), write `<B>/2026-12-07_B2730A_X314_HANDOVER.md` (done / in hand / next / the writes made).
9. **STATUS sections:** Step 0 | Q AS STAMPED | PRIOR WORK | THE TOOLS | THE IMAGE | LOGIN AND BOUNDARY | BEFORE | UPLOAD | UPD | BOOT | SERVICES | SETTINGS KEPT | STORE KEPT | PAGES | THE WAY BACK | LOGOUT | RESOURCES AND COST | BOARD LINES | DEVIATIONS | NOT RUN | FOR RECORDS | FOR TUESDAY. **LAST LINE on finish is EXACTLY one of** (seat X315 looks for the first one's opening words and for `<sha12>` in it):
   - `READY B2730A-X314: server datasec-suite-server:<sha12> | settings kept | health ok | listener 1 | store 3 kept | start page new | sign-in-again page new | signin 302 to login.microsoftonline.com | 3 writes A$<n> new`
   - `STOPPED: NEEDS TUESDAY <one question>` | `BLOCKED: <reason>` | `HANDOVER B2730A-X314: next <step> | done <steps>`

## THE PAGES: HOW THEY ARE FETCHED
The read `jp` runs on the server itself, by the server's own name, over HTTPS checked against the test root. It prints the status, the type, the size and whether the text is there; never a body, and never the query of a sign-in address.

| Page | Request | Must be | Headers sent, and their source |
|---|---|---|---|
| How to sign in (X309) | `GET /panel/entry` | `200`, S2's `start_text` | `Host` only |
| Sign in again (X313) | `GET /panel/apps`, no session | `403`, S2's `again_text` | `Host` only |
| The printer's own sign-in | `GET /oxpd1/signin` | `302` to the tenant's Microsoft address | `Host` and `OXPd.AuthenticationContextId` with a made-up value. The header is HP's: authentication service specification, Step 3, as the server's README relays it (`src/Datasec.Suite.Server/README.md:173`-`:174` at `bd6f12b1`) |

curl's own `User-Agent` and `Accept` are taken out, because the M577's values are UNMEASURED. **Copy into STATUS unchanged, what this does not show:** the button's `POST` with the printer's key, the cookie, the printer's browser drawing the page, and any call from the server to the printer (seat X316's fix). Seat X315's dry run covers the `POST`. The calls to the printer stay UNMEASURED until the visit.

## THE WAY BACK
**To:** image `datasec-suite-server:89f9a3b54745`. Its blob stays in storage (`precheck` and `blobcheck` both look), and `upd` backs up the old `boot.env` on the server first.
**You run it yourself, once, only when the new image does not serve:**
- `BOOT: FAILED`; or no `BOOT: DONE` after 8 reads; or
- `SERVICES: FAIL` twice: after the first, wait 180 s, read `j5-2 j5`, `jh-2 jh`, `jz-3 jz` and judge again.

**How:** `back back` (its answer holds the line `BACK-OK`); `restart-back restart-back`; wait 240 s; `jf-b jf`, `j5-b j5`, `jh-b jh`; `T backcheck '<lane>' jf-b j5-b jh-b`, `BACK: PASS`. On a FAIL read all three again after 180 s with new labels, twice at most. Then Step 7, and the last line `STOPPED: NEEDS TUESDAY way back run, <the BACK line>, because <the failing judge's line>`.
**Any other FAIL after the restart** (`KEEP`, `STORE`, `PAGES`, `LISTENER`): the server is up, and going back would not restore a setting or a stored file. Make no write. Finish the other reads. **Stay logged in**, because the tool allows one login in a lane, and make `STOPPED: NEEDS TUESDAY <the FAIL line>` the last line. Look for an ANSWER every 5 minutes (ONE background `sleep 300; date` per wait) for 30 minutes; it may order the way back for `KEEP`, `STORE` or `PAGES`. Then, or with no ANSWER, log out (Step 7) and write the same last line again.
**The tool's own limits:** it refuses `back` when none of the boot, `SERVICES`, `KEEP`, `STORE` or `PAGES` judges FAILED, and, with no boot judged, for the first 20 minutes after the restart. A `restart` whose az call ended with an error also keeps `back` shut: log out, then STOP.

## CHAIN INPUTS
Step 2: the five files (`stamp2729.json` from Tuesday at the stamp; the others present, MEASURED). 3: `clone.py`, `heavy.py` (2), GitHub, docker, the image `datasec-suite-postgres:16-ce8115080264` on this Mac (RELAYED X307). 4: `inputs.json` (3, `prep`), `beside.txt` (2), the agent login, which only T opens. 5: the PASSes of 4, the tarball (3). 6: the restart (5), `js-1` and `jf-1` (4). THE WAY BACK: the backup (5, `upd`). No step needs a file a later step makes.

## PARTITION AND COST
**Yours:** `<lane>/**`; `<B>/2026-12-07_B2730A_X314_*` except the ANSWERs; the writes above, through T. **Not yours:** the M577 and its address; azbridge on this Mac; every repository ref; any other lane (you copy two files from X307's). Seats X307, X308 and X315 never run beside you (T refuses); a code seat that S4 names may. **Cost:** one blob of about 0.28 GB, about A$0.01 a month (ESTIMATE, X307's line); the environment is at about A$116.30 of its A$120 ceiling (RELAYED X307).

## STANDING LINES AND HOLDS
PRIOR-WORK CHECK (a READY without `## PRIOR WORK` is returned). No message to any human, no board, no mail, no Jira. Never skip a failure; never repeat a write. **Never delete:** move to `<lane>/_quarantine/`. No `cd`; absolute single-quoted paths; one plain command per call; counts by `/usr/bin/grep -i` with a positive control; every clock by `date` in the command that writes it. **No az outside T**; an authorization error is the boundary working: report it, never work around it. Never open, print, copy or list a file under `<project>/4_Credentials/` or `<project>/3_Access_Keys/`. The test environment only (resource group `oxpd2-dev-rg`): not production, no customer, no other tenant, nothing HP-facing. No commit, no push. **No history.md entry, even at wrap: STATUS only.** STATUS and a HANDOVER are built and encoded whole, written to a temp file beside the target, then `os.replace`d. No person's name in any file of yours.

## REFUSE AT ONCE (before `<lane>` exists; last line `STOPPED: NEEDS TUESDAY <which>`)
Refuse when ANY of these is true. On a correctly stamped kit none is.
- `/usr/bin/grep -c -E '_''_''_''_'` over this kit prints a number other than 0, or its last line does not begin `READ-WHOLE-BY-TUESDAY: DONE`.
- A sha256 of THE TOOLS is not the one in S8, or `"base"` in `stamp2729.json` is not S2's sha.
- `<lane>` or a STATUS of yours exists and no HANDOVER of yours names it.
- An az or an azbridge process runs (`/usr/bin/pgrep -fl 'Caskroom/azure-cli'` or `/usr/bin/pgrep -fl azbridge` prints a line; control `/usr/bin/pgrep -fl zsh` rc 0).
- `tmux list-panes -a -F '#{pane_id} #{@cockpit_name}'` shows a pane whose name holds `OXPd2` that is neither yours nor allowed by S4.
- The time is past S6's latest start.

## Questions with defaults
- **Q-1 (STOP-class: S3 must answer it): the seat runs the way back itself** when the new image does not boot or does not serve (default), so the test server is not left down. Every other FAIL stops and asks. Alternative: every FAIL stops and asks; the server may then stay down until Tuesday answers.
- **Q-2: no separate review gate** (default, as for X307). Tuesday reads STATUS and every judge line.

## Stamp
- (S1) STAMP (`STAMPED <time> AEDT <date> by <seat>`; what Tuesday read whole; grant rows re-printed): STAMPED 09:02 AEDT 2026-12-07 by Tuesday s462. Read whole by s462: this kit and its drafter report. Grant: EXPIRING-GRANTS row 'OXPd EMULATED CLIENT ENVIRONMENT', the product owner's words on the live board 2026-12-03 15:59:23: "you have the authority to spin up any resource necessary for OXPd development and testing in an emulated client environment"; re-ask 2027-01-15. It covers this test server; not production, not a customer, not another tenant, nothing HP-facing. This kit creates no new resource.
- (S2) BASE (the sha40; the landed pull requests of X309, X313 and X316 by number; the last lines of `stamp_x314.py` `boot`, `packaging`, `inputs`, `x316`, `write`; `start_text`; `again_text`): BASE `c3f26116536ebd5d8694cb851a4b4812f2336fe1`, main after pull requests 219 (X309), 220 (X313) and 221 (X316). stamp_x314.py last lines: `BOOT: PASS boot.sh at c3f26116536e sha256 dcaece3cbaf7e7724e095801aa9e1be2da0d03817bc3c27f5b674febff5bae0d`; `PACKAGING: PASS tree ['b4193defc4df9092b85f197086d81a49d380c75c'] at c3f26116536e (deployed b4193defc4df9092b85f197086d81a49d380c75c)`; `INPUTS: 0 changed, 0 setting lines`; `X316: PASS at c3f26116536e`; `STAMP: PASS /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s461/d2730a/stamp/stamp2729.json sha256 2f37c008383fac778a8e9efd28e13ba3bc8a07587f3fc07db73ebc1891a580a0`. start_text: `Sign-in does not start on this page`. again_text: `You need to sign in to use the apps.`
- (S3) Q-ANSWERS (Q-1 in words; Q-2): Q-1: YES, you run the way back yourself, once, in the two cases THE WAY BACK names (the new image does not boot, or does not serve); every other FAIL stops and asks. Q-2: default, no separate review gate; Tuesday reads STATUS and every judge line.
- (S4) PANES (live OXPd2 panes allowed beside, by name, or none; no az, no azbridge): none allowed beside you: no pane named OXPd2 was open at the stamp, and no az and no azbridge process ran (control: pgrep zsh printed 7 lines). beside.txt is an empty file.
- (S5) MODEL (`claude-opus-5-5`, `models_latest.json` line 17; `<project>/CLAUDE.md:7`; level opus): `claude-opus-5-5`, models_latest.json line 17; `<project>/CLAUDE.md:7`; level opus.
- (S6) LATEST START AND HARD STOP (absolute; at least 75 minutes apart; logged out first): latest start 11:30 AEDT, HARD STOP 13:00 AEDT, both 2026-12-07; logged out first.
- (S7) THE HOUR the product owner named, if any (X314 READY at least 45 minutes before it): no hour named yet. If one is named, Tuesday writes it in an ANSWER.
- (S8) TOOLS-SHA (the five files; `--selftest` and `list` last lines with the real `stamp2729.json` beside the tool): `vm2729.py` 32feab07ed88123bbc91f7fc904f9d44aa6d2ca96f56dc8495048b1fdba52dac; `stamp2729.json` 2f37c008383fac778a8e9efd28e13ba3bc8a07587f3fc07db73ebc1891a580a0; `dep2339.py` d6b09c23fa1fef67ad180ae355ef1367a418074d0c78b4326b1e28a4a5ad4c40; `clone.py` 6dc8394528ea9f94f14a3fe15e738f7ae3e7c6d46b196d07b902750a3b688f62; `heavy.py` df9add82469efad09634dafcb6ae4c57f72999e909fce03799d3c2b121249c28. With this stamp2729.json beside the tool: `SELFTEST: 317 of 317 PASS`; `LIST: 39 entries, 5 write entries (up-img, upd, restart, back, restart-back), 1 probe, 19 refused entries, 0 entries off their form, 7 of 7 read scripts on their pins, 2 of 2 write templates on their pins`

**Launch (Tuesday), after the Stamp:** `bash /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/launch_when_cool.sh Datasec/OXPd2-X314 "CLAUDE_CONFIG_DIR=/Volumes/Datasec_DEV/TUESDAY/4_Credentials/.claude BRIEF_SEAT_LEVEL=opus bash '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/brief_seat.sh' '/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2' '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-07_B2730A_SEAT-X314_oxpd2-test-server-new-main.md'"`

READ-WHOLE-BY-TUESDAY: DONE by Tuesday s462, 09:02 AEDT 2026-12-07
