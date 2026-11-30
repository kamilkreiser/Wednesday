DRAFTER REPORT B2324 (kit SEAT-X139, OXPd server tests hang capture), for Tuesday s348. Drafter: Opus, read-only toward the project. First `date` Mon 30 Nov 2026 12:02:50 AEDT. Scratch `<d>` = /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s348/d2324.

## Written
- Kit: /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-11-30_B2324_SEAT-X139_oxpd2-server-tests-hang-capture.md (9 stamp slots, S1 to S8 and READ-WHOLE).
- Sidecar: the same path plus `.measured`.
- Seat tools (READ and COPY only): <d>/seat-tools/ (9 files; `heavy.py` is Tuesday's to place, Stamp S8).

## STARTABLE: YES, once stamped
Red first and control are MEASURED (Linux arm64 container, the step cut from the changed ci.yml, run as the runner runs it):
- control (unplanted): `total: 3480`, `failed: 0`, `TEST-STEP: dotnet test rc 0, bound 480 s; diagnostic files 30, with a Finished line 30; long-running reports 0`, 47 s, no process left.
- red (ONE planted sync-hung cell): `TEST-STEP: dotnet test rc 124 ...; with a Finished line 29; long-running reports 6`, ONE `STILL RUNNING OR SLOW: '...PlantedHangTests.P02_sync_hang_on_an_event_never_set' elapsed 00:07:00`, ONE `NOT FINISHED:` = the Server assembly's file, no `total:` line, step rc 1 at 480 s, no process left.
- fingerprint: one line moves (REVIEWED_WORKFLOW -> 471607d4...); unittest 117 OK; RULES clean 889; control (new workflow, old constant) FAILED (failures=1).

## Deviations from the commission (source beats the brief)
1. "the three fingerprint lines": the source moves ONE. The step is outside the secret-scan and rules jobs, so their fingerprints are unchanged (recomputed `equal True`); setting them would turn their own cases red. Kit D3.
2. BASE's hosted numbers cannot come from main's own run (fc6910ab's linux run is the cancelled one). They are read on d558e07f (PR 91's head, the same tree 9188f7f2), where hosted3.py prints `FAIL 1 (a job name twice among the check runs)`: that head has a push run and a PR run. Every other row is OK. Your branch has only a push run, so its head is PREDICTED to PASS.
3. The heavy runner prints `rc 0` for every container job: ctr2324.sh ends with its own echo. The verdict is the `STEP rc` and `BUILD rc` lines. The kit says so in Step 4.

## Not measured (UNMEASURED or NEVER RUN)
- The red path on the hosted ubuntu-latest x64 runner (its awk, its timeout, whether a test host there leaves the TERM/KILL process group). Only the green path is proved by the branch run (L1, L8).
- The KILL path (rc 137). The plant ended at TERM (L3).
- An async hang, a hang outside any cell, and a starved process under THIS step. These are RELAYED from the diagnosis's runs (L2).
- A red test run (rc 2) through the new step, and a green run with no diag files. Both are covered by reading only (L4).
- clone.py, run_step.py, hosted3.py --wait, and proof2324.py on a real log of the new step. The proof was tested on BASE's real logs (FAIL, as expected) and on a synthetic log (PASS, control 4 of 4).
- The windows job (unchanged, Q1). No mutants are frozen (BLUF 5).

## Found while drafting (for Tuesday)
- BACKLOG owed items 137 and 164 (open) are the macOS form of a Server-tests hang under `dotnet test`: in three samples one thread-pool worker is blocked in Monitor_Enter_Slowpath via a reflection invoke, with the main thread in Monitor_Wait. Item 138 (closed) is an old runner leaving the test host orphaned. Diagnosis B2310 does not cite them (its two hits of "137" are exit codes). If the linux hang has the same shape, the blocked worker sits inside a synchronously invoked test method. That is the planted shape this step names (DERIVED).
- xunit's first long-running report of a hung cell came at 00:02:00 with `--long-running 60`, then one each minute. So a cell that starts hanging in the last ~2 minutes before the bound shows only as its assembly's NOT FINISHED file (L7).
- If pull request 92 lands first, the paths are disjoint. MAIN MOVES rebases, re-runs the build and control, and re-reads the totals (PR 92's kit predicts 3484 and 890).

## STOP-CLASS questions (S4 answers in words), with defaults
- Q1: linux only. Default a: the windows test step is unchanged (timeout under Git Bash and the diag files on windows are UNMEASURED). b: both legs (a re-draft).
- Q2: the seat runs four Linux containers through the shared heavy runner (image by digest, --pull never, --network none, --rm), passing DOCKER_HOST as a K=V because the runner resets HOME. Default a: yes, as the drafter measured. b: no seat containers. The red first is then the drafter's, RELAYED, and the seat's evidence is the hosted green run only.

## Other questions (defaults assumed in the kit)
Q3 bound 480 s, report at 60 s. Q4 the green path prints, it does not judge. Q5 no uploaded artifact. Q6 gate G2: the drafter found no reason for G1 (CI only, no product, test or rule code). Q7 names, window (READY at Step 0 + 120), MAIN MOVES on PR 92.

## Fences kept
Read-only toward !CODING (git read verbs, `ls`, `grep`, `sed -n` of BACKLOG.md and the kits). `gh api -X GET` only, under the OXPd GH_CONFIG_DIR. Every clone, commit, build and container stayed in <d>. Containers: one at a time, load1 under 18 checked before each (1.88, 3.43, 3.38, 3.74), --network none, no image pull. The heavy runner ran with a private lock root (HEAVY_LOCK_ROOT=<d>/locks), so no project lock folder was written. No host dotnet, no az, no Jira, no mail, no board, no PR. Nothing was deleted: the plant was moved to <d>/_quarantine/plant/. No stderr was discarded and no cd was used.
