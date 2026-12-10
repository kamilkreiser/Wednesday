STARTABLE: NO until four things are done: X440's STATUS ends READY; the stamp prep cuts `kit-tools-x441/` (vm2997.py with new templates, stamp2997.json, the two font files pinned); Tuesday answers Q-1 to Q-4; Tuesday stamps S1-S8. The design needs no product code change.

# B2997 DRAFTER REPORT: kit X441, an HP Forma toggle on the OXPd lab test server

Drafter B2997 for Tuesday s535, Thu 2026-12-10. Model claude-opus-5-5. Reads ran from 20:53:33 to 20:58:29 AEDT; each clock was printed by `date` in the command that took the reading.

Files written:
- `2026-12-10_B2997A_SEAT-X441_oxpd-lab-forma-toggle.md` (9593 B)
- its `.measured` (19 claims, 19 measured)
- this report

## 1. BLUF
- **A lab-only toggle is possible with no code change in OXPd_2.** It cannot work the way the commission sketched it, though.
  - **A boot.env key cannot carry the setting.** `packaging/linux/boot.sh:91` fails the whole boot on any key outside its fixed 14 (`fail env "unknown key $key"`). A new boot.env key would take the lab server down at the restart.
  - **The way in is the VM's own `/etc/datasec-suite/compose.json`.** The server's container environment comes from its `services.server.environment`. That copy is already a lab file: 17 members, where the repository's has 5. Kits X232, X237 and X307 each added members by the tool's `cmp` write, with a backup.
- **The design:**
  - The two font files go to `/var/lib/datasec-suite/server/fonts` on the data disk. That folder sits inside the existing read-write mount (`compose.json`), and `boot.sh:186` chowns it to the app user at every boot.
  - The compose file gets one member: `Suite__Panel__FontDirectory=/var/lib/datasec-suite/server/fonts`. Its backup is `x441`.
  - One restart.
  - The way back (MODE OFF) puts the compose backup back and restarts.
  - The image, boot.env, the store and the repository are never written.
- **Licence: still open in the records.** See Q-4.
- **Tool owed to a stamp prep (not cut).** It is more than the "one-key upd template" the commission named. That template cannot do the job, because upd writes boot.env. What is owed:
  - a `cmp` template re-pointed from vm2717.py;
  - a new `up-font` entry and a new `fnt` run-command;
  - a compose `back` that only MODE OFF allows;
  - a `fontcheck` judge;
  - a KEEP variant;
  - `up-img` and `upd` refused.

## 2. Facts re-measured (instrument, control)
| Fact | Instrument and result | Control |
|---|---|---|
| main | `gh api -X GET commits/main` (20:56:33): 3a52f970d0bbe6315aac50847598fd912cd51de0 | |
| main's checks | check-runs (20:56:33): 7 of 7 completed success. At B2995's 20:36 read it was 4 of 7 | |
| Setting key | raw `SuiteHostOptions.cs` at 3a52f970, line 20: `Suite:Panel:FontDirectory`. Read via `ValueOf` (:155-158), where empty counts as unset. The host uses `WebApplication.CreateBuilder(args)` (ServerHost.cs:64), so the env form is `Suite__Panel__FontDirectory`. That env form is RELAYED from the framework's documented `__` mapping and matches the lab's existing `Suite__HostName` member | `Suite:HostName` 1 |
| Stylesheet | `PanelRoutes.cs:629`: unset gives `PanelAssets.Stylesheet` alone; set adds `PanelFont.Forma` plus a line feed. `HP Forma DJR Office` appears 3 times in Forma's text (PanelFont.cs:14-16), 0 times in PanelAssets.cs and 0 in PanelStyle.cs | PanelFont.cs 4 lines |
| Font routes | `PanelRoutes.cs:632` `HPFormaDJROffice-Regular.ttf`, `:635` `HPFormaDJROffice-Bold.ttf`. FontAsync (:648-668) returns 403 if not HTTPS; 404 if unset or the file is missing; otherwise 200 `font/ttf`, no-store. Mapped at ServerHost.cs:252-253; paths at PanelPaths.cs:22, :25 | |
| Supplied fonts | `0_Brain/reference/2026-12-04_hp-fonts/`: names match the route constants exactly. Regular is 118868 B, sha256 70003708676c0777...; Bold is 117536 B, sha256 d4a9a8514d2505c2... (`file`: TrueType, "HP Forma DJR Office") | 6 faces present |
| boot.sh | sha256 dcaece3cbaf7e772... (= BOOT_PIN). Line 24 ENV_KEYS has 14 words. Line 91 refuses an unknown key. Line 186 is `chown -R` of `$DATA/server`. Line 272 is `docker compose --env-file boot.env -f compose.json up -d` | |
| compose.json (repo) | `/var/lib/datasec-suite/server:/var/lib/datasec-suite/server` mount: 1; `read_only: true`; environment fixed in the file | `Suite__HostName` 1 |
| Dockerfile | `COPY out/linux/`; no font and no volume | |
| Lab compose (RELAYED) | X426 STATUS:100 `KEEP: PASS (compose.json byte-equal, 17 members, ...)` | |
| Tool `upd` | vm2974.py:20-21 and the UPD_SRC sed (:350): ONLY SUITE_IMAGE_BLOB, SUITE_IMAGE_SHA256, SUITE_SERVER_IMAGE. Its `cmp` entry is NO (:528), "no compose write in this kit" | |
| `cmp` precedent | vm2717.py (sha256 789d9091..., = X307 S8) CMP_SRC :348-404: it backs up compose.json, adds exactly one member by a program, refuses on member count or an existing key, and checks canonical equality | |
| X426 boot time | STATUS :94-95: writes done 14:40:50; BOOT: DONE on read 2 at 14:44 | |
| Prior work | `X441`, `b2997a`, `FontDirectory` over history, BACKLOG and CLARIFICATIONS: 0/0/0 each. `HP Forma`: 2/2/5. BACKLOG 335 is open; history :262 says "Not done ... the HP Forma test page" | `test server` 8/4/20 |
| Grants | R16 line 16, R25 line 25, R18 line 18; SPENT/DEAD on those lines 0 | file 166 lines |
| Probes (20:56:49) | az rc 1, azbridge rc 1, lsof 443 rc 1 | zsh rc 0 |
| Panes (20:56:49) | %0 Tuesday; %2176 lane H; %2173 lane B; %2170 X434 fix round (titles); host shells | |
| Model | model-routing.md:96 C6 Deploy, Opus 1st; models_latest.json:37 `claude-opus-5-5` | |
| Kit scans | non-ASCII 0; names 0 (underscore-aware, the `_by_<name>_` control fired); card ids 0; `stamp_check.py` rc 0, 19 of 19 | |

## 3. The design and the kit's decisions
- **D1 compose, not boot.env.** The measurements above force this. The backup `x441` holds compose.json; boot.env is never written, so it needs no backup. This departs from the commission's words ("keeps the previous boot.env as backup x441") because writing boot.env would break the boot.
- **D2 the folder.** `/var/lib/datasec-suite/server/fonts` is inside the existing read-write mount, at the same path in the container. No new volume, no compose mount change, nothing in the image.
- **D3 the fonts reach the VM as two new blobs** in the existing `images` container, which the VM's identity already reads at every boot. A `fnt` run-command fetches them as `boot.sh` does, checks each sha256 against S6, and places them (mode 0444; refuses if the folder exists). Cost is about A$0.00. The inline alternative is Q-2.
- **D4 one kit, two modes by S8.** ON: up-font, fnt, cmp, restart. OFF: back, restart-back. OFF refuses unless STATUS holds the ON READY, and unless the live compose equals the backup plus exactly the one member. After the restart the fonts and blobs stay. They are inert, because both routes 404 when the member is absent. Nothing is deleted.
- **D5 READY ON names the page read:**
  - the stylesheet carries `HP Forma DJR Office` 3 times;
  - both font routes answer 200 `font/ttf`, with bytes and sha256 equal to S6.
  - The BEFORE read (0 mentions, both routes 404) is the control that must fire.
  - Folder set but a file missing makes the page fall to plain sans-serif, not the printer's font. That is why both routes are judged.
- **D6 starts only after X440 READY.** The image is unchanged and is checked by SERVICES. During the restart (about 4-6 minutes) the printer's apps are down, so the forwarder seat never runs during an X441 run.
- **Chain inputs:**

| Step | Inputs | Source |
|---|---|---|
| 0 | the kit; X440 STATUS; grants | at BASE / after X440 |
| 2 | S6 files | `kit-tools-x441/` (stamp prep) |
| 3-5 | vm2997 and the fonts | Step 2 |
| OFF | STATUS ON READY; backup x441 | the ON run |

## 4. Licence (recorded, not decided)
- **C-143 answer 15** (CLARIFICATIONS.md:2030): "15, Font: the printer's resident sans-serif; HP Forma only once its licence and panel support are confirmed."
- **Style guide** (`Embedded_Design_System_v1/01_Embedded_Design_System_v1.0.md:148`) quotes the same line. Line 311 reads "The font licence. Recommendation: ... HP Forma only after its licence and panel support are confirmed."
- **C-281** (:3512-3522) records the 12-05 tap (a) and says: "NOT settled: the result of that test, which HP Forma weight each screen uses, and where the font files are kept." Its owed item is 335.
- **Kam's words of 12-04** (reference README, C-260): "Any HP project should use these as a default."
- **Census:** lines that hold both `forma` and `licen`: CLARIFICATIONS [2030] only (42 lines hold `licen`); BACKLOG none. **No record confirms the licence.** See Q-4.

## 5. Owed to the stamp prep: `kit-tools-x441/`
- **vm2997.py**, cut from X440's vm2995.py after X440's READY:
  - lane `b2997a-x441`, pane `Datasec/OXPd2-X441`; NEVER_BESIDE adds X440.
  - OLD = X440's after values, which are checked, never written.
  - Entries: `up-font` (×2 names, `--overwrite false`), `fnt`, `cmp` (vm2717 CMP_SRC with the member `Suite__Panel__FontDirectory`, the value fixed, 17 members required, the folder `x441`), `restart`, `back` (compose from x441, allowed only by stamp MODE OFF or the failure condition), `restart-back`.
  - `up-img`, `upd` and every second write are REFUSED.
  - Judges: `fontblobcheck`, `fntcheck`, `cmpcheck`, `backcmpcheck`, `fontcheck` (a `jp` variant reading `/panel/assets/panel.css` for the count and the two routes: status, type, bytes, sha256; never printing a body). KEEP: "compose = backup + 1 member (ON) or byte-equal to backup (OFF); boot.env byte-equal".
  - Mutants at least: a second member added; the wrong value; boot.env written; a font sha off its pin; `back` in MODE ON without failure; `up-img` accepted.
- **stamp2997.json:** base 3a52f970..., plus the two font sha256 values.
- **The two fonts:** `cp -n` from the reference folder, sha256 as in section 2.

## 6. Questions for Tuesday (with defaults)
- **Q-1 when:**
  - (a, default) ON at Tuesday's word during the session, after the product owner has seen the restyle in the printer's font. OFF at his word. The forwarder seat is down during each restart.
  - (b) ON tonight after X440's READY. The session then opens in HP Forma, which differs from C-281's order of "printer font first, then the test".
- **Q-2 delivery of the fonts:**
  - (a, default) two blobs fetched by the VM's identity.
  - (b) base64 inline in the run-command, with no storage copy. About 160 KB of script per face; Azure's script size limit is UNMEASURED.
- **Q-3 restart form:**
  - (a, default) `vm restart`. It has been proven: about 4-6 minutes to BOOT: DONE in X426, and boot.sh re-downloads the image.
  - (b) a run-command `docker compose ... up -d`, which recreates only the server in seconds but has never been run.
- **Q-4 licence:**
  - (a, default) treat the product owner's 12-04 words plus his 12-05 ruling (a), which orders this exact device test, as enough for a lab-only test. Copies are limited to the lab VM disk and one private blob container. Record that the licence itself stays unconfirmed.
  - (b) a card asking him to confirm the licence covers the copy on an Azure VM before X441 runs.
- **Q-5 the commission's tool line ("a new upd template for one key"):**
  - (a, default) replace it with section 5's cmp-based change, because a boot.env key fails the boot.

## 7. UNMEASURED
- The VM's live compose.json, its mounts and its APP_UID. No az; the tool's jf and precheck read them before any write.
- Whether the M577's browser loads a TrueType web font and how it fits. That is the test itself.
- Font fetch time over the relay. Each page re-fetches the fonts (no-store, about 236 KB).
- Azure run-command script size (Q-2b).
- vm2997 itself, which is not cut.
- The X440 BRIEF and STATUS copies, which do not exist until X440 runs. stamp_check reports them UNRESOLVED for that reason.
- The read list in stamp mode: about 9.6 KB for this kit plus X440's two files plus the X426 steps they cite, PREDICTED under 60 KB.

## 8. Outside the fences
None crossed:
- `gh api -X GET` only, under OXPd_2's own GH_CONFIG_DIR. The card was read by `decision_queue.sh show` of the exact id only.
- No az, docker, ssh, cd, deploy, stamp, launch or message. Nothing was written in `!CODING`.
- `kit-tools-x440/` was listed only.
- Raw sources went to my scratchpad `/private/tmp/claude-501/s/882685201562/scratchpad/src/`.

DRAFTER B2997: DONE
