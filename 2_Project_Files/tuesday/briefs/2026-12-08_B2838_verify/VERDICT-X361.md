# VERDICT G2 round 1, seat X361 (kit B2821C, OXPd O6 closed-port cell)

STATUS last line checked: `READY B2821C-X361: 18764fb4330e5b1a526114d4e5af9b0c59e50795` (matches HEAD). No security-shaped finding.
HEAD 18764fb on b2821c/x361-closed-port-cell; main by GET still 36cfa7e3; compare GET: ahead 1, behind 0, one file DeviceAuthCellTests.cs.

## Answers
1. Tests-only: YES. One path (tests/Datasec.Suite.Adapters.Oxpd2.Tests/DeviceAuthCellTests.cs), 52 insertions, 7 deletions; nothing under src. Stays on G2.
2. The -7 lines (git diff, whole): (a) class summary line "DA01 to DA18" -> "DA01 to DA19" (reworded). (b) the 1-line summary of ClosedPort replaced by a longer one. (c) the 5 body lines of ClosedPort (new TcpListener port 0, Start, read port, Stop, return) replaced by the candidate loop. No assertion in any landed cell is weakened, renamed or removed. DA15 text (:331-:335, still asserts DeviceAuthError.TransportFailed) is byte-unchanged; DA01-DA18 untouched.
3. The new cell: DA19 (:458 area) asserts the helper's port is in 1024..32767, that 500 port-0 loopback listeners never receive it, and that a TcpListener can still bind it. The closed-port behaviour itself is asserted by DA15 (:331-:335) against the helper. Can it fail: yes. Product-side, the closed-port mapping is DeviceTokenClient.cs:297-303 (SecureConnectionError -> TlsFailed, any other HttpRequestException -> TransportFailed): a change mapping refused connects to TlsFailed reds DA15. Helper-side, reverting ClosedPort to the port-0 body returns a port that is >= 32768 on Linux (32768-60999) and >= 49152 on Windows/macOS, so DA19's InRange(…,1024,32767) reds by the code's logic. The seat's one mutant (mEphemeralClosedPort, base body restored) is reported red on DA19 with Actual 58905 (STATUS Step 4): consistent with that logic. NOT RE-RUN by me (read only).
4. NO_PROXY: scoped as ANSWER-1 ruled. STATUS D2 says it was given to heavy.py for the probe job only; it appears nowhere in the diff or repository text. The product client sets UseProxy = false (DeviceTokenClient.cs:75), so the cell cannot pass or fail through a proxy. Other-reason passes: DNS is not in play (IP literal 127.0.0.1); the cell needs a HttpRequestException that is not SecureConnectionError, so a refused connect gives it, and the port is bind-verified free just before use. Residual (Minor/Info, below): any other non-TLS transport error would also pass DA15; unchanged from base.
5. Added lines checked by grep and by reading: no secret, no real address (only 127.0.0.1 and the named test ports 631, 7627, 8443), no B-number, seat id or name. Commit message the same. Author and committer identity on the commit: the repo's configured one.
6. Hosted by GET on 18764fb: check runs linux, windows, rules, secret-scan all completed/success (run 48053279518). Job logs: linux total 5859, failed 0, skipped 4, 0 Warning(s); windows total 5859, failed 0, skipped 21, 0 Warning(s). 5859 = main's 5858 + DA19. Hosted logs do not list passing test names, so DA19 running on each leg is derived from the +1 total.

## FOUND
- Info, DeviceAuthCellTests.cs:458-474 (DA19), instrument: reading. The "no port-0 listener is given it" half is a 500-draw sample; the guarantee is the range assertion plus the ephemeral-range fact (derived, not measured on the runners; hosted run green on both legs).
- Info, DeviceAuthCellTests.cs:634-654 (ClosedPort), instrument: reading. A runner with a dynamic range configured below 32768 could still hand a candidate to a port-0 listener; the kit's Stamp names this as outside the frame and DA19 would red it. After a bind-check the port is free until DA15 connects (small window, only a non-test process could take it).
- Info, DA19 :468-472: `taker` is not in a using/finally; if Start throws the cell reds anyway and nothing leaks. No action.
- No Blocker, Major or Minor.

## TESTED
Read whole: kit, drafter report path named (not needed beyond the kit's WHY), STATUS, ANSWER-1, BACKLOG item 419 (:3291), full git diff in the seat's clone (read-only git), DA15, DeviceTokenClient.cs:70-80 and :290-306, ClosedPort callers (only DA15 and DA19). GET: main sha, compare, check runs, run jobs, two job logs' totals.
## NOT TESTED
No build or test run, no mutant re-run, no CodeQL (hosted PR does it), DA19 per-leg pass names not visible.
## HOW
git -C (log, diff, grep, show) on the clone; `gh api -X GET` with the project's GH_CONFIG_DIR; no writes elsewhere.

GATE B2838-X361: GO
