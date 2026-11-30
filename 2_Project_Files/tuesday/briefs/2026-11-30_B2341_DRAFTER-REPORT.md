STARTABLE: YES

# B2341 drafter report: kit SEAT-X144 (OXPd azbridge diagnosis after X143) and the new read-only tool diag2341.py

Drafter: read-only, Opus, for Tuesday s350. Clocks by `date`: first 18:25:06, last 18:47:15 AEDT Mon 30 Nov 2026. Scratch `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s350/d2341/`, laid out as follows:
- `seat-tools/`: `dep2339.py`, byte-identical to B2339's, and `diag2341.py`.
- `ev/`: every print, the fetched sources, and the azbridge v0.16.1 files under `ev/azb/`.
- `edits/`: the drafter's scripts.
- `mutants/` and `harness/`.

Kit `2026-11-30_B2341_SEAT-X144_oxpd2-azbridge-diagnosis.md` is 129 lines, sha256 `cfc8b5af...4be4`. Its sidecar `.measured` passes stamp_check with rc 0: 108 claims, 108 measured. Ten slots are left as four underscores (S1 to S9 and the last line).

## BLUF
1. **The tool cannot write to Azure.** `diag2341.py` sha256 is `fa5998ce18b1cfdb744dc884026400589ed74d520e4608838321186fca81601f`. It is built on `dep2339.py`, which it loads only at its pin and never edits.
   - `list` prints `LIST: 22 entries, 0 write entries, 9 refused entries, 0 write verbs in a read entry, 4 of 4 run-command scripts read-only`.
   - The 9 refused entries are restart, restart-1, restart-2, deploy-stage, deploy-open, kv-azb, ra-r8, ra-r9 and outside.
   - The VM scripts pass a read-only guard that refuses 20 planted write shapes.
   - Selftest prints `SELFTEST: 113 of 113 PASS` (three runs).
   - 34 mutants each make the selftest FAIL. Every new refusal is covered.
2. **The token never prints.** The VM decodes it in a pipe and prints only aud, oid, tid, expiry and resource. On the Mac, `save` masks any token-shaped text before writing. `tokencheck` exits 9 on a token. Proved on synthetic tokens: 3 cases, 0 leaks.
3. **Leading hypothesis, from source only. D2 measures it.**
   - The boot runs `dpkg -i` (boot.sh `:250`).
   - The package's postinst runs `systemctl enable --now azbridge` (packager `DebPackageCreator.cs:85`, master; `InstallService` true at `azbridge.csproj:124`).
   - The config secret is written only afterwards (`:252`). `enable --now` (`:256`) does not restart a running service.
   - azbridge reads its config once, at start (`ServiceLauncher.cs:34-52`).
   - So the running process likely holds the package default: `LogLevel : ERROR` and an empty RemoteForward. That gives active, silent, no listener.
   - The VM's boot.sh equals main's `8d6878eb...` (checked in X142's stage template).
   - `vmcheck`'s ORDER line plus `AZB-CONNECTIONS: 0` yields `VERDICT: CAUSE STALE PROCESS`.
4. **azbridge v0.16.1 supports signing in without a key.** It uses DefaultAzureCredential for `https://relay.azure.net/.default` (`RemoteForwardBridge.cs:81-84`, `Host.cs:38-47`).

## FACTS RE-MEASURED (instrument; control)
- **Origin.** gh GET at 18:41: main is `ee89ecfd`, there are 0 open PRs, and the repo is private (true).
- **Lanes.** `.tools` has 0 entries for `x144|b2341` (control: 1). Panes: only `%0 tuesday`. pgrep rc 1. X140 and X141 are READY; X142 and X143 are STOPPED.
- **Real-file proofs.**
  - `realimport.txt`: import, gate and ids run over X143's real lane into the drafter's scratch. Results: `IMPORT: OK 2 files ... 2 by pin` and `GATE: OPEN (...)`. X143's files are unchanged.
  - `realjudge.txt`: lagcheck parses X143's real hyco answers.
- **Version on the VM.** azbridge v0.16.1 (X132's records). The package sha256 `193f1bca...` matches the parameters.
- **Model.** Line 17 of the routing table is `claude-opus-5-5`. Routing rows: C3 line 93, G1 line 108.
- **Name scan** (underscore-aware): 0 hits (control: 1). Card ids in the kit: 0.

## D-DECISIONS
- D1: reads only. The tool has no write entry.
- D2: no boundary probe. X143's 17:40 proof stands.
- D3: the token is read on the VM, five fields only.
- D4: a higher log level is a write (secret plus restart). It is named, not run.
- D5: the two listener reads are at least 300 s apart, with D2 to D4 done in between.
- D6: the gate now also requires X143 to have ended and the X144 pane.
- D7: judge FAILs are recorded as evidence. They are not STOPs.

## Q-QUESTIONS FOR TUESDAY (defaults)
- **Q1, scope:** reads only. Any restart or LogLevel change goes in the next kit.
- **Q2, boundary probe:** none.
- **Q3, token read on the VM:** yes.
- **Q4, gate:** G1 on Opus.
- **Q5, names:** X144 and b2341. READY at Step 0 + 90 min.
- **S9:** HELD. The kit opens nothing, whatever the 18:08 root-key ruling says.

## CHAIN INPUTS
The table is in the kit. Every input exists or comes from an earlier step.

## UNMEASURED / NEVER RUN
- Every Azure entry, every run-command, and the real login.
- The scripts' real output on Ubuntu. Keys that are missing read UNREAD.
- The 4096-byte run-command output limit.
- The postinst at packager version 0.1.226 (that repo lists 0 tags). The VM's MAINT lines read the real one.

## OUTSIDE-THE-FENCES DISCLOSURE
- I ran no az and made no Azure call. `gh` was used for GET only.
- I read X143's lane read-only. This included `whatif/stage/main.json` and `parameters.json`. From the parameters I printed only the azbridge keys and the key names, never the lab address.
- I copied X143's two hyco answers and its two import files into my scratch.
- The output of one large Bash run spilled to a tool-results file under `4_Credentials/.claude`. I did not open it.
