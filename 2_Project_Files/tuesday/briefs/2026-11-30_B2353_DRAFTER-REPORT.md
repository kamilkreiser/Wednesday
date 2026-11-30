STARTABLE: YES (once the seven Stamp slots are filled; `stamp_check.py` on the kit exits 0: 65 claims, 65 measured)

# B2353 DRAFTER REPORT: kit SEAT-C114, the read-only measurement of the Composer demo for the deploy card

## BLUF
- Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-11-30_B2353_SEAT-C114_composer-demo-measurement.md` (98 lines, sha256 `c10d51d59f4e0339d4f674137b3c16393e960cab3bcee5eb2fe6e1f4aeeb7e6e` at 20:35:22 AEDT; 8 lines carry four underscores, 7 slots + the READ-WHOLE line), sidecar `.measured` (65 lines).
- Four prepared inputs in `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s351/d2353/proto/`: `c114_step1.sh` (VM read: what runs), `c114_step2.sh` (VM read: the rehearsed query x3 + one added SELECT), `c114_card.py` (local decode + checks + CARD-DATA), `c114_running.cjs` (local browser: the app's running-release answer). sha256 of each is in the kit; the seat copies and `cmp`s them.
- **The access shape is NOT ssh.** The commission asked for "host alias, key by NAME only, the ssh options" from the newest stamped demo DEPLOY kit. That kit (B1608, SEAT-D64) and its STATUS read the demo ONLY through `az vm run-command invoke` (B1608 STATUS line 90; B1612 kit line 26: "the deploy seat read the demo only through `az vm run-command` and a browser (no ssh)"). Its only ssh was a temporary key plus a temporary NSG rule for the deploy itself, both writes. So no host alias or ssh key exists to copy for a read; the kit copies the read channel (B1039 kit line 39 form) and reads "one ssh session per step" as **one run-command per step, two in all.** No key is named because none is used.
- **Model: Opus, row C6 line 96, not the commission's Sonnet default.** No row of `model-routing.md` names a read of a hosted system (`grep -i -c hosted` prints 0). The nearest is C6 (Deploy, demo), which Tuesday stamped for the last read-only demo seat (B1039 D-5, row C6 line 96). The output check is tier G1 (line 108) because it feeds a deploy card. If Tuesday prefers Sonnet, change slot 4 and the launch line's `BRIEF_SEAT_LEVEL`.
- Two of the proposal's UNMEASURED items are now answered from source. (1) `GET /api/content-releases/running` needs a sign-in (`authz.ts:119`: content_manager, platform_admin, consultant; the contract lists 401), and it returns the label with 16 hex, not the full hash. (2) `pc.tenant.synthetic` is `boolean NOT NULL DEFAULT false` (`0013...sql:17`).

## Facts re-measured (instrument, clock 2026-11-30 AEDT)
| fact | value | instrument |
|---|---|---|
| main head | `58ccf1343afd7550cbf320c4c02862276575c6bd` | `gh api -X GET git/ref/heads/main` 20:23:00 |
| release-demo CONTENT_HASH main / b4681297 | `5db37614...2c1d` / `05070f1d...3047` | raw `contents` GET |
| release-draft CONTENT_HASH main / b4681297 | `5679855b...f104` / `62cf4932...97b6` | raw `contents` GET |
| tree blobs main / b4681297; migrations; differing migration paths | 993 / 974; 27 / 27; 0 | `git/trees?recursive=1` (truncated False) + python |
| DEPLOY.md at main | 764 lines, sha256 `c5169c14...a26`, equal to B1608 `archive.txt` line 12 (at b4681297) | `gh api` raw + `shasum`; `awk NR==12` + `grep -c` 1 |
| DEPLOY.md records the running tree's commit? | no; names `/opt/hpsm/composer` only (lines 24 to 29) | `awk` + `grep -c` |
| demo build by the records | B1608 `DEPLOYED: ... @ b4681297d974...` is the newest of 8 STATUS files ending `DEPLOYED:` of 356 | loop over last lines; B986 also prints (control) |
| archive on VM | `composer-b468129.tar.gz` sha256 `a572bfcc...8d3e` | B1608 `manifest_after.txt` line 2 (RELAYED) |
| demo counts 2026-11-16 | engagement 20, policy_version 20, 7 content releases | B1608 `vm-state_before.txt` lines 14 and 16, `awk` count of the releases block 7 (RELAYED) |
| rehearsal record sha256 | `f2bc4fc4207ae8a6c4ff8cb36bcd35bd69605dd3d90ab06e59845f3f62dbea8a` (the commission's prefix `f2bc4fc4`: equal) | `shasum -a 256` |
| rehearsed script | `.tools/b2334a/scripts/sql_measure.sh` sha256 `d9e670b4...dc0f3` | `shasum` |
| live Composer panes | 0 | `tmux list-panes -a -F '#{@cockpit_name}' \| grep -i -c composer` |
| playwright module B1608 used | present, version `1.66.0-alpha-2026-11-18` | `ls -d`, `grep -m1 version` |

## Chain: every step's inputs exist before it
| step | inputs | produced by |
|---|---|---|
| 0 | kit + slots; the four proto files; `gh` config | Tuesday's stamp; the drafter (BASE) |
| 1 D1 | project `.azure`; B1608 `identity_and_nsg_before.txt` line 2 | BASE |
| 1 read A | `c114_running.cjs`, project `.env`, playwright path | Step 0 copy; BASE |
| 1 read B | `c114_step1.sh` | Step 0 copy |
| 1 agreement | read A output, `step1_vm.json` | Step 1 reads |
| 2 | `H` (from Step 1), `M` (slot 3 and the Step 0 pin), `c114_step2.sh` | Steps 0 and 1 |
| 2 card | `step2_vm.json`, `c114_card.py`, `H` | Step 2 invoke; Step 0 copy |
| 3 | all of the above | |

## What was run (and what was not)
- RAN: `sh -n` on both VM scripts (ok); `node --check` on the `.cjs` (ok). I also ran `c114_step2.sh` locally with its `docker exec ... psql` line replaced by `cat` of outputs built from the rehearsal's `sql/new-oldhash.txt` and `sql/new-zeros.txt`, and with `base64 -w` changed to `-b` (BSD). It printed 1369 bytes, and `c114_card.py` then printed `CARD: OK rows 3 engagements 3 of 126 ...`. **Five STOP controls FIRED, each with rc 3 and no file written:** the capture cut to its last 900 bytes; the trailer sha256 changed; an email planted in an engagement name; the zeros control at 5 rows; the main control at 2 rows.
- NEVER RUN (the kit says so): the added fifth SELECT on a real Postgres, the `SHOW` lines and `PGOPTIONS`, `c114_step1.sh` as a whole, and `c114_running.cjs` against any site. A failure the seat can trace to their wording is a `STOPPED: NEEDS TUESDAY`.
- The proposal's third count ("no version on the running hash") is not in the rehearsed SQL, which has "content releases registered" instead. The kit keeps the rehearsed SQL verbatim, and the card program computes total minus pinned.

## D-decisions (in the kit; slot 7 accepts or changes D-1 and D-2)
- D-1: two `az vm run-command` reads. This has a side effect: an activity-log POST row and the run-command agent's files on the VM (B1608 STATUS line 153). Default: accepted, as for B986, B1039 and B1608.
- D-2: read A signs in as the consultant through the demo's sign-in page (the GET needs a role), with B1608's guard. The alternative is three VM-side reads only.
- D-3: the card shows the highest version on the running release, and the highest on any release beside it.
- D-4: no backup, no dump, no row text beyond names, ids, version numbers, state and labels.

## Q for Tuesday (each with its default)
- Q1: Does the 2026-11-30 ruling's "measured first" (card `datasec-composer-stop-waiting-review-round-1130`, option a) cover two read-only run-commands and one signed-in browser GET on the demo? Default: yes, Tuesday says so in slot 2.
- Q2: Opus (C6 line 96) or Sonnet for this seat? Default: Opus, as Tuesday stamped B1039.
- Q3: Name the other two October read-only engagements in the card, not only the two C-09 examples? `CLARIFICATIONS.md:793` names Bellwarra `becf5f6b` and GUIDE v1.4 SHOTS `62c8d3bc`. Default: no; the card lists every row anyway, and STATUS names only the C-09 pair as commissioned.
- Q4: The output limit of an Azure run-command answer is UNMEASURED here. Azure may cut a long answer from the front. The kit guards with a head marker and a gzip+base64 block checked against the VM's own bytes and sha256 trailer, and a cut capture is a STOP, never a third invoke on the seat's own. Default: keep.

## UNMEASURED
- What the demo runs today (the records say `05070f1d` on build `b4681297`, last measured 2026-11-16). The api container's `PC_CONTENT_RELEASE_DIR` / `PC_SYNTHETIC_RELEASE_ENABLED` values: the B1608 log shows only that both keys are set. The `/repo` path inside the api container: derived from the Dockerfile, not read live. The run-command output limit. Whether `az` still authenticates under the project `.azure`. The live engagement count.

## Outside-the-fences disclosure
- Writes made: the kit, its `.measured`, this report, and scratch under `fleet/state/s351/d2353/` (gh GET outputs, `proto/` scripts and their test captures, `facts1.txt`, `facts2.txt`, `claims.txt`). **Also one 22-byte test file outside the scratch: `/tmp/zz_c114_test.gz`** (a local `gzip`/`base64` check). It holds the gzip of the letter `x` and was not deleted (never delete).
- Two of my own Bash outputs were saved by the harness under the session's tool-results folder inside `TUESDAY/4_Credentials/.claude/...` (long outputs, persisted automatically). I did not open them; I re-read the same sources with the Read tool instead. I read no other `3_Access_Keys` or `4_Credentials` content. I only tested `.azure` and `.env` for presence (`test -d`, `test -f`) and listed none of their contents.
- No ssh, docker, az, HTTP to any host other than GitHub GETs, Jira, card store, mail, or `cd`. A background `grep -rIl RunShellScript` over the project's `Briefs/` and `.tools/` (read-only) ran past the 2-minute window and finished on its own.
