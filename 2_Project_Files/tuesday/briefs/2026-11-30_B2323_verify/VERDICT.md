GATE B2323: GO WITH FINDINGS @ 6990a21 on main fc6910a

G2 gate reader (Opus, one reader, round 1 of 2 on this class), READ-ONLY. Read 11:54 to about 12:10 AEDT 2026-11-30.
Scratch: /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s348/d2323/. No dotnet run, no write outside the
scratch and this folder; gh api -X GET only; git read verbs only in the seat's clone.
Read whole: the kit (224 lines), the three ANSWERs, the STATUS (485 lines). The sidecar `.measured` (210 lines) is a
literal-provenance index; read as such, nothing in it contradicts what is below.

MIN-CHECKS: 8 (CodeQL, linux, windows, secret-scan, rules, Analyze (python), Analyze (actions), Analyze (csharp))
  read on PR #91 (last merged, head d558e07f, merge commit fc6910ab): 12 check runs, 8 distinct names.

## 1. The diff (MEASURED)
- GitHub: main = fc6910abf5d5acf02ebdc66158ee5bc3e5203f5b (tree 9188f7f2). matching-refs/heads/b2296: one row,
  6990a2158d7bc3af88992b7aa611c2910372b12a. compare main...6990a215: ahead 1, behind 0, merge base fc6910ab,
  7 files (6 modified, 1 added); the one commit's parents [fc6910ab], tree 45a984318e6ff5ba4b4ea2995fd3a105c6c0fe1a
  (the seat's clone prints the same tree). No file under src/Datasec.Suite.UniversalPrint/; no .github change
  (git diff --quiet fc6910ab 6990a215 -- .github rc 0).
- Each file fetched at the head (contents API, raw) and hashed (shasum -a 256) against THE CHANGE's AFTER:
  LabFiles.cs 094063d8... PRESENT (= AFTER); Oxpd1EchoVerb.cs 11f80f40... PRESENT; README.md ad436c99... PRESENT;
  LabPipe.cs ceaa2aab... PRESENT; CloudDeviceTokenHolderTests.cs b2f0c374... PRESENT; RegistrationSupport.cs
  30fbee61... PRESENT; Oxpd1EchoTests.cs fbc25da5... DIFFERENT by exactly ANSWER-1's one string: LAB_OTHER_VALUE once,
  LAB_OTHER_SECRET 0 times, and with the string put back the hash is 292d12ff... = kit AFTER. No compile fix exists.
  So every frozen edit (A1, C1, C2, C3, K1, K2, K3, B1, B2, V1, V2, R1) is present, the only difference being ANSWER-1.
- The same seven at main fc6910ab hash to the kit's BEFORE (6 of 6) and LabPipe.cs is absent (404).
- Pre-rebase commit 12d58a644a40eb13a1232013a9958a14da06e22c: NOT REACHABLE at GitHub (commits API 422, never pushed).
  In the seat's clone (read only): `git diff 12d58a6 6990a215 -- <the three lane folders>` prints nothing (rc 0), and
  the whole-tree patch 12d58a6..6990a215 is byte-identical (cmp rc 0) to b9f496d9..fc6910ab (PR 91's 6 Entra files).
  The rebase changed none of the seven files.

## 2. ReadForEcho (DERIVED by reading at both shas, plus a model run)
- Same exit for every shape: missing file (7), unreadable (7), admin name on any line, before or after the guest line,
  in any case form (ADMIN, admin, Admin: OrdinalIgnoreCase on the text before the first '=' of the RAW line, as before)
  -> 12; first line of the name gives the value; a quoted value (both quote kinds) loses its quotes; empty or "" -> 7;
  a CR line end (TrimEnd('\r') kept); a second line of the same name (first wins, found flag); another name only -> 7;
  a password name that is not a name -> 7 (old Read refused before opening; new opens once for the refusal, as the old
  NameHolding did). An IOException at any line gives (null, null) -> 7 in both.
- Model check (scratch model/eq.py, a Python port of both C# texts, NOT the code): 17730 files (0 to 3 lines over 14
  line kinds, three line ends, two names) give equal (exit, value) in old and new: differ 0; control (admin after the
  value refused by the old code) 1. DERIVED, not a run of the C#.
- One open: in src/Datasec.Suite.Lab/Commands/Oxpd1 at the head, the only CredentialsFile call in Oxpd1EchoVerb.cs is
  :288 (ReadForEcho); CredentialsPath appears there at :15 (the record) and :288 only. File.ReadLines(path) in
  LabFiles.cs: :34 (Read, used by read/write verbs Oxpd1Command.cs:342, :919) and :64 (ReadForEcho). File.Exists
  (LabFiles.cs:53) is a stat, not an open. NameHolding: 0 lines in src and tests. No path of the echo opens the
  file twice.

## 3. E12 and T16
- E12 bound: 20 s from the echo's start (stub started before the window) against a loopback sync echo; per-row time
  UNMEASURED, but the whole Lab assembly passed in 35.0 s (linux) and 36.6 s (windows) hosted for 355 cells, and 52
  to 58 s locally under load1 near 7. A green row turning red needs a 20 s stall; landed probe cells live under 30 s.
  Low risk, not zero.
- T16: CancelAfter(10 s) and a wait that ends on the same token; InRange [9 s, 25 s]; hosted Universal Print assembly
  13.2 s linux, 14.8 s windows (T16 about 10 s of it). Cannot hang: both branches end at the guard.
- T16 uses only landed internals of src/Datasec.Suite.UniversalPrint, read not edited: AfterArrivalCheck
  (CloudDeviceTokenHolder.cs:52), CloudDeviceToken.IsDisposed (CloudDeviceToken.cs:40), InternalsVisibleTo
  (Datasec.Suite.UniversalPrint.csproj:6), and the holder's present outcome (flight unfinished after the throw at
  :303, Retire -> Disposed -> ObjectDisposedException at :122). That reliance IS the pin.

## 4. Red first and mutants (RELAYED from STATUS, checked for consistency)
- Red first ran twice on BASE b9f496d9 (round 1, and round 2 after ANSWER-1): Lab Failed 2, exactly E12 guest and
  other name with the frozen message, guest then admin green; Universal Print rc 124 at the 180 s wall, 0 Total
  lines, 7 long-running lines, 1 distinct name (T16). It was not re-run on fc6910ab; §1 shows the lane paths and the
  patch are unchanged by the rebase, so the evidence carries.
- Mutants 6 of 6 MATCH, 6 of 6 undone equal (twice). Each breaks its own property: mSecondOpen (a second open after
  the read: E12 guest and other name, Failed 2; guest then admin returns early, stays green); mVerbReadsAgain (the
  defect's shape: E12 two rows); mAdminAfterValue (refusal skipped after the value: E04 two rows + E12 guest then
  admin, Failed 3); mCaseSensitive (E04 lower-case row, Failed 1); mNoCellName and mWrongHelper (T16's StartsWith,
  Failed 1 each). The applied hashes start from the AFTER hashes and the undo returns them.

## 5. Hosted run at 6990a215 (MEASURED: check-runs and job logs by GET, --allow-escape-sequences)
- Run 46330832649, attempt 1: linux 141560001495, windows 141560001193, secret-scan 141560001537, rules 141560001807,
  all completed success; no other check run on the branch push (no PR, so no CodeQL yet).
- linux log: `total: 3484` (:417, :422), `failed: 0` (:418), `succeeded: 3480` (:419), `skipped: 4` (:420),
  `0 Warning(s)`/`0 Error(s)` (:298-299), `GUARD: clean (32 files)` (:457). Server.Tests started at :345
  (00:49:10.86Z) and reported at line 383: `.../Datasec.Suite.Server.Tests.dll (net10.0|x64) passed (44s 827ms)`.
  Lab.Tests passed 35s 040ms (:346); UniversalPrint.Tests passed 13s 173ms (:356).
- windows log: total 3484 (:455), failed 0, succeeded 3463, skipped 21, GUARD clean (33 files) (:495); Server.Tests
  passed 50s 881ms (:420).
- On main's hang: this run is ONE more green sample of Datasec.Suite.Server.Tests on hosted linux, nothing more. It
  does not diagnose, reproduce or rule out the silent hang of main fc6910ab (run 46319942231); main's own linux numbers
  stay UNMEASURED (ANSWER-3 limit).

## Findings
- LOW F1 (FOUND by reading LabPipe.cs; TESTED: not run; HOW: DERIVED from POSIX open(2) on a FIFO, an open for
  writing waits for a reader). `LabPipe.ReleaseAsync` and the `FedOnce` writer each open the pipe for writing on a
  pool thread. If no reader ever opens (the echo slow but past its one read, or the echo ending before it reads),
  that open waits forever: the cell is already red (the release returns false after 20 s, or `fed` is false), and a
  pool thread stays blocked in open until the test process ends. Pool threads are background, so this cannot hold
  the executable open (DERIVED, UNMEASURED); on a green row both opens are met. No action for landing; a later
  round could open the release with O_NONBLOCK semantics, or name it as a limit.
- LOW F2 (FOUND by reading T16 against CloudDeviceTokenHolder.cs:285-304; TESTED: not run). Kit D5 says a later
  try/finally fix turns T16's SECOND half red. A fix that completes the flight on a throwing seam makes GetWithin
  return the holder's own exception before the guard, so T16 goes red at its FIRST assertion
  (`Assert.IsType<TimeoutException>`). After such a fix, GetWithin's bound has no cell left that proves it (its one
  proof leans on the defect). The signal is right (a LimitAsserted pin turning red); the later round that fixes the
  holder owes a planted never-answering seam or issuer to keep the bound proved. For the records pass with item 161.
- INFO F3: E12 per-row time is UNMEASURED; margin DERIVED large (section 3). One hosted linux sample green.
- INFO F4: red first and mutants were measured on b9f496d9, not on the landed parent fc6910ab; the rebase is byte
  identical over the lane paths (section 1), so no re-run is owed.
- INFO F5: pr-body.md ends with the repository's attribution line, which holds one non-ASCII character (the robot
  emoji), as PR #91's body does; it does not enter the repository. pr-title.txt, squash-subject.txt and
  squash-body.txt are ASCII. A case-blind scan of all four for B-numbers, seat ids, S-numbers, item numbers, card
  words and the owner's names: 0 lines (control `B2323` counted 1).
- INFO F6: Landing is under Tuesday's own hold (ANSWER-2, ANSWER-3: no OXPd landing while main's linux hang stands).
  A merge's push run on main is exposed to that hang. Nothing deploys (landing.txt step 7).

No HIGH or MEDIUM finding. Code scanning: repository open alerts 0 at this gate; the PR's CodeQL is the first CodeQL on
this code (landing.txt step 4).

Landing texts: pr-title.txt, pr-body.md, squash-subject.txt (#PRNUM), squash-body.txt, landing.txt in this folder.
