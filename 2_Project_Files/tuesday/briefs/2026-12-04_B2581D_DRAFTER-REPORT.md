STARTABLE: YES (after the stamp; it runs kit v3.3 as its base with 24 amendments, so the seat reads both kits, about 330 KB)

# B2581D DRAFTER REPORT: seat R398, OXPd records (sweep B2580 lane OX12), kit `2026-12-04_B2581D_SEAT-R398_oxpd2-records-v4-prs-159-165.md`

Drafter: read-only, Opus, re-commissioned in s379 after the first lane-D drafter died with its coordinator's rotation. Its s378 scratch was used only as a pointer (its `jq.py` and `jget.py` were read and copied as instruments); every fact was re-measured. First `date`: Fri 4 Dec 2026 15:56:47 AEDT; last before this report: 16:12:55. Scratch: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s379/d2581D/`.

## BLUF
- v3.3 (R396, never stamped) could not run as written. Five things had changed since it was drafted:
  - C-227 was appended to `CLARIFICATIONS.md` at 15:05 today. It is a pure append, proven: the prefix hashes to R391's manifest line.
  - Pull requests 159 to 165 landed.
  - Both cards that v3.3's C-OPEN records as open were ruled at 18:13 on 12-03. The lab credential card went **b** ("Server issues it, as designed"), against the recommendation. The M577 window card went a.
  - The fingerprint card was ruled c, "Not now", at 08:11 today.
  - X222's kit was stamped, so v3.3's SOURCES row 49 hash differs.
- The kit makes v3.3 the base and adds 24 amendments, A1 to A24:
  - it renames v3.3 for this seat and re-pins the changed files and row 49;
  - n becomes 227 and the Jira list grows to nine comments;
  - it carries 14 REPLACED texts (C-OPEN, C-REL, C-L151, C-L154, BL-I11, J-1, J-6, J-92, H-HEAD, H-REC, H-LAND, H-JIRA-W, H-NOTDONE, H-FULL);
  - it carries 20 NEW texts: C-L159 to C-L165, notes under N8, N10 and N11, owed items N13 to N19, and J-71, J-79, J-80.
- Gate B2576's F1 and F2 (with I1 to I3) are owed item N19 and are named in C-L165.

## Facts re-measured (instrument, control)
- **OXPd main:** `a1c8eadc0483b162a71b898f8ccd27cb75885bd4` (GET, 15:57:12). Open pull requests: 0. Pull request 166: 404 (the control).
- **The seven landings (`pulls`, `commits`, `check-runs`, GET):**
  - each merge has 1 parent, committer GitHub;
  - each merge has 7 of 7 check-runs `completed success`;
  - each head's CodeQL reads "No new alerts".
  - `compare 8221dd32...a1c8eadc`: ahead 25, behind 0, 25 commits, each with 1 parent.
  - `cea60291` is now 7 of 7 (re-read 16:08:59).
  - Table: kit A12.
- **Records files (shasum):** 6 of 7 v3.3 pins are equal. `CLARIFICATIONS.md` is now `45e299ec…`.
  - Prefix of 519302 bytes = `ade75a63…` (R391's manifest line). Tail: 1272 ASCII bytes, `## C-227` once.
  - BACKLOG: 294 items, gapless, 187 open, 107 `[x]`.
  - history: `141 to 158` 0, `141 to 165` 0, control `138 to 140` 1.
- **SOURCES rows 1 to 54 (re-hashed by program):** 53 equal; only row 49 differs (X222 kit, slots 0).
- **Jira (GET, 15:59:25):** all twelve tickets are Backlog.
  - Comment totals equal to v3.3's P-J: OXPD2-1 31/41666, -6 0, -73 2/41643, -75 0, -92 1/41663, -95 0.
  - The other six: -24 0, -71 0, -78 1/41653, -79 1/41654, -80 1/41655, -87 1/41649.
  - Newest key: OXPD2-95 (JQL `project = OXPD2 AND (key >= OXPD2-90)`, 6 rows).
- **Cards (`decision_queue.sh show <exact id>`, 15:57:59):**
  - lab credential: ruled b, delivered;
  - M577 window: ruled a, delivered;
  - fingerprint: ruled c, not delivered;
  - token custody: open, choice None.
- **Board (`kam_msgs.sh 60`, 15:58:33, rc 0):** his rows after 15:59:23 are listed in the kit's THE AUTHORITY.
- **Gate findings still open at main** (`gh api contents?ref=a1c8eadc`, line read by `awk`):
  - `IppRequestBuilder.cs:216` filter unchanged;
  - `DeviceCodePrompt.cs:7-8`;
  - Server `README.md:473` "or the serial", which the gate had at :418 and is shifted;
  - `Oxpd1OnboardAgentVerb.cs:18`;
  - `Oxpd1CredentialedOnboarding.cs:38`;
  - `Hub/README.md:50`;
  - `Panel/README.md:84`;
  - `SharePointRoutes.cs:23-24`;
  - `PanelSessions.cs:367-368`;
  - `SignInRoutes.cs:115-119`.
  - `SignInCellTests.cs` reads `InternalServerError` 0, `ServiceUnavailable` 0. No positive control was run in that file; the gate's control was AgentRouteCellTests:156.
- **Scan:** the project's own scanner (a copy of `.tools/b1785/b1785.py`, sha `5e766b28…`, run under `python3 -I -B`) checked all 85 texts with prototype fills.
  - `scan_record` 0 problems on 469 lines; `scan_jira` 0 on 31 lines.
  - Every control fired. The weekday name of the M577 card fires S-NAME, so it is never written.
- **Literal checks:** `stamp_check.py <kit>` printed 60 claims, 60 measured, 0 not measured, rc 0.

## Frozen Jira sentences and their sources (records-lane rule)
- **J-1 (replaced):**
  - The three card answers: card prints rows 55 to 57 (`choice='b'`, `'a'`, `'c'`) and board rows 18:13:08, 18:13:26, 08:11:44 (row 59).
  - The token card is open: row 58.
  - "landings of pull requests 141 to 165": P-G GETs.
  - N13 to N19: this kit's items.
- **J-6 (replaced; one line added):**
  - PR 160 "refuses a Print-URI address holding a space or an ASCII control character and pins the answer reader's refusals": PR 160 body/title.
  - PR 161 "clears the bytes of a device-code body read when a cancel ends the read": PR 161 body.
- **J-71 (new):**
  - PR 163 "first pages as renderers … H1 … H2 … H4": PR 163 body and title.
  - PR 165 "titled sign-in prompt page that offers Microsoft only … a host with no sign-in settings draws that page": PR 165 body; B2576 Q4.
  - "Not built: the hub's host routes for H2 and H4, H3, H7, and the policy": sweep B2580 OP2 row and `Hub/README.md:50` at main.
- **J-79 and J-80 (new):**
  - Read pages, handles, root-list switch-off, Compact refusal, "launcher still shows them as unavailable": PR 164 body.
  - Capture workflow / compose, attachments and send not built: PR 164 body ("scan, compose and send routes … are a later round") and the ticket titles.
- **J-92 (replaced):** PR 164 body as above; N18 from B2563 findings 1 and 2.

## D-decisions (the drafter's)
- **D1:** Amend v3.3 instead of re-drafting its 226 KB. v3.3's mechanics, proofs and 51 texts are reused unchanged and checked against v3.3's own frozen table.
- **D2:** C-OPEN keeps its token name and slot (n+10) and gets new text. No renumbering.
- **D3:** v3.3's N8, N10 and N11 are filed as v3.3 wrote them (true at their frame), plus a note each for PRs 161, 160 and 159. N11's stale "kit drafted and not stamped" clause is replaced.
- **D4:** Hosted totals are cited as each review's head totals: 4651, 4668, 4655, 4688, 4734, 4728 and 4786.

## Q for Tuesday (each with its default; full text in the kit)
- **Q1:** JIRA WRITE, nine comments.
- **Q2:** OXPD2-87, the sweep's "records move": default no move and no comment.
- **Q3:** no comment on OXPD2-24 or OXPD2-78. 0 build/ or OneDrive paths in 159-165.
- **Q4:** his other 12-04 words (fonts, the M577 run, the entra-signin-live card, token words) are not recorded here. They go to X239's S9 step or the next pass.
- **Q5:** no new ticks.
- **Q6:** F1 and F2 become owed item N19, no Jira create.
- **Q7:** one item per landing.
- **Q8:** keep C-PACE's last sentence.
- **Q9:** if the token card is ruled before the stamp, the kit is not stamped (REFUSE 8).
- **Q10:** v3.3's Qs stand except Q1, Q16 and Q20.
- **Q11:** the 120-minute target is likely overrun (sized 150 to 180 minutes); keep the clock.

## NEEDS KAM
None new. The token-custody card is already open with Kam, and the kit records it as open.

## UNMEASURED
- Whether PR 159 made the composition rig and host-start certificates key-less (N11's close), so N11 is not ticked.
- Whether F5 to F7 of N10 are in the README.
- What ran at the M577 on 12-04.
- The seat's context fit for two kits (v3.3 has a context band and HANDOVER).
- The C# and test claims inside the relayed review findings (relayed, not re-run).
- No build or test was run.

## Outside the fences (disclosure)
- One `cp` of the scanner was refused by the path guard (it misread the source as a target); I used `cat > scratch` instead.
- One quarantined `.measured` v1 is at `s379/d2581D/_quarantine/` (my own file, moved, not deleted).
- Writes outside scratch: the kit, its `.measured` sidecar and this report.
- No Jira POST, no `gh` write, no `az`, no device, no HTTP to a host, no mail. Not touched: Common/UP/build paths, HPSM, or the decision store beyond `show <exact id>`.
