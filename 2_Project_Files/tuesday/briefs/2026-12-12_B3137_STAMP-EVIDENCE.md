# STAMP EVIDENCE B3137 (verifier, read-only) for kit B3136B (seat X500, OXPd PART C)

Clocks from `date` in the same command: first read 12:17:30, last 12:20:35 AEDT Sat 2026-12-12. Model claude-opus-5-5. GitHub: `gh api -X GET` only, under OXPd_2's GH_CONFIG_DIR. No az, azbridge, printer, mail, board or pane action. Nothing written under `!CODING`. Scratch: `/private/tmp/claude-501/s/257596174301/scratchpad/b3137/`. All rows MEASURED by me now unless marked.

## BLUF
- **DO NOT STAMP AS CUT: the tool's gate shuts with X465's pane open, and X465's pane WILL be open on Sunday.** `pc3136.py:115` NEVER_BESIDE includes `Datasec/OXPd2-X465`. `gate_check` (`:497-506`) runs in `T gate`, `T login` and every `T run` that is not an `after` entry (`:514`, `:564`, `:641`), and it exits 7 `GATE: SHUT a pane never allowed beside runs`. `tmux list-panes` at 12:19:46 shows `%2363 Datasec/OXPd2-X465` alive, holding in W1 (one background sleep to 12:45 Sun, X465 STATUS:116). So on Sunday at about 10:30, Step 2 `T gate` fails. The selftest enshrines this: "GATE SHUT beside X465" (`:1055`). The kit's own HOLDS forbids only X465's FORWARDER (`-L ... lab-to-server`), and X465's S4 expects a PART C seat to run while it waits. Fix: re-cut the tool, dropping X465 from NEVER_BESIDE and keeping the `-L`/`lab-to-server` refusal; fix S4 to match. This needs a re-pin and a re-selftest.
- **Grant lines moved.** Lines 19, 21 and 23 are now two Secuura/WEDNESDAY grants and the licence row. The three OXPd rows the kit means are now at **20, 22 and 24**, shifted by Tuesday's commit f6587f2647 (11:59:23, one row inserted at line 9). The kit's S1 label says "lines 19, 21, 23", so a seat reading those lines would trip REFUSE bullet 6. None of the three is SPENT, DEAD or past its date. The M577 row (now line 24) covers a registration WRITE ("configure ... without a per-action ask (CA, sign-in agents, ...)").
- Minor: the card's stored `ruled_ts` is 12:06:38. The kit says 11:40:55, which is the live-board time RELAYED via NEXT-PICKUP DELTA 2687. The label and detail match word for word.
- Minor: the kit's WHY puts the target as the literal `https://printsuite.mock.datasec-rd.com/...` at `:106-137`. The code requires https, the default port, path `/oxpd1/agents/action` and host = the configured `Suite:HostName`; the literal host comes from the tool (`pc3136.py:120`).
- Pass: all 4 pins match the report; selftest is `SELFTEST: 82 of 82 PASS` with rc 0; `list` matches; the image `ea74931e7177` equals X465's PART A READY; main has not moved; 8 slots; no `READ-WHOLE-BY-TUESDAY:` line; every code citation resolves.

## Job 1: Tool pins (MEASURED 12:17:30-12:17:35)
| File | Bytes now | sha256 now | = report |
|---|---|---|---|
| pc3136.py | 66266 | 3b752e6cb322f44ad54ee138af868fb77ac170e6b8a5dd1cbebdce3a7e06bb0a | yes |
| stamp3136.json | 228 | 20af4b9aaefbe765c8d169271c1661855d4bbf9ee2a41da507a964d6d7e4ca06 | yes |
| dep2339.py | 101777 | d6b09c23fa1fef67ad180ae355ef1367a418074d0c78b4326b1e28a4a5ad4c40 | yes (= tool's DEP_SHA, pc3136.py:51) |
| SELFTEST.txt | 4449 | 3f127245f42f8e47deeb405018dbddc9227987263c6bb14e0f73672cd5f086ec | yes |

- `TMPDIR=<scratch>/b3137 python3 -I -B pc3136.py --selftest`: rc 0, 84 lines; last line `SELFTEST: 82 of 82 PASS`.
- `... list`: rc 0; last line `LIST: 32 entries, 7 write entries (cs, cx, cm, restart, ss, cb, restart-back), 16 refused entries, 9 of 9 scripts on their pins`.
- Both match the report (DRAFTER-REPORT:47).
- Subcommand words are from the tool's header (`pc3136.py:42-43`, `pc3136.py --selftest | list`).
- The briefs folder was unchanged after the runs: all four files still show mtime 12:05.
- `stamp3136.json` whole:
```
{
  "image": "datasec-suite-server:ea74931e7177",
  "agent_file": "/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/1_Project_Definition/Briefs/2026-12-03_B2558_X233_STATUS.md",
  "agent_prefix": "33ece68e",
  "addressing": "2004"
}
```

## Job 2: Image (MEASURED 12:17:39)
- X465 STATUS line 107 (the file has 116 lines, mtime 12:13): `PART A: READY datasec-suite-server:ea74931e7177 | health ok | pages entry 200, apps 403, signin 302, state 200 png 67 | members Suite__UniversalPrint__LabHeldJobs=on added | previous image datasec-suite-server:3a52f970d0bb kept for rollback`
- sha12 `ea74931e7177` = `stamp3136.json` `image`: **YES**.
- X465 is now in PART B: `WORKING: Sat 12 Dec 2026 12:13:33 AEDT W0 done; W1 WAIT FOR START 12:45 Sun 2026-12-13 (one background sleep), no forwarder` (its last line).
- `PATH OPEN` occurs 0 times (`grep -c -i`); control: `PART A` occurs 3 times in the same file.

## Job 3: Behaviour sentences (MEASURED 12:17:45-12:18:30; tree at ea74931e, 1612 entries, not truncated)
Paths: `src/Datasec.Suite.Server/Oxpd1/CardTapWiring.cs`, `src/Datasec.Suite.Server/Oxpd1/Oxpd1RegisterCardReaderVerb.cs`, `src/Datasec.Suite.Adapters.Oxpd1.Agents/Action/Oxpd1CardTriggerHandler.cs`, `deploy/azure/README.md`.

| Citation | Lines printed (abridged to the bearing text) | Verdict |
|---|---|---|
| CardTapWiring.cs:167-187 | 168-169 "Throws when the store holds no response key (the signer reads it here); the host refuses its build by ...SwitchKey"; 171-187 `On(...)` builds `Oxpd1ResponseSigner(keys)` | SUPPORTS |
| RegisterCardReaderVerb.cs:169-172 | `if (!keys.TryGetResponseKey(out byte[]? held) \|\| held is null) { credentials.IssueResponseKey(); }`, inside the `--execute` path, after the dry-run return at :160 | SUPPORTS. The "only" part: code search on main (= ea74931e, job 8) finds `IssueResponseKey` in src only in this verb and its definer `Oxpd1SecurityCredentials.cs`; the rest are tests and a README. |
| :71-72 | `oxpd1-register-card-reader --serial <key> --action-target <https> --addressing <2004\|2005> [--execute]` | SUPPORTS |
| :88 | `TryOptions(args, ["--serial", "--action-target", "--addressing"], ["--execute"], ...)` | SUPPORTS |
| :106-137 | https, default port, no userinfo/query/fragment, length up to 256, `AbsolutePath == Oxpd1ActionRoute.Path` (ActionRoute.cs:25 `"/oxpd1/agents/action"`); host must equal the configured `SuiteHostOptions...HostName` (:121, :134) | DIFFERS (slightly): the code fixes the path and requires host = the server's configured HostName. The literal `printsuite.mock.datasec-rd.com` is not in these lines; it is `pc3136.py:120 HOST`. The kit's sentence holds only if the lab's Suite:HostName is that name, which is UNMEASURED by me. `cs`'s dry run would refuse `action target` otherwise, before any write. |
| :152-163 | dry: `PLAN register-security-agent`, `PLAN register-action-agent`, Undo(...), `DRY RUN: nothing sent`; execute: `Undo(...)` first (:163) | SUPPORTS |
| :209-211 | `case Oxpd1Applied.Yes: Line(output, Verb + ": registered"); return Done;` (Verb = `"oxpd1-register-card-reader"`, :56) | SUPPORTS |
| :241-245 | `UNDO unregister-action-agent <actionId>`, `UNDO unregister-security-agent <securityId>` | SUPPORTS (two lines, action first) |
| :49-50 | "No line holds a serial, a client id, a secret, a token, an address, a path or a device fault code" (doc comment) | SUPPORTS (as the code's own claim; the UNDO lines hold agent GUIDs, which this list does not cover) |
| CardTapWiring.cs:23-24 | "The key of the id of the authentication agent a reserve names." `AgentIdKey = "Suite:Oxpd1:CardTapAgentId"` | SUPPORTS |
| Oxpd1CardTriggerHandler.cs:359 | `return new Oxpd1ActionAnswer([Oxpd1ActionOperations.ReserveAuthenticationContext(agentId)]);` (agentId = ctor `authenticationAgentId`, :81, :113) | SUPPORTS |
| deploy/azure/README.md:33-35 | "443 and 9400-9599 to the private endpoint subnet ..., then 443 to the service tags ..., then 443 to `Internet`, then `deny-all-outbound` at priority 4096" | SUPPORTS (nuance: 9400-9599 is allowed only to the private-endpoint subnet) |
| X233 STATUS:51, :113, :199 (local) | :51 `AGENT-ID 33ece68e-1b3a-42d6-a1fa-93bda4ad0abf (name Datasec X233 agent)`; :113 ONE `RegisterSignInAgent` of that agent; :199 kept on the M577 | SUPPORTS (:183 gives its service `.../oxpd1/agents/authentication`) |
| X232 STATUS:219, :393 (local) | :219 azbridge-config new version "+ LocalForward 127.0.0.1:7627 -> lab-to-site"; :393 the device entry host 127.0.0.1, SOAP port 7627 | SUPPORTS (`7627 bound`: :318 `azbridge restarted with 7627 bound`) |

- WAY BACK has no file:line citations. Its agent names match the code's constants: "Datasec card reader security agent" / "Datasec card reader action agent" at Verb.cs:64, :66.
- THE TOOL section has no repo citations.
- Unresolved citations: none. `history.md:611` sits in Questions, outside the three sections, and was not checked.

## Job 4: Slots and last line (MEASURED 12:18:37)
- `/usr/bin/grep -c -E '_''_''_''_'` gives **8** (rc 0); expected 8.
- Control in the same file: `^- \(S[0-9]\)` occurs 8 times.
- `wc -c`: 14605. The file has 0 non-ASCII bytes.
- `tail -n 1`: `- (S8) MODEL (and launch name): ____`
- No line begins `READ-WHOLE-BY-TUESDAY:` (count 0, rc 1). This is ABSENT, as expected before the stamp.

## Job 5: Who decided (MEASURED 12:18:41)
The grep finds lines 1, 8, 48, 55 and 64. Only line 8 carries a card id: `datasec-oxpd-sunday-cardtap-needs-registration-1212`.
- `decision_queue.sh show` rc 0; decisions.json gives: `client_project = "Datasec/OXPd"`, `status = ruled`, `ruled_choice = a`, `ruled_ts = 2026-12-12T12:06:38+11:00`, card ts 11:31:40.
- **Label:** the card's `[a] Build step C today, run it Sunday morning` = the kit's "Build step C today, run it Sunday morning". **Matches word for word.**
- **Detail:** the card's "...it runs Sunday before 12:45 only if ready by Saturday 10pm and the lab reaches the printer. Otherwise card tap is not live Sunday and I tell you on the board before the window." equals the kit's quote, which starts at "runs". **Matches.**
- **Clock:** the kit's `11:40:55` is not the store's `ruled_ts` (12:06:38). 11:40:55 is the live-board time per NEXT-PICKUP-TUESDAY.md:85 (DELTA 2687: "live board 11:40:55 ... ruled in the store"), RELAYED. DIFFERS on the clock only; mark it RELAYED or cite both.
- The other lines found: line 1 and line 48 are role words ("product owner"); line 55 is "not ruled" (Q-C5); line 64 is the S6 slot. None of them carries a card id.

## Job 6: Grant rows (MEASURED 12:19:00; EXPIRING-GRANTS.md 170 lines, mtime 11:59)
**Rows at the kit's lines now (wrong rows):**
- **L19** `| **WEDNESDAY: close, merge and archive, and clear the Secuura board, RENEWED; every Kintsugi deploy is its own card first** | Kam, live board 2026-12-07 09:50:55 view=wednesday, card `secuura-grants-`. EXPIRES: **END OF SUNDAY 2026-12-13**.
- **L21** `| **WEDNESDAY: CLOSE ON MERGE for 2 weeks (Secuura): merged and gated work goes to Done without waiting for Kintsugi** | Kam, live board 2026-11-30 21:32:55 view=wednesday, card `secuura-lift-rules-tw`. EXPIRES: **END OF MONDAY 2026-12-14**.
- **L23** `| **TUESDAY: licence purchases for the OXPd test environment are approved (Kam buys once the link and preference are on the board)** | Kam, live board 2026-11-27 18:11:28 view=tuesday, verbatim: *"I t`. EXPIRES: "No end stated. Tuesday's reading: the OXPd test environment's licences, for the project."

**Why they moved:** `git show 1be9e87f2b` (10:05, before the insert) has the OXPd rows at 19, 21 and 23 exactly. Commit f6587f2647 (11:59:23, "grants row for the shared Windows helper") added 1 line, now line 9, which pushed each of them down by one.

**Rows PART C needs, found by content:**
- **L24** (was 23), the M577 printer grant: "TUESDAY: the M577 is ours for the OXPd project: install, provision and configure whatever the tests need; it may be wiped afterwards". EXPIRES: "No end stated. Tuesday's reading: for the OXPd project's duration". Not SPENT, not DEAD, not past its date. **It covers a REGISTRATION WRITE, not only reads:** "Agents may install, provision and configure on the M577 without a per-action ask (CA, sign-in agents, apps, ...)". This is DERIVED: registering a security agent and an action agent is configuration of the same class as the sign-in agents. X465's kit Q-5 states the same reading ("Grant line 23 ... covers it", by its old number). Also live: L28 (set-up of the M577 for the OXPd tests, no end; C-72 still bars firmware, wipe and reset).
- **L20** (was 19), OXPd EMULATED CLIENT ENVIRONMENT (datasec-rd): EXPIRES "No date given by Kam. Re-ask on Friday 2027-01-15". Live.
- **L22** (was 21), build the OXPd mock client environment, up to A$120 a month, azbridge as the stand-in connector: EXPIRES "No end stated. Tuesday's reading: ... (to 2026-12-24)". Live on Sun 2026-12-13.
- Also relevant: L29 (oxpd2-dev-rg full control by the agent login, no end). Live.

**Action:** S1 must name lines 20, 22 and 24 (or titles only), and the kit's S1 label text "at lines 19, 21, 23" needs the same correction. Otherwise REFUSE bullet 6 fires on a correct state.

## Job 7: REFUSE AT ONCE read as the seat will act (Sun about 10:30, X465 in W1)
Today's readings (MEASURED 12:19:26, Sat, not Sunday):
- `pgrep -fl azbridge`: rc 1, empty.
- `pgrep -fl 'Caskroom/azure-cli'`: rc 1, empty.
- `lsof -nP -iTCP:443 -sTCP:LISTEN`: rc 1, empty.
- Control `pgrep -fl zsh` printed lines (pids 16795, 18460, 22598).
- `<project>/.tools/b3136b-x500`: absent (rc 1); control `.tools/b2807-x349` present.
- No `B3136B`/`X500` file in `<B>` (rc 1).

| Bullet | Fires on a correct state? |
|---|---|
| 4-underscore count not 0 / last line not `READ-WHOLE-BY-TUESDAY: DONE` | No, if the stamp fills all 8 slots and appends that line. The only 4-underscore runs are the 8 slots; line 21's pattern is quote-split. |
| ANSWER-1 has no `GO` / last line `CLOSE` | No, if Tuesday writes GO. ANSWER-1 is not checked here. |
| X465S lacks `PART A: READY datasec-suite-server:<S2 sha12>` | No: line 107 holds it with ea74931e7177. |
| Clock past LATEST START (11:00) or `PATH OPEN` in X465S | No at 10:30. X465 writes PATH OPEN only in W2 at 12:45. |
| Tool off S7 / stamp not S6 | No, if S7 and S6 copy job 1. |
| Grant rows S1 names absent or SPENT/DEAD | **FIRES if S1 keeps lines 19, 21, 23** (now Secuura rows and the licence row). Does not fire at 20, 22, 24. |
| lane/STATUS exists; az or azbridge lines; 443 LISTEN; a pane S4 does not allow | Process probes: no (X465 W1 holds no forwarder; today all empty). **Pane: FIRES if S4 copies the drafter's pre-fill "Never beside: X465"**, because X465's pane `%2363 Datasec/OXPd2-X465` stays alive through W1 (seen 12:19:46). Independent of S4, **the tool's gate refuses it** (`pc3136.py:115`, `:503-506`), so Step 2 `T gate` returns `GATE: SHUT a pane never allowed beside runs: Datasec/OXPd2-X465` (exit 7). |

## Job 8: Main moved? (MEASURED 12:20:10)
- `commits/main` gives `ea74931e7177473824812344cb567f01b5911f17` (#328, 2026-12-12T00:00:24Z).
- `compare/ea74931e...main` gives `identical`, ahead 0, behind 0.
- **Not moved; no commits since.**
- PREDICTED: B3136A's merge (the drafter's estimate is about 16:50 today) moves main before Sunday. That does not change PART C on image ea74931e7177 unless Q-C2 = b (re-image). Re-read at the stamp.

## Job 9: Outside the frame
The gate counts every `pgrep -fl azbridge` line. It refuses any line with ` -L `, any line with `lab-to-server`, any line without `-R lab-to-site:`, and more than one line. Three things on this Mac could look like or interfere with that one `-R lab-to-site` forwarder:

1. **Another seat's azbridge** (an X454-type `-L` forwarder, or another Datasec seat's). The gate shuts on it, and REFUSE bullet 7 refuses at Step 0. COVERED. One edge falls on the safe side: any process whose argv contains "azbridge" (an editor or `tail` on an azbridge path, another pane's shell running a command with the word) also shuts the gate.
2. **X465's own forwarder starting early.** Its `-L ... lab-to-server` is refused by name; selftest `:1052` covers it. COVERED. X465's PANE, though, is refused as well (`:1055`), and that pane is present during W1. That case is the blocker in the BLUF, and it is NOT what the kit's HOLDS intends.
3. **A stale `-R lab-to-site` process** (from a crashed earlier attempt, or an old X232/X233 lane). At Step 0, REFUSE bullet 7 refuses on any azbridge line and on an existing lane. COVERED. After Step 3, the gate checks only the count and the shape, never that the pid is the one recorded at Step 3. If X500's own forwarder died and a stale one of the same shape ran, `need_fwd` would pass. NOT COVERED by the tool; the kit's `ps -p <pid>` exists only at Step 9.
4. **Listeners elsewhere (lab side).** `sitecheck up` accepts `listenerCount >= 1` (`:804`), so a second listener on lab-to-site from another machine would not be caught there. NOT COVERED by sitecheck. Partly covered by `jr`'s leaf-pin check: a wrong target fails REACH before any write.

STAMP-EVIDENCE B3137: DONE
