# DRAFTER REPORT B3050B (Fri 2026-12-11): tool cut for kit B3048A, seat X465 (lane B, no seat)

Clocks are from `date`. The first read was at 14:29:38 and the final selftests ran 14:46:40 to 14:47:15 AEDT. The installed files were listed at 14:47:56. Model claude-opus-5-5.

Every GitHub call was `gh api -X GET` against `datasecau/OXPd_2` under OXPd_2's own GH_CONFIG_DIR. Nothing ran against Azure, the VM, a tenant, a device or the board. No az command was run, the fake was used instead. There was no message, stamp or launch, and nothing was written under `!CODING`. Scratch lives in `/private/tmp/claude-501/s/726394650616/scratchpad/b3050b/`.

## Outputs (all in `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/kit-tools-x465/`, a new folder)
| File | Bytes | sha256 |
|---|---|---|
| `vm3048.py` | 268924 | `1d4d6b76b993537e84819dd452cc3c6ccddc428f9fff8bdd714a0aefaba49a25` |
| `stamp3048.json` | 194 | `3bba495c89c0c66c9537d79f8a3566f418b8c0c361e79a9a4f12674bfe56d071` |
| `SELFTEST.txt` | 61484 | `b762f7a81530b94aac8806207db1b3083e8d9e55ffee01c805d1614820a9a1a7` |
| `mk3048.py` (the recipe, as kit-tools-x440 keeps mk2995*.py) | 50106 | `570f6112628c3e2d916954a036ceb4e133b779a099cbd2e054bec3f215446691` |

`stamp3048.json` holds four keys:
- `base` b5569e9207b003ee2bddff3e8378fe98344934c3;
- `start_text` and `again_text`, as in stamp2995.json;
- `lab_held_jobs` `"off"`.

## Main (MEASURED 14:29:41)
- `commits/main` = **`b5569e9207b003ee2bddff3e8378fe98344934c3`**, "UniversalPrint.Cloud: an IPP client for the print service with the device token (#304)". Open PRs: 0. UP2 (X461) is **not** in main.
- The two stamped texts hold at b5569e92:
  - "Sign-in does not start on this page": HubStrings.cs 1, PanelStrings.cs 0;
  - "You need to sign in to use the apps.": HubStrings.cs 0, PanelStrings.cs 1.
  - Control: "Universal" counts 10 in PanelStrings.cs.
- `packaging/linux/boot.sh` at b5569e92 has sha256 `dcaece3c...ae0d`, which equals BOOT_PIN. `packaging/linux/compose.json` is `b63f3d72...`.

## The plain cut (mk3048.py PART 1: 44 exact replacements, each count asserted; mk2995.py's shape one seat on)
- **Source:** `kit-tools-x440/vm2995b.py`, `8e8fb667...3bc0`. That is the kit's pin, re-hashed and asserted by the recipe.
- **Renames:**
  - X440 becomes X465 and X426 becomes X440 (the seat before).
  - The lane is `.tools/b3048a-x465`, the pane `Datasec/OXPd2-X465`, and the backup folder `x465`.
  - vm2995 becomes vm3048 and stamp2995 becomes stamp3048.
  - These history lines are kept as they were: vm2995's JS_BODY pins and the line "Sessions at 46522dcb, unchanged at 3a52f970".
- **Before values = X440's AFTER** (RELAYED from X440 STATUS):
  - image `datasec-suite-server:3a52f970d0bb` (:171 READY);
  - blob `suite-images-3a52f970d0bb.tar`, sha256 `fe578abc399933fb5eccd721a65975f0a3a11a4d5d0be7bc1bf661ce2401a338`, 278254592 B (:39, :42, :122);
  - EXISTING 116.37 (:121, :161-169).
  - The fake account gains X440's blob beside X426's, and the fake VM gains `backups/x440`.
- **NEVER_BESIDE** adds `Datasec/OXPd2-X440` and `Datasec/OXPd2-X454`.
- **Kept unchanged:** vm2995b's STORE rule (three records plus at most ONE `sessions/<32 hex>`) and its login-2 rule.
- **No judgement changed.**
- **Re-pin:** `pins2807.py` (ebf1c53c...) changed 4 pins and left 5 the same, the same split as B2996. The new pins are jf `680d764f...`, jp-template `4ba45d43...`, upd-template `1d3a9d78...` and back-template `4f268bf5...`.
- **Selftest with the plain cut alone:** 371 of 371. vm2995b gives 369 of 369, and the 2 extra cases are the gate controls for X440 and X454.

## The switch (PART 2: 36 replacements; Tuesday's call on Q-3 / Q-B)
**How the lab container takes its configuration** (MEASURED, quoted at b5569e92):
- `boot.sh:272` reads `docker compose --project-name datasec-suite --env-file "$ENV_FILE" -f "$COMPOSE_FILE" up -d`. boot.env only feeds the `${...}` interpolation. `compose.json` has no `env_file`, and the server's settings are the members of `services.server.environment`.
- `boot.sh:86-91` contains `*[!A-Z_0-9]*) fail env "a line that is not KEY=value"` and `*) fail env "unknown key $key"`.
- **So the kit's Q-3(b) wording ("ONE boot.env key") is wrong.** That line would FAIL the boot.
- The path that works is ONE member of `compose.json` on the VM, at `/etc/datasec-suite/compose.json`. vm2995b reads that file (jc) and never writes it.

**What the cut does:**
- `stamp3048.json` gets `lab_held_jobs`, either `"off"` (the default, as installed) or `"on"`. Any other value, or a missing key, is refused with exit 4.
- **OFF:** every template, entry and judge is vm2995b's.
- **ON:**
  - `upd` also backs up compose.json into `backups/x465/` and adds EXACTLY `Suite__UniversalPrint__LabHeldJobs` = `"on"`. The member is added by vm2717's cmp program, as vm2997 re-pointed it: it refuses unless there are 17 members, the key is absent, the serial is present, and the sha256 equals the one jf read. A check program then proves the new file is the old file plus that one member.
  - Both new files are made before either is moved.
  - `back` also puts compose.json back.
  - `updcheck` also judges: the UPD-LAB line, the compose backup is 0600 and byte-equal to what jf read, 18 members, and the panel key is kept.
  - `keepcheck` wants compose.json equal to upd's after-state.
  - The RESULT line gains `| Suite__UniversalPrint__LabHeldJobs=on added`.
- **The writes are still up-img, upd and restart.** The `cmp` entry stays refused, and there is no new Azure write or spend.
- The lab templates have their own pins: upd-lab `0e85a54b...` and back-lab `939b691b...` (pinned in a second pins2807 pass with the stamp set to on).
- In UP2 (B3039B), "on" turns the lab source on and any value other than absent, empty, off or on stops the host. An image without UP2 ignores the member.

## Tests (fakes only; full output in SELFTEST.txt)
**Selftest from the installed bytes:**
- OFF: **rc 0, `SELFTEST: 381 of 381 PASS`**.
- ON: **rc 0, `SELFTEST: 388 of 388 PASS`**.

**OFF matches vm2995b byte for byte:**
- In-tool case: the plain templates, mapped back (x465 to x440, X440's values to X426's), equal vm2995b's upd `3a09baf8...` and back `2a278276...` exactly.
- Scratch harness `xcmp.py`, running vm2995b's upd and vm3048's upd with the same new inputs: boot.env and compose.json are byte-equal, and the container environment differs by 0 lines.

**ON changes exactly one line:**
- boot.env is byte-equal to OFF's.
- The server container's environment, as compose makes it, differs by exactly **one line, `+Suite__UniversalPrint__LabHeldJobs=on`**. This holds in the selftest's synthetic run, in the fake's full deploy and in xcmp.
- The compose.json **text** differs by 2 lines: one comma added to the previous last member, and one new line. The program rewrites the file with indent 2, as X307's cmp did on Azure.
- Controls: the lab upd refuses a file that already has the member, 16 members, no serial, or other bytes. In each case both files are left as they were.

**Mutant:** a second member added to the ON template gives 384 of 388. It is killed by the SWITCH ON case, the CONFIGURATION ON case and both DRYRUN paths.

**Re-cut:** mk3048 plus two pins passes cut from scratch gives the same bytes, `cmp` rc 0.

**S7 last lines** (both modes identical):
- LIST: `LIST: 39 entries, 5 write entries (up-img, upd, restart, back, restart-back), 1 probe, 19 refused entries, 0 entries off their form, 7 of 7 read scripts on their pins, 2 of 2 write templates on their pins`.
- PLAN (`plan b5569e92... 192.168.20.220`): `PLAN: 48 az commands (3 writes), nothing sent; NEVER RUN ON AZURE`.
- DRY-RUN: `DRY-RUN: the plan above plus 4 way-back az commands (2 writes, conditional); nothing sent, no az called`.
- Control: `plan 3a52f970...` gives rc 2 REFUSED.

**Re-hashed this session (that command printed no `date`), equal to the kit:**
- `.tools/b2807-x349/gate/`: dep2339 `d6b09c23...`, clone `6dc83945...`, heavy `df9add82...`.

## Questions (each with a default)
- **Q-1 base.** `stamp3048.json` "base" is today's main b5569e92. If UP2 and 486 land first, BASE moves. Default: at the stamp Tuesday edits only "base" (and "lab_held_jobs"), re-runs `--selftest` and LIST, and records the new stamp sha in S7. No re-cut is needed.
- **Q-2 ON needs BASE to hold UP2 and the 486 tile.** The tool does not check this. Default: set "on" only when S2 holds both and S6 Q-3 = (b), otherwise leave "off".
- **Q-3 kit wording.** At the stamp, correct the kit's Q-3(b) and Outcome: it is one compose.json member written inside `upd` (a boot.env key would fail the boot), and it is taken back by `back`. With ON, KEEP, UPD and RESULT print the member. Default: a K-line in S1.
- **Q-4 X441 (HP Forma toggle, vm2997.py).** It never ran: `<B>` has 0 files matching b2997|x441 (control b2995a|x440: 4). Its before-state is X440's, so if it ran before X465, compose would hold 18 members and X465's precheck FAILs (by design). Default: S4 lists X441 as never beside X465, and X441 is re-cut after X465 if it is still wanted.

DRAFTER B3050B: DONE
