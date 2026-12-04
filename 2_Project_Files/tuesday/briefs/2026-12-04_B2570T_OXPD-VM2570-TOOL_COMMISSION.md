# COMMISSION B2570T (Tuesday s378, 2026-12-04, written after the 15:20 note line): the tool `vm2570.py` for kit X237 (bring the OXPd mock server VM to main, then Kam's retest press)

**Why.** Kit X236 (the blank-body fix) has LANDED. OXPd PR 165 was squash-merged, and main is `a1c8eadc0483b162a71b898f8ccd27cb75885bd4` (merged 2026-12-04T04:19:51Z, one parent `1f21ed82`; read by `gh api` under OXPd's GH_CONFIG_DIR). Re-read main at source before you begin. Kit B, `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-04_B2570B_SEAT-X237_oxpd2-vm-server-to-main-retest.md`, cannot be stamped until its Q-B1 tool exists. **Read kit B WHOLE first. Its section `## PART B: AZURE` is your spec**, word for word: the base tool, the pins, `OLD` = D2's three values, the writes `up-img`/`upd`/`restart` (each once), the refused verbs by name, the reads (including the new `js` and `jp`), and the judges (including the new `storecheck` and `pagecheck`). Kam on the board at 14:29:49, verbatim: "no rush at all.  This is the most critical component and log in and token management underpins the whole solution.  Take your time". **Thoroughness wins over speed.**

**You are a read-only TOOL DRAFTER** (Opus). Rules: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/DRAFTER_RULES.md` (read whole). Write ONLY:
- `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s378/d2570T/**` (the tool in `seat-tools/vm2570.py`, a fake `az`, outputs);
- `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-04_B2570T_DRAFTER-REPORT.md`;
- and, only if kit B's Steps need the tool's final path, sha256 or verb names changed, `2026-12-04_B2570T_ADDENDUM-1_X237_tool-paths.md`.

No write in any project. Git read verbs only. **NO call that reaches Azure**: `az <cmd> --help` only. Never print a token or secret.

## The tool
- **Base.** Re-cut `vm2547.py` (`/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s371/d2548T/seat-tools/vm2547.py`). Check its sha256 against kit B's (`ba5c697a...`) first. A mismatch is a STOP in your report. Reuse its patterns, pins and refusals. Model the hardening on `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s377/d2572T/seat-tools/az2572.py`: a fake of another build refuses, and the identity is pinned per mode.
- **Fake per build.** The fake `az` and the VM run-command fake are generated FROM THIS BUILD (`fakeaz <folder>`). Print their hashes beside the tool's. This rule comes from ledger 2026-12-03: a stale fake from an earlier build was once blamed on the subject.
- **The `upd` template** rewrites ONLY the three image keys of the boot env, by temp file and `mv`, after checking the before values and `BOOT_PIN`. It writes one backup (0600 root) and prints `ENV-REST-SHA`. Measure D2's three before values from kit B and its sources, not from `vm2547.py`'s X129 values (`:82`-`:84`). Name the source of each.
- **`js`** (store records, names only; the callback hash's hex is never printed) and **`jp`** (the two GETs on the VM against 127.0.0.1 with `--resolve`; it prints status, Content-Type and title yes/no, never the body). Take the expected title `<title>Sign in to this printer</title>` from the landed code at main `a1c8eadc`. Print the source lines that write it.
- **Out of scope.** No Entra or `entra/client-secret` step. Card `datasec-oxpd-token-custody-1204` is OPEN, and B2573's draft ADDENDUM for kit B is HELD by Tuesday. If you see a clean seam for it later, describe it in the report only.
- **Selftest.** Run it against the fake. It needs a fire path and a refuse path for every entry. It needs must-refuse cases: every refused verb by name, a second `up-img`/`upd`/`restart`, a wrong tenant or subscription, a wrong resource group, a `upd` whose before values or boot sha differ, and an existing `suite-images-<sha12>.tar` blob. It also needs `storecheck` and `pagecheck` cases on both sides, including the PREDICTED before shapes (405 with no type, 500) reading FAIL.
- **Mutants.** Write mutants of the tool's own refusals and judges, each with exact OLD/NEW text. Prove each one turns the selftest red.
- **Record the unknowns.** List what stays UNMEASURED and mark everything NEVER RUN ON AZURE.

## Return
Under 200 words:
- the report's first and last lines (`DONE B2570T: <paths>` or `STOPPED B2570T: <why>`);
- the tool's sha256;
- the selftest and mutant counts;
- any change kit B needs before its stamp;
- every NEEDS KAM item (none expected; the printer hour is already asked for on the board).
