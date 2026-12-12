# DRAFTER REPORT B3136 (Sat 2026-12-12): PART C (card reader registration and the card tap on) and the first-trigger record, for Sunday

Clocks are from `date`: first read 11:42:26, last 12:03 AEDT. Model claude-opus-5-5. GitHub: `gh api -X GET` only, under OXPd_2's own GH_CONFIG_DIR. No az call: only the tool's FAKE az in its own selftest. No printer, no lab VM, no seat launched, no push, mail or board. Nothing written under `!CODING`. Scratch: `/private/tmp/claude-501/s/239360872576/scratchpad/b3136/`.

## BLUF
- **22:00 Sat is reachable for PART C on PART A's image (ea74931e), but NOT, on my measurement, for the first-trigger record to be live on Sunday.**
  - The PART C tool is cut and selftested now: 82 of 82, 2 mutants killed.
  - The record (B3136A) needs build, gate and merge, PREDICTED done by about 17:00. It then needs a **re-image** of the lab to the merge. That re-image needs a re-cut of vm3135 whose "before" state is X465's AFTER values, and those exist only once X465's `PART A: READY` is written (DEPLOY DONE BY 18:00).
  - I did not cut that re-image tool, and it cannot be cut yet. Whether it can be cut and stamped by 22:00 depends on when X465 finishes: PREDICTED tight.
- **The commission's "agent id from the verb's output" cannot be done** (MEASURED).
  - `oxpd1-register-card-reader` prints only two UNDO lines, which name the fresh ACTION and SECURITY agents (`Oxpd1RegisterCardReaderVerb.cs:241-245`).
  - `Suite:Oxpd1:CardTapAgentId` is the AUTHENTICATION agent that a reserve names (`CardTapWiring.cs:23-24`, `Oxpd1CardTriggerHandler.cs:359`).
  - The only recorded authentication agent on the M577 is X233's `33ece68e-1b3a-42d6-a1fa-93bda4ad0abf` (RELAYED: X233 STATUS:51, registered 12-03 and kept by design).
  - The tool's `agentid` reads that id from X233's STATUS file, so it is never typed. MEASURED on the real file: `AGENT: PASS 33ece68e...`.
- **The VM reaches the printer only through the lab relay, in reverse** (RELAYED; the repo text is MEASURED):
  - The server subnet denies all outbound traffic except 443 and 9400-9599 (`deploy/azure/README.md:33-35`).
  - X232 added `LocalForward 127.0.0.1:7627 -> lab-to-site` to the VM's azbridge (X232 STATUS:219, :393).
  - X233 ran a verb through it, with this Mac running `azbridge -R lab-to-site:192.168.8.157:7627`.
  - So PART C runs az **while** an `-R` forwarder runs, which is X233's precedent, not X465's rule. The tool's gate allows exactly that one forwarder and never an `-L`.
  - Whether that path still works today is UNMEASURED. PART C's step 4 (`jr`) measures it read-only. A FAIL there means STOP: card tap is not live.
- **Delivered:**
  - Kit B3136A (seat X499): 14.6 KB, sidecar `.measured`.
  - Kit B3136B (seat X500): 14.6 KB, sidecar `.measured`.
  - `kit-tools-partc/`: pc3136.py, stamp3136.json, dep2339.py, SELFTEST.txt.
  - This report.
  - Both kits: 0 non-ASCII bytes, 8 Stamp slots each. `kit-tools-x465b/` was not touched.

## THE TOOL: `kit-tools-partc/`
| File | Bytes | sha256 |
|---|---|---|
| `pc3136.py` | 66266 | `3b752e6cb322f44ad54ee138af868fb77ac170e6b8a5dd1cbebdce3a7e06bb0a` |
| `stamp3136.json` | 228 | `20af4b9aaefbe765c8d169271c1661855d4bbf9ee2a41da507a964d6d7e4ca06` |
| `dep2339.py` | 101777 | `d6b09c23fa1fef67ad180ae355ef1367a418074d0c78b4326b1e28a4a5ad4c40` (= `.tools/b2807-x349/gate/`) |
| `SELFTEST.txt` | 4449 | `3f127245f42f8e47deeb405018dbddc9227987263c6bb14e0f73672cd5f086ec` |

- **Where it is cut from:**
  - From vm3135's card tap ON mode: the response-key check, the compose program and its way back.
  - Changed for PART C: 18 members, `LabHeldJobs` "on" REQUIRED, only the two tap members added, backup folder `x3136c`, boot.env never written.
  - From X233's `srun2558.py` (`8a8ad297...`; it ran on Azure, READY): the one-off host-network container of the running image, the stop, the 7627 forward check and the runner.
- **Writes**, each done once, in order: `cs` (stop, then a dry run), `cx` (the registration), `cm` (the two members), `restart`.
- **Way back:** `ss` before `cm`; after `cm`, `cb` then `restart-back`.
- **Reads:**
  - `jr`, the REACH check: one TLS handshake to 127.0.0.1:7627, with the leaf's SHA-256 compared to the device entry's pin. No SOAP.
  - `js`, `jc` and `hyco-site`.
  - `jl`, the container log read after the window. It prints only lines in the record's and the route's grammar, and only counts any other line.
- **16 entries refused by name**, among them `up-img`, `upd`, `unregister`, `onboard`, `owned-reader` and `cx-2`.
- **Selftest:** `SELFTEST: 82 of 82 PASS` (rc 0). `LIST: 32 entries, 7 write entries (cs, cx, cm, restart, ss, cb, restart-back), 16 refused entries, 9 of 9 scripts on their pins`.
  - It runs the real compose program, the key check and the log grammar on synthetic files.
  - It runs the whole forward sequence, and a reach-FAIL lane, against a fake az.
- **Mutants**, both killed by a behaviour case:
  - (a) The reach judge accepts a pin mismatch: 79 of 82. Killed by "REACH FAIL on a pin mismatch".
  - (b) The 18-member check removed, re-pinned: 81 of 82. Killed by "the compose program refuses 19 members".
- **NEVER RUN:** any az line, any VM shell script, the forwarder.

## TIMELINE (all PREDICTED unless marked)
**To 22:00 Sat:**

| Step | Length | Ends about |
|---|---|---|
| Tuesday reads and stamps B3136A | 20 min | 12:30 |
| X499: setup and S0 | 35 min | |
| X499: red-first | 15 min | |
| X499: the work | 30 min | |
| X499: 5 mutants | 40 min | |
| X499: the whole run | 25 min | |
| X499: push and hosted | 25 min | READY about 15:40 (X498 precedent: kit stamped 09:23, PR 328 merged 11:00 AEDT, RELAYED) |
| G1 gate | 40 min | 16:20 |
| Merge, head-pinned squash, 8 check-runs | 30 min | 16:50 |
| X465 PART A READY | | by 18:00 (its kit, RELAYED) |
| Re-image re-cut by a drafter (vm3136 from vm3135; OLD := X465 AFTER, base := the merge, lab on, tap off) | 60-75 min after X465 READY | |
| Tuesday stamps the re-cut | 20 min | |

- The re-image is ready by 22:00 only if X465 is READY by about 20:15.
- Stamping B3136B takes 20 minutes, any time after X465 READY.

**To 12:45 Sun:**

| Step | Length | When |
|---|---|---|
| (only with the re-image) PART C0, X440-type deploy steps | about 60 min | 08:30-09:30 |
| PART C (X500): Steps 0-2 | 15 min | |
| PART C: R2 up | 10 min | |
| PART C: reach | 5 min | |
| PART C: store | 3 min | |
| PART C: `cs` | 5 min | |
| PART C: `cx` | 5 min | |
| PART C: `cm` | 5 min | |
| PART C: restart and `jc` | 15 min | |
| PART C: close | 10 min | about 75 min in all |
| LATEST START | | 11:00 |
| No write after | | 12:40 |
| Done by | | 12:43 |
| Tuesday writes `PART C READY` into X465's ANSWER-1 | | before 12:45 |

## QUESTIONS (each with a default)
**Kit B3136B:**
- **Q-C1 Run at all:** (a) only with every gate held by 22:00 and Tuesday's `GO`. Default (a); otherwise the card tap is not live and he is told before 12:45.
- **Q-C2 Image:** (a) ea74931e, PART A's image, with no record; (b) re-image to the B3136A merge. Default (a), unless the re-cut is stamped by 22:00.
- **Q-C3 Agent id:** (a) X233's id, read from its STATUS. Default (a).
  - Whether the M577 still lists it is UNMEASURED. The record does not depend on it.
- **Q-C4 Addressing:** 2004. Default 2004 (RELAYED history.md:611).
- **Q-C5 Owned reader registration:** not run. Default not run. Whether a tap reaches the action route without it is UNMEASURED: C1 measures that.
- **Q-C6 Log read after the window (`jl`):** by X500 on a second launch after X465's last line. Default: only if Q-C2 is (b).

**Kit B3136A:**
- **Q1 When the record line is written:** every HTTPS call while the tap is on. Default as stated.
- **Q2 Scheme words:** the commission's four (Basic, Bearer, none, other). Default those four.
- **Q3 Unpredicted red:** STOP. Default STOP.
- **Q4 Clocks:** PUSH-BY 16:30, READY-BY 17:30, HARD STOP 21:00. Default as proposed.

**For Tuesday:**
- **QT-1 Gate exception:** PART C runs az while an `-R lab-to-site` forwarder runs. Default: allowed, on X233's precedent. The tool still refuses any `-L` forwarder and any X465 pane.
- **QT-2 Universal Print steps 18-21 (X465's sheet):** these may need the same reach, UNMEASURED.
  - `IppPanelPrinter` prints from the server to the device entry's `PrinterUri` (`Panel/PanelPrinter.cs:31`).
  - That URI's host must equal the entry's `Host` (`PanelDevices.cs:146-154`).
  - If the Host is X233's 127.0.0.1, a print needs a VM forward to the printer's IPP port while he walks the steps. X465's window provides only `-L lab-to-server`.
  - Default: Tuesday reads X307's or X232's record of the entry's `PrinterUri` (its form, not its value) before posting steps 18-21.

## STAMP SLOTS I COULD PRE-FILL (Tuesday re-measures)
**B3136B:**
- **S4:** Tuesday's pane and the two KamilsMacStudio shells. Never beside: X465, X440, X454, X464, X233, X232.
- **S5:** LATEST START 11:00, no write after 12:40, DONE BY 12:43, Sun 2026-12-13.
- **S6:** the defaults above. stamp3136.json as installed: image `datasec-suite-server:ea74931e7177`, agent_file X233 STATUS, prefix `33ece68e`, addressing `2004`.
- **S7:** the table and the last lines above.
- **S8:** claude-opus-5-5, `Datasec/OXPd2-X500`.

**B3136A:**
- **S3:** Tuesday's pane only; heavy owner word x499.
- **S4:** Q1-Q4 as above.
- **S5:** claude-opus-5-5, opus security-design row.
- **S6:** the four prefixes (MEASURED 12:01).
- **S7:** the clocks in Q4.
- **S8:** OWNED 3 paths: ActionRoute.cs, Server README.md, Oxpd1CardTapWiringCellTests.cs.

**Both:** S1 and S2 are Tuesday's own.
- B3136A S2: BASE and the hosted3 flags from ea74931e's push run, UNMEASURED by me.
- B3136B S2: X465's READY image line.

DRAFT B3136: DONE
