# COMMISSION B2664 (Tuesday s429, 2026-12-05, written after a `date` that printed 23:45:33): ONE Opus G1 read of seat X237's deploy to the OXPd mock client server VM (kit B2659B, READY 23:42:11), kit question Q-B5 ("one G1 read of STATUS and the lane after READY", model-routing.md:108 "anything deploying")

**You are a read-only gate reviewer** (Opus). This is a read of a finished deploy, not of a pull request. Your job: decide whether X237's READY is true as written, and whether anything it left behind is unsafe or unrecorded.

**Where you may write:**
- `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-05_B2664_verify/`: create it, and STOP if it already holds anything. Write VERDICT.md, whose LAST line is exactly `GATE B2664-X237: <GO|GO WITH FINDINGS|NO GO>`, plus your evidence files.
- Scratch: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s429/g2664/`.

**Limits (hard):**
- No write in any project folder (`/Volumes/Datasec_DEV/!CODING/...` is read-only to you), no GitHub, Jira or Azure write, no mail, no board post.
- NO `az` command of any kind, no run-command, no ssh, no docker command. No device, printer or Microsoft sign-in.
- Network: at most ONE unauthenticated HTTPS GET of each of the two server pages the STATUS names (the entry page and the sign-in path), with `curl -sS -o <scratch file> -D <scratch headers> --max-time 20` and NO redirect following (`-L` forbidden). Never send a cookie, token or credential. If the STATUS names no URL for them, do not guess one: write the probe as NOT RUN.
- Never open `4_Credentials/` or `3_Access_Keys/` of any project. Never print a secret value; if you meet one in a log, record its file and line only and grade it Blocker.
- Never cd. Never delete. In another project's checkout use git read verbs only (`git --no-optional-locks`).

**Sources (read each WHOLE with the Read tool, never through `cut -c` or `head`):**
1. STATUS: `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/1_Project_Definition/Briefs/2026-12-05_B2659B_X237_STATUS.md` (21985 B, 137 lines per Tuesday s428).
2. The kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-05_B2659B_SEAT-X237_oxpd2-vm-server-to-main-entra.md` (its S1-S8 stamp slots are Tuesday's rulings, not the product owner's) and its ADDENDUM `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-05_B2660T_ADDENDUM-1_X237_tool-paths.md`.
3. The answer Tuesday sent mid-run: `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/1_Project_Definition/Briefs/2026-12-05_B2659B_X237_ANSWER-1.md`.
4. The lane folder `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/.tools/b2570b-x237/`: `BOARD.md`, `UNDO.md`, `deviations_x237.md`, `ledger.json`, `gate.json`, `inputs.json`, `ids.json`, the `attempt-*.json` files, `judged/`, and the `logs/` the STATUS cites (273 entries: read every log a judge's PASS rests on; sample the rest and say how many you read). The tool is `gate/vm2659.py` in that folder (read the judges you rely on; you may run its `--selftest` with `python3 -I -B`, TMPDIR in your scratch, nothing else of it).

**Questions:**
1. **Each judge PASS** the STATUS reports (PRECHECK, BLOB, UPD, CMP, BOOT DONE, PUT, SERVICES, LISTENER, STORE 3, PAGES, the boundary probe, LOGGED-OUT): open the log it rests on and confirm the log shows the event (not just a file's existence). Name any PASS whose log you could not find.
2. **Writes and money.** The STATUS says 5 Azure writes, once each, A$0.01 new. Count the writes from `ledger.json` and the `attempt-*.json` files yourself; say whether any write ran twice or any write ran that the kit did not name.
3. **Deviations DV-1 (Docker Desktop started by the seat and left running), DV-2 (docker save re-run with `--platform linux/amd64`), DV-6 (= ANSWER-1).** Could any of them have changed what reached the VM (the image's sha, the env, the secret)? Show the image sha in the blob/upload log against the one the tool prepared.
4. **Secret handling.** The client secret was imported into the server's own store as `entra/client-secret` "never printed". Grep every log in the lane for anything shaped like the secret (long base64 or the Entra secret prefix pattern), counting with a positive control on a known non-secret token. Report counts and files only.
5. **UNDO.md** lists no undo for the store record and for the blob. Grade whether the undo record is complete for what was written (Tuesday's default: complete, with the store record owed as a later records item, as X233's precedent).
6. **The probe (if a URL is named):** does the entry page answer 200 with the expected title, and does the sign-in path answer 302 with a `Location` on `login.microsoftonline.com`? Record status lines and the Location host only.

**How to report:**
- Grade each finding Blocker, Major, Minor or Info, each with FOUND, TESTED (and what was NOT tested) and HOW (the command, with positive and negative controls).
- Finish with a short reply under 120 words: the VERDICT's last line, the count of findings by grade, each Blocker or Major in one line, and the probe's two status lines (or NOT RUN).
