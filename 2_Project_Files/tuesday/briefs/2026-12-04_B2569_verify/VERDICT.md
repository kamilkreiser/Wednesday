# VERDICT B2569: G1 read of OXPd seat X233 (B2558), Sonnet reviewer, read-only

Paths: STATUS = /Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/1_Project_Definition/Briefs/2026-12-03_B2558_X233_STATUS.md ; LANE = /Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/.tools/b2558-x233

## Findings
Blocker: none.
Major: none.

Minor
- M1 STATUS:92 says the server was stopped "about 13:19"; the ledger's sput attempt clock is 13:18:30 (attempt-sput.json). The attempt is recorded before sending, so the stop followed within seconds; wording only. The other write clocks agree (od1 13:19:07, ox 13:19:50, od2 13:20:26, srv-start 13:21:02; R2 log exceptions at 13:19:14, 13:20:05, 13:20:30 sit right after od1, ox, od2).
- M2 STATUS:161-162 and :234 say the 13:39:20-13:40:20 connection "came in the minute the agent was chosen". The only timestamp for the choosing is the board photo time 13:40:15, which is AFTER the connection began (13:39:20). The connection is consistent with the choosing, or with opening the drop-down (his 13:38:36 words, the 13:39:11 read), but the start-to-choice order is unmeasured. It is hedged ("seat's reading, Tuesday's to decide"), so Minor.
- M3 STATUS:234 "Choosing 'Local Device' (the default) produced none": no connection was measured between 13:33:45 and 13:39:20 (log lines 20-29), but 'Local Device' was the page shown, not a chosen action. Reword to "the Sign In page shown 13:35:50 to about 13:39 produced no connection".
- M4 STATUS:1 still reads `PROGRESS B2558-X233: PENDING` while the last line is READY. The kit asks for PENDING as the first line, so not a seat fault, but Tuesday should not read line 1 as state.

Info
- I1 Both measured connections end at about 57-60 s (13:32:48-13:33:45; 13:39:20-13:40:20; AZ1 log lines 20-22 and 29-31), each ending in the TaskCanceled pattern. Possibly a request that never completed (consistent with the blank body), but nothing in the lane measures it. Tuesday's next code question is the server request log for that minute (STATUS:162, :227 say so).
- I2 The agent is listed in the device's Sign In methods but is not its default: recorded at STATUS:225 and :235; the next kit must carry it (kit X228 Q4).
- I3 AZ1 pid 88956 ran 13:23:14 to 13:40:53, listener *:443 guard recorded (STATUS:141-143, 215).

## Ask 1: writes
Five run-command writes once each in order sput, od1, ox, od2, srv-start: LANE/ledger.json lists exactly those five in that order; attempt-*.json each exist once with clocks ascending (13:18:30, 13:19:07, 13:19:50, 13:20:26, 13:21:02). logs/*.cmd: write-class az calls are only the five `vm run-command invoke` (plus reads jd-1, ja-1, js-2); `az group create` (outside) rc 1 as the required boundary probe; no restart, deallocate, delete or docker stop/rm/restart string in any .cmd (checked by /usr/bin/grep -l with positive control: files containing run-command present). One device write: ox.out verb line "Onboarded (executed); agent Written; callback credential Kept", od1/od2 write nothing. No agent removed (od2 shows PresentBefore; UNDO says NOT run). Tool sha256 of LANE/gate/srun2558.py = 8a8ad297f5001d9a0141f7379555da4027b74234b2f50644cd4b5f5fb7587e72 = kit S8 (and dep2339.py d6b09c23... = S8).

## Ask 2: proofs
judged/*.json: state ok f5 yes records 0; put ok; dry ok rc 0 (verb line WouldWrite, od1.out; no agent listed before, matches the empty R-AG); exec ok (verb line Onboarded/Kept, one callback-hash NAME, SERIAL-HASH-MATCH yes in ox.out and js-2.out); after ok rc 10 (PresentBefore); start ok http 401 (ja-1.out AGENT-HTTP 401); site-up listenerCount 1 (ht-1.out), site-down 0 (ht-2.out); result.json line equals kit Step 15. The server's stopped window runs sput to srv-start and srv-start rc 0 with START PASS. Keychains: one each in LANE/_quarantine/keychains/r2/ and azb-k2/ (existence only, never opened), none left elsewhere, no __pycache__ in LANE. Logout: logout rc 0, acct-after rc 1 (LOGGED-OUT).

## Ask 3: secrets and serial
STATUS holds four 64-hex strings (lines 15, 20, 38, 41): tool, kit and azbridge binary file hashes, not a secret and not a callback hash. Every callback-hash line prints `<64 hex, not printed>`. ox.out, js-2.out and sput.out hold 0 64-hex strings (grep -c). Hash prefixes in STATUS are 12 characters of script/file sha256, not credential hashes. The serial itself was not opened by me, so absence of the serial is established by the tool's own SECRET-IN-OUTPUT 0/0 lines and structure only (the serial file is off-limits); no serial was seen.

## Ask 4: K2
AZ1 log (logs/azb-k2.azb.out): listener 0.0.0.0:443 start 02:23:14 UTC; connections start 02:23:18 (self-check), 02:32:48, 02:39:20; failed/closed at 02:23:18, 02:33:45, 02:40:20. +11 gives 13:32:48 and 13:39:20-13:40:20 as STATUS:158-161 say; BEFORE 1, AFTER 3, conn 2 correct (3 starts counted by grep -c). The 13:32:48 connection is 8 s after the 13:32:40 press message and 57 s long, supported. STATUS keeps every photo reading marked "Tuesday's reading ... NOT his words" (:149, :151, :155, :157, :230) and quotes only his own verbatim words at :147, :154, :156 (relayed) and :237-238, matching ANSWER-1 lines 3, 11, 15. Claims beyond measure: which server route answered is explicitly UNMEASURED (:162, :227, :234); "device calling our server through lab-to-server" at :162 is DERIVED from TCP counts and hedged. See M2, M3.

## Ask 5: UNDO and BOARD
UNDO.md is newest-first and complete for all five writes (UnregisterSignInAgent undo for ox with the full agent id, store-record undo for sput noted as no delete verb). BOARD.md has the three run-command lines in write order with costs; STATUS:204-206 adds the two hand lines (R2 about 4 min, AZ1 about 18 min), durations verified against pids (13:18:09-13:22:20; 13:23:14-13:40:53). For the next kit: agent listed but not the default sign-in method; blank body on select; the request-log read; the stale callback-hash record remains if the agent is unregistered.

## FOUND / TESTED / HOW
FOUND: no Blocker or Major; four Minor, three Info.
TESTED: tool sha256; ledger and attempt order and clocks; every .cmd for write or restart verbs; judged/*.json; verb, record, listenerCount and 401 lines in the logs; 64-hex counts; AZ1 log connection arithmetic and timings; keychain move; STATUS against ANSWER-1 for provenance of every reading; UNDO and BOARD.
NOT TESTED: the M577's actual state and the VM (no device, no az); the serial and any secret value (off limits); the 4_Credentials and 3_Access_Keys folders; the server's request log (not in the lane); keychain contents.
HOW: Read tool on the kit, ANSWER-1 and STATUS; /usr/bin/grep -c, -o, -l with positive controls and shasum against the lane files; no write outside this folder, no az.

GATE B2569-X233: GO WITH FINDINGS
