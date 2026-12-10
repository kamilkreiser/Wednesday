# VERDICT B3007 (G1 round 2, one reader): X443 words-only fix round on X437, datasecau/OXPd_2

Reader B3007 (claude-opus-5-5). Clock by `date`: Thu 10 Dec 2026 23:43:35 AEDT at start, 23:44:29 AEDT before writing. Subject: branch `b2994a/x437-oxpd-phone-sign-in-server` at `277a23b9c9400d49e0138bd7c553a33b01114848`, parent `a76762cd833206c7e8e7a7d1845348774310b921` (round 1 GO/GO), main `087be3f3ba9b8251d806ed97f546a18bd657afbf`. `S` = `src/Datasec.Suite.Server/`, `SRD` = `S/README.md`.

## Read whole
Commission B3007; VERDICT-X437-A.md and -B.md; kit B3005A (RULES, WORK, Stamp); the seat's STATUS (all WORKING lines, RESULT, READY line).

## Instruments
All in the lane clone `.tools/b3005a-x443/clone` with `git --no-optional-locks` read verbs (`rev-parse`, `log`, `diff`, `show`, `grep`); GitHub by `gh api -X GET` under the project's GH_CONFIG_DIR path. Nothing written in `!CODING`; no build or test run (words only; the seat's and hosted runs stand).

## Q1. Is the diff exactly the kit's four swaps? YES (MEASURED)
- `git rev-parse`: 277a23b9's sole parent is a76762cd; `git log --oneline 087be3f3..277a23b9` = 2 commits (a76762c, 277a23b).
- `git diff --stat a76762cd 277a23b9`: 2 files, `S/Oxpd1/PhoneLinkRoutes.cs` 1+/1-, `SRD` 3+/3-. Changed lines counted: 8 (4 removed, 4 added). Non-ASCII on added lines: 0 (perl count; control with an e-acute fires 1).
- Each added line equals its old line with exactly the kit's OLDn -> NEWn substitution, nothing else changed in it (compared text to kit Rule 1 by reading): SRD 364 OLD1->NEW1; SRD 895 OLD2->NEW2; SRD 896 OLD3->NEW3; PR 37 OLD4->NEW4. The PR change is inside a `///` summary comment: no code token, no test, no reply changed.
- Commit author/committer kamil.kreiser@datasec.com.au both; body equals the kit's frozen 12-line message.

The diff:
```
diff --git a/src/Datasec.Suite.Server/Oxpd1/PhoneLinkRoutes.cs b/src/Datasec.Suite.Server/Oxpd1/PhoneLinkRoutes.cs
index 8c10916..423d13b 100644
@@ -34,7 +34,7 @@ namespace Datasec.Suite.Server.Oxpd1;
-/// that held it: a later callback of the same state that finds it Matching is 400 with no body and no cookie, and
+/// that held it: a racing callback of the same state that finds it Matching is 400 with no body and no cookie, and
diff --git a/src/Datasec.Suite.Server/README.md b/src/Datasec.Suite.Server/README.md
index 2c69fa3..0c3728b 100644
@@ -361,7 +361,7 @@
-  nothing made), each dropped after three minutes idle (the broker session's own idle time), swept at every lookup. A
+  nothing made), each dropped after three minutes idle (the broker session's own idle time when the panel's own sign-ins made the session; one opened by the agent's token rests on the agent's broker session of 330 seconds), swept at every lookup. A
@@ -892,8 +892,8 @@
-  the user scans again. The broker session the upload needs idles out on the same three minutes (the panel's sign-ins give the broker the panel session's idle time), so
-  the host cannot store such an upload even if it kept the scan. Once an upload has begun, the panel session's idle time
+  the user scans again. For a panel session made by the panel's own sign-ins, the broker session the upload needs idles out on the same three minutes (those sign-ins give the broker the panel session's idle time), so
+  the host cannot store such an upload even if it kept the scan; a panel session opened by `POST /panel/entry` with the agent's (token, device) pair rests on the agent's broker session of 330 seconds, so there the scan's three minutes alone forget it. Once an upload has begun, the panel session's idle time
```
Blob ids 0c3728b (SRD) and 423d13b (PR) agree with the kit's Rule 2 hashes by prefix.

## Q2. Verdict A Minor-1 met? YES (MEASURED by `git show 277a23b9:<path>`)
- `S/Oxpd1/PanelSignIn.cs:391` and `S/Oxpd1/PanelPhoneSignIn.cs:798`: `broker.SignIn(new SessionKey(device, Oxpd1, "panel-"+...), ..., PanelSessions.IdleTimeout, tokens)`; `S/Panel/PanelSessions.cs:30` `IdleTimeout = TimeSpan.FromMinutes(3)`. So on the panel's own sign-ins the broker idles at three minutes: NEW1's first half and NEW2 are true.
- `S/Panel/PanelRoutes.cs:115` `new SessionHandle(token)`, `:118` `broker.GetTokenAsync(handle, device!)`, `:126` `sessions.Open(handle, device!)`: the entry session rests on whatever broker session the token names. `S/Oxpd1/AgentHandlers.cs:86` `FromSeconds(330)`, used at `:138` `_broker.SignIn(..., IdleTimeout, tokens)`. NEW1's second half and NEW3 are true.
- **Attack: any other maker of panel sessions or broker sessions?** `git grep` at 277a23b9 over `src` for `sessions.Open(` / `broker.SignIn(` / `_broker.SignIn(` / `PanelSessions.IdleTimeout`: exactly the three `Open` sites (PanelSignIn 406, PanelPhoneSignIn 814, PanelRoutes 126) and broker SignIn sites PanelSignIn 391, PanelPhoneSignIn 798, AgentHandlers 138, plus `src/Datasec.Suite.SignIn/SignInActor.cs:394` (`_idleTimeout` from options). `SignInActor` is named only in its own file and its own README (`git grep -c`), never constructed in the server, so no third idle reaches a panel session. The panel's `panel-` handles are never given to a device (the cookie carries the panel id), so a `/panel/entry` token in practice names the agent's session. Two paths, both now described.
- **Attack: does the agent broker session idle or end differently from what the README says?** Broker idle resets on a successful `GetTokenAsync`, `GetNewTokenAsync` or `Touch` (`src/Datasec.Suite.Sessions/README.md:51-52`). 330 s > 180 s, so on the entry path the panel session (and with it the scan) is forgotten by its three minutes before the broker's idle can bite: "there the scan's three minutes alone forget it" is true for the idle cause. The broker session can also END on that path by device sign-out (`AgentHandlers.cs:117-121`) or by a sign-in on open replacing it (SRD 284-288); the README covers those already (SRD 892 "until the broker session ends ... or sign-out", and the 502 clause after NEW3). Not contradicted.
- **Attack: does anything else forget the scan first?** SRD 376-378 (unchanged): a scan is forgotten when its panel session is no longer live (signed out, refused by the broker, or idle past three minutes). On the entry path a broker refusal before 180 s also forgets it, which "alone" could be read against; the sentence is scoped to the idle times (the paragraph's subject), and 376-378 states the other causes. Info-1 below, not a defect.
- `PanelSessions.cs:29` summary "the panel's own sign-ins give the broker the same idle time" is true and unchanged.

## Q3. Verdict A Info-1 met? YES (MEASURED)
`S/Oxpd1/PhoneLinkRoutes.cs:37` now "a racing callback of the same state". Code at 277a23b9 `:154` `link.TryHold(..., out bool took)`, `:155-160` `if (held == Matching && !took)` 400 and return before `Set-Cookie` (`:162`) and `signIn.Cancel` (`:171`). Only a callback that passed `FindAway` while the link was Away reaches here (round 1 A and B, `PhoneLink.cs:221-229` HoldsState needs Away); a sequential later callback misses `FindAway` and goes to the agent callback. "Racing" is true. The inline comment at `:157` ("Another callback of this state holds the code") is also true.

## Q4. New false or stale sentence in the README? NONE found (MEASURED)
`git show 277a23b9:SRD` (954 lines) grepped `-i -E 'three minutes|330|idle'`, every hit read in context: 223-224 (agent, 330 s, true by AgentHandlers 86); 282 (sign-in on open, three minutes, true by PanelSignIn 391); 364 (Q2); 376-378 (scan forget, three minutes, true); 884 (idle-out never calls the device, unchanged); 892 (panel cookie until broker ends / panel idle three minutes / sign-out, true on both paths); 893-896 (Q2). No hit names 330 or three minutes for the wrong path.

## Q5. Hosted (READ, not re-run)
- `.tools/b3005a-x443/logs/hosted3-277a23b9.out` tail: `HOSTED 277a23b9c9400d49e0138bd7c553a33b01114848: PASS` then a final `exit 0` line (the wrapper's exit code; the PASS line is the last line hosted3 itself wrote). STATUS records run 48546153129: linux and windows total 6256, failed 0, skipped 4 / 21; rules `RULES: clean (1217 files)`; unit 162 floor 162.
- GET `commits/277a23b9.../check-runs`: total 4; secret-scan, windows, rules, linux each `completed success`, head_sha 277a23b9.
- GET matching-refs `heads/b2994a`: one ref, at 277a23b9. GET main: 087be3f3 (unmoved). Open PRs: 0.

## Findings
- Blocker: none. Major: none. Minor: none.
- **Info-1 (DERIVED).** SRD 896 "there the scan's three minutes alone forget it" speaks of idle only; on the entry path a broker refusal or a device sign-out can also forget the scan sooner (stated at SRD 376-378 and 892). Accurate in its paragraph; no change needed.
- **Info-2 (MEASURED).** The hosted log's last line is `exit 0`, one line after `HOSTED ...: PASS`; the commission's "ends PASS" is met by the last hosted3 line.
- **Info-3 (from STATUS, records only).** The seat's Step 3 plant overwrote the tracked `S/Oxpd1/PhoneLink.cs` and restored it from HEAD; the commit's diff touches only SRD and PR (Q1), so nothing reached the branch. Round 1's records notes stand: 462 does not close by its own text (value still 330 s), 463 has no cell.

## FOUND / TESTED / NOT TESTED / HOW
- FOUND: Info-1 to Info-3.
- TESTED: diff, parent, author, message; the code lines named in Q2 and Q3 at 277a23b9; all `sessions.Open` and broker `SignIn` sites by `git grep`; README grep of every idle/330/three-minutes hit; hosted log tail; check-runs, refs, main, open PRs by GET.
- NOT TESTED: no build or test (words only; seat local 1268/0 and hosted 6256/0 stand); nothing on a printer, phone or tenant.
- HOW: read verbs only; nothing written outside this file.

## PR BODY
**Title:** Phone sign-in server: the number goes only to the callback that held the code; a refused code frees its pending sign-in

**Body:**
Hardens the phone sign-in by link on the server side. No reply to a single, ordinary sign-in changes.

- `PhoneLink.TryHold` gains a per-call result (`took`), true only when this call moved the link from Away to Matching. The callback route uses it: when two callbacks of the same state race past the lookup, only the one that held the code is shown the number. The racing one gets 400 with no body and no cookie, and cancels nothing; a later callback that no longer finds the link is answered as before. The three-argument form stays.
- `PanelPhoneSignIn.TryPick` reads the link's state once, through `Pick`, so a callback cannot land between a state read and the pick. A link still live or awaiting its callback is Waiting, unchanged.
- `EntraSignIn.CompleteAsync` drops the started sign-in before it refuses a code outside its rule (InvalidArgument, nothing sent). A refused code no longer holds one of the 64 pending places for 10 minutes. This covers both the phone and the panel callback routes.
- The sign-in agent's idle timeout stays 330 s; its comment records that the lab M577 reads 180 s (210 s by the same rule).
- The server README gives the panel session its real idle time of three minutes and names both panel-session paths: a panel session made by the panel's own sign-ins (sign-in on open, phone sign-in) rests on a broker session of the same three minutes, so a late scan upload could not be stored there anyway; one opened by `POST /panel/entry` with the agent's token rests on the agent's broker session of 330 s, so there the scan's three minutes alone forget it. The `PhoneLinkRoutes` summary says the 400 goes to a racing callback.

Tests (+6 Server, +1 Entra):
- C27: no host name means a proven start answers 503 with no entry.
- C28: no host name means the QR of a held link is 404 with no body.
- PL11: two racing callbacks get 200 then 400, and the sign-in is still pending.
- PL12, rows unknown and full: a pending-bound's worth of refused Sign in posts starts no Microsoft sign-in, and a live link is then spent.
- M14: a held code with a space draws the refused end and frees the pending sign-in.
- E30: InvalidArgument frees the started sign-in, so the same state is then unknown.

Each new cell was shown to fail against a mutant of the code it guards. The README and summary wording changes no code, test or reply.

Follow-ups, not in this change:
- The idle timeout should follow the device's own reading.
- A cell for the pick's single read needs a seam.

VERDICT B3007: GO
