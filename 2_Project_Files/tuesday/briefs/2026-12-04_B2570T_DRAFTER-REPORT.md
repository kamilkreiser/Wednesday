DONE B2570T: /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s378/d2570T/seat-tools/vm2570.py | /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-04_B2570T_ADDENDUM-1_X237_tool-paths.md | /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-04_B2570T_DRAFTER-REPORT.md

# B2570T DRAFTER REPORT: the tool `vm2570.py` for kit X237 (tool drafter, Opus, for Tuesday s378)
STARTABLE (kit B's Q-B1 only): YES once Tuesday has folded ADDENDUM-1 into kit B and stamped S8. Kit B needs the four changes listed under "KIT B CHANGES" before it is stamped.

## BLUF
1. **The tool is built.** `vm2570.py` has sha256 `98f00fed20bfd09d6ccff737d3ff215172ac09c090faf68277660543b9c8a1c2` and is 2272 lines long. `dep2339.py` sits beside it at its pin `d6b09c23...`. **The tool has NEVER RUN ON AZURE.**
2. **The checks on the fake all pass.** Each of these was run against this build's own fake az:
   - `--selftest`: **202 of 202 PASS**.
   - `dryrun fire`: 41 of 41, with main `a1c8eadc`'s real `boot.sh`.
   - `dryrun refuse`: 149 of 149.
   - `plan`: 46 az commands, 3 writes, nothing sent.
   - **Mutants: 32 of 32 KILLED**, and the unmutated control passes 202 of 202.
3. **Its writes.** There are three writes: `up-img`, `upd` and `restart`, each allowed once. Twelve entries are refused by name. `upd` rewrites only the three image keys. It first checks three things: the boot script's sha256 equals `BOOT_PIN`, the env holds X226's three values, and the env's other lines hash to the value `jf` read. It writes one 0600 backup of `boot.env` into `backups/x237` and prints `ENV-REST-SHA`. **The boot script is never written.**
4. **No STOP.** `vm2547.py` hashes to `ba5c697afe5d2dcd65845979ced84155bdecb5baff9ea81f39692e5ce14b6a0d`, kit B's value (MEASURED with `shasum -a 256`).

## FACTS RE-MEASURED (instrument named)
- **Main.** origin main is `a1c8eadc0483b162a71b898f8ccd27cb75885bd4`, with one parent, `1f21ed82abcc...`. Pull request 165 is `merged_at 2026-12-04T04:19:51Z` with `merge_commit_sha a1c8eadc...`. Read by `gh api -X GET` under OXPd's GH_CONFIG_DIR at 15:22:16 AEDT. The local checkout is stale (`origin/main` = `7e1a01cf`), so it was not used and nothing was fetched.
- **`boot.sh`.** `packaging/linux/boot.sh` at `a1c8eadc` hashes to `dcaece3c...` = BOOT_PIN (the raw file through `gh api`, then `shasum -a 256`). Pull request 165 touched no `packaging/` path: its 9 files were read with `gh api pulls/165/files`. `compose.json:4` reads `"image": "${SUITE_SERVER_IMAGE}"`.
- **D2's three before values (`OLD`).** Each source is named in the tool's comments:
  - `SUITE_IMAGE_BLOB` and `SUITE_SERVER_IMAGE`: X226 STATUS `:88`, the VM's own `KEY` print after its upd.
  - `SUITE_IMAGE_SHA256`: X226 STATUS `:88` and `:57` (`<IMGSHA>`).
  - The running image `:86a7a2f13df5`: X232 STATUS `:274` and X233 STATUS `:61`.
  - X232's upd2 left the three keys alone; its STATUS `:165-:182` shows only the names line changing.
  - These are not `vm2547.py`'s X129 values at `:82-:84`.
- **The title.** `<title>Sign in to this printer</title>` was traced in raw files at `a1c8eadc` (`grep -n`); the tool's header comments list these lines:
  - `HubStrings.cs:103` `HubText.PromptTitle => "Sign in to this printer"`;
  - `HubFrame.cs:33` writes `<title>`;
  - `SignInPromptPage.cs:54`;
  - `PanelRoutes.cs:779` (SignInPrompt), `:786` (EntryPageAsync) and `:53` (HtmlType `text/html; charset=utf-8`);
  - `SignInRoutes.cs:117`: a host without sign-in settings renders the prompt;
  - `ServerHost.cs:193` and `:196`;
  - the test `PanelEntryPageCellTests.cs:33` asserts the title once.
  
  The context-id rule, 32 to 128 ASCII letters and digits, is at `Oxpd1AuthenticationAgent.cs:55`, `:58` and `:80`. The tool's id is `x237` followed by 28 digits. The drafter's copies of these files are in `d2570T/src-a1c8eadc/`.
- **`js` is kit X233's body byte for byte.** Its sha256 is `cb412d68...` (977 characters), computed from `srun2558.py`'s `JS_BODY`. The only change is that the paths are absolute instead of `$X233_ROOT`.
- **The hashes of this build:**

  | File | sha256 |
  |---|---|
  | Fake az | `ef187c9d4348424208ab5f87b45ca24ca98bd2bf55023294d2281f064f641202` |
  | Shim `chown` | `306c6ca7...` |
  | Shim `curl` | `86701bf4...` |
  | Shim `date` | `76efca82...` |
  | Shim `docker` | `a4d339ce...` |
  | Shim `journalctl` | `54c568c7...` |
  | Shim `sha256sum` | `08aba905...` |
  | Shim `stat` | `daf180f8...` |
  | Shim `systemctl` | `79bc4fef...` |

  The tool's own sha256 is printed beside them in `fakeaz-final.out`.
- **Fakes of other builds are refused, with exit 4 and no work folder made:**
  - `dryrun` refuses the stale `vm2547.py` fake at `s371/d2548T/fake/bin/az`: "not this tool's fake az".
  - It refuses the REAL az (`.../Caskroom/azure-cli/2.92.0/...`), and spawns nothing.
  - The selftest also refuses a fake az whose bytes differ, and VM shims of another build.

## WHAT THE SELFTEST AND THE DRYRUNS COVER
- **A fire path for every entry.** Every runnable entry, including `js`, `jp`, `logout` and `acct-after`, fires in `dryrun fire`.
- **A refuse path for every entry:**
  - Every entry is run under ANOTHER TENANT: it exits 5 with only `account show` sent, or exits 3 with nothing sent for a write refused by order.
  - The form refuses every entry with a second `--subscription`.
  - `acct-after` is refused for reusing a label.
- **The other must-refuse cases:**
  - All 12 refused names.
  - A second `up-img`, `upd` and `restart`.
  - Another subscription, a user sign-in, and another service principal.
  - Another resource group, in the form and in a planted run of `vm-iv` and of `restart`.
  - An `upd` whose before values changed after `jf`: `UPD-FAIL step 1`, and the VM is left unchanged.
  - An `upd` whose boot script changed after `jf`: the same `UPD-FAIL step 1`.
  - An `upd` whose other env lines changed after `jf`.
  - An existing `suite-images-<sha12>.tar`: the precheck FAILs and `up-img` is refused.
  - A tarball changed after `prep`.
  - The probe answered with rc 0: exit 8, after which the lane is shut.
- **Both sides of `storecheck`:** the same records PASS. A record lost, a record added, another name, a hash that no longer matches, `absent`, an unreadable record, and a count that differs from its name lines all FAIL. A before-read that is not the precheck's, or an after-read from before the restart, is refused with exit 4.
- **Both sides of `pagecheck`:**
  - Both requests answering `200 | text/html; charset=utf-8 | title yes` PASS.
  - **The PREDICTED before shapes read FAIL: `405 | type (none)` and `500 | type (none)`.** They read FAIL on planted answers and on the fake VM itself (`dryrun fire` and `refuse` R5).
  - These also FAIL: a 302, a 400, `text/plain`, `text/html` without the charset, no title, the title twice, curl rc 7 or 28, a missing path, a doubled path, and a 500 whose body holds the title.

## MUTANTS (exact OLD/NEW in `d2570T/mutants_vm2570.py`; run log `d2570T/mutants-2.out`)
All 32 were KILLED. They cover:
- **The refusals:** the identity, the upd template's pin, overwrite, a second write, resource group, subscription, the boundary proof, the write order, refused names made runnable, the rest value, the state folder pin, the azbridge gate, a fake of another build, shims of another build, a precheck after a write, and the tarball sha re-check.
- **The judges:** the precheck's before values, `BOOT_PIN`, the existing blob and the store; updcheck's rest value and backup mode; storecheck's names, count and before-read; pagecheck's status, type, title, curl rc and one-path; blobcheck's way back; and `store_of` reading `absent`.

## KIT B CHANGES (before its stamp; ADDENDUM-1 carries the text)
1. **Step 2 names no source path** for `vm2570.py` or `dep2339.py`. Both are now in `d2570T/seat-tools/`, and S8 carries `98f00fed...`.
2. **Step 4 lacks a line writing `<lane>/beside.txt`**, which is empty when no OXPd2 pane is live. Without it the gate SHUTs; X226 hit this, recorded in its STATUS `:65` and `DV-2`.
3. **The verb forms need their arguments:**
   - `precheck` now takes `<jf> <blob-list> <js>`;
   - `storecheck` takes `<js of Step 5> <js now>`;
   - `pagecheck` takes `<jp label>`.
   
   The kit wrote `T precheck` and `T pagecheck` bare.
4. **Step 5 should say** that a `pagecheck` of the BEFORE `jp` is optional and that its rc 1 / `PAGES: FAIL` is expected, not a STOP.

Other deviations, D-T1 to D-T6, are each listed with a default in ADDENDUM-1:
- the precheck judges the store before any write;
- the `upd` drift guard on `ENV-REST-SHA`;
- the context header goes on `/oxpd1/signin` only;
- `/run` residue;
- X238 is never beside;
- after-reads must come after the restart.

## UNMEASURED (everything NEVER RUN ON AZURE)
- **Every script on Ubuntu.** The fake used macOS `/bin/sh`, BSD `sed`/`cmp`/`mktemp`, `/usr/bin/python3` 3.9 for `js`, and shims in place of GNU `stat`, `sha256sum`, `date -d`, `docker`, `systemctl`, `journalctl` and `curl`. The fake's `chown` does nothing, so the backup's root owner is printed and not judged.
- **The VM's curl** and its `-w` `%{content_type}` and `%{size_download}`. Whether the server sees `--resolve ...:443:127.0.0.1` as HTTPS (`IsHttps`): kit X226's `jh` /health read suggests it does (RELAYED).
- **The before shapes 405 and 500.** These are PREDICTED from X236's BLUF and B2568, and have not been read on the VM.
- **Whether the VM still lacks Microsoft sign-in settings.** If any entra wiring lands before X237, `/oxpd1/signin` answers 302 and the result is `PAGES: FAIL` (that is a STOP).
- **The value of `StartsPerCaller`** (the sign-in route's per-caller start limit). Each `jp` read sends one GET to `/oxpd1/signin` from 127.0.0.1.
- **The VM's live store and env:** RECORDS 2, ENV-LINES 14, and whether `backups/` exists (RELAYED from X233 and X232). The precheck reads each of them live.
- **The az CLI flags.** The drafter ran no `az ... --help`. The flags are relayed from `vm2547.py`'s D-T2, measured on CLI 2.92.0. The CLI's path reads 2.92.0 today.
- **The agent's data-plane upload role** (RELAYED: X226 uploaded with it).

## SEAM FOR CARD `datasec-oxpd-token-custody-1204` (out of scope; described only)
A later kit that wires Microsoft sign-in would change two places:
- `pages_of`'s expectation for `/oxpd1/signin`, which becomes a 302 to the Entra address, judged per path.
- `upd`'s key list. The `KEYS` tuple plus the pinned before values extend to one more env key, such as a secret name, by the same pattern: a temp file, a rest-hash check, and `mv`.

The store judge, `storecheck`, would then expect one more record name. Nothing of this was built.

## OUTSIDE THE FENCES
- **Writes.** The drafter wrote only these: `d2570T/**`, ADDENDUM-1 and this report. The selftest and mutant temp folders were placed in `d2570T/tmp/` through `TMPDIR`, and every Python run used `-B`.
- **Reads, all read-only:** the project's Briefs STATUS files, `gh api -X GET`, and `srun2558.py`, `az2572.py` and `vm2547.py`.
- **Not done:** no az call except the dryrun's path check, which spawned nothing; no HTTP to any host; no git write; nothing opened under `4_Credentials` or `3_Access_Keys`.
- **NEEDS KAM:** none.

DONE B2570T: tool sha256 98f00fed20bfd09d6ccff737d3ff215172ac09c090faf68277660543b9c8a1c2 | selftest 202 of 202 PASS | dryrun fire 41/41, refuse 149/149 | mutants 32 of 32 KILLED | NEVER RUN ON AZURE
