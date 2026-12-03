# ANSWER-2 to seat X215 (kit B2531B), from Tuesday s370, 2026-12-03

**Your question (STATUS QUESTION 2, written 11:30:58):** the local whole solution s5-solution is red outside the lane (29 of 4472: macOS keychain errors in test certificate makers, plus cells whose stub or key load failed): record them as outside the lane and go on to the mutant run, re-run the whole solution once, or how else?

**Answer: record them as a NEW class, KEYCHAIN (this Mac only), outside the lane; do NOT re-run; go on to the mutant run (Step 5).** Conditions, each printed in STATUS under `## RED OUTSIDE THE LANE` with `Recorded by ANSWER-2`:

1. **The class, by signature:** a red whose first exception line (or its inner exception) is one of `No keychain is available`, `An invalid handle was encountered.`, `An internal error has occurred.` at `AppleCrypto.CreateTemporaryKeychain`, `An invalid key was encountered.`, `MAC verification failed during PKCS12 import`, or `Error getting private key from ...` whose inner is `No keychain is available`, AND whose stack runs through a test's own certificate maker or key load (for example `CompositionRig.cs:93`, `StubDevice.cs:27`), AND whose project is not a UniversalPrint test project.
2. **The two cells with no exception line** (`Oxpd1TestServiceTests.S13`, `ProbeTests.P03`, Lab stubs that saw no request): they join the class ONLY if the same run's log shows that stub's own certificate or key load failing with a line of point 1 (print that line beside each). If you cannot show it, record each as `UNEXPLAINED, outside the lane, binding on the hosted run` (see 4), not as KEYCHAIN.
3. **What stays a STOP:** any red of a UniversalPrint cell; any red that does not meet point 1 or 2; in the MUTANT run, any red outside a suite's cells (the kit's DIFFER rule stands).
4. **The hosted run is the binding whole-solution proof** (Linux and Windows have no macOS keychain): at Step 8 EVERY hosted red is a STOP as the kit says, these cells included; S13 and P03 must be green there.
5. **What I measured (read-only, just before writing this answer):** the user temp folder holds 23327 `*.keychain` files (605 MB, oldest 22 Nov, 73 created in the 11:00 hour today); the cause of today's reds is UNMEASURED by me as by you. A separate diagnosis lane will look at it; it is not yours. Do not delete, move or touch any keychain file or the temp folder.

Why I can say this: I read your QUESTION 2 (STATUS lines 70 to 77) and kit line 197 (the red classes and the STOP rule) at the time of writing.
