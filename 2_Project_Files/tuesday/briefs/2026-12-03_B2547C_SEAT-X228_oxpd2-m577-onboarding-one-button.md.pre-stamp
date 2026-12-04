From Tuesday (Datasec coordinator seat), Datasec / OXPd_2. **Your STATUS file is the channel and the wrap** (no mail, nothing on the board). A question is a last line `STOPPED: NEEDS TUESDAY <one question>`. **Anything the product owner must do is a line `NEEDS KAM: <one sentence>` in STATUS; Tuesday cards it; you never message him.** **Other seats share this machine: a STATUS, a lane or an `owner.txt` naming another B-number is NOT yours.** Every file and folder of yours carries `X228`, `x228` or `b2547c`. Marks as kit B2532A (seat X218): MEASURED (sidecar `.measured`; scratch `<d>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s371/d2547`), DERIVED, RELAYED, UNMEASURED, PREDICTED. **NEVER RUN = every device write of this kit with a server target:** no button has been registered on any device (`BACKLOG.md` item 284, "no button has been registered on a device", RELAYED via B2545 section 2), and no sign-in agent has pointed at our server. A result differing from a PREDICTED line is a FINDING, never a reason to retry. Drafted 2026-12-03 by a read-only drafter (Opus) for Tuesday s371 (commission B2547, D3); the drafter's first `date` printed `Thu  3 Dec 2026 15:59:36 AEDT`. **What the drafter RAN:** `gh api -X GET` on the origin (the lab's README, the onboarding README, `ServerHost.cs`, `AgentRoute.cs`, `SignInRoutes.cs`, `PanelRoutes.cs`, `PanelPaths.cs`, `SuiteHostOptions.cs` at main `7618be4a`); `grep -n` over them and over `BACKLOG.md`; `shasum`. **The drafter sent the printer nothing.**

# BRIEF B2547C | SEAT-X228: OXPd D3, THE FIRST ONBOARDING RUN ON THE M577 IN ONBOARDING'S ORDER, BY THE LAB'S OWN WRITES: THE CA (FOUND PRESENT FROM B2547B), NO SIGN-IN AGENT (THE PRODUCT OWNER'S 2026-12-03 RULING b: THE SERVER ISSUES THE CREDENTIALED AGENT, KIT B2558 SEAT X233, AFTER THIS KIT), ONE READ OF THE DEVICE'S SIGN-IN AGENT LIST, ONE TOP-LEVEL BUTTON POINTING AT OUR PANEL ENTRY, WITH BACKLOG ITEM 284'S FIVE BUTTON-MANAGER DIFFERENCES CARRIED; THE LAB'S AZBRIDGE UP WHILE THE PRODUCT OWNER LOOKS AT THE PANEL AND TAPS THE BUTTON ONCE. NO PAGE, NO AZURE, NO REPOSITORY WRITE.

**STARTABLE ONCE kits B2547A (seat X226: the server at main, its agent route) and B2547B (seat X227: the name and the TLS path, the mock root in the store) are READY, Tuesday stamps, and Stamp S7 names the product owner's window. AMENDED by `2026-12-03_B2558_X228_ADDENDUM.md` (A1 and K2 removed; R-AG added).**

**What this kit can and cannot show (read before the steps).** **This kit registers NO sign-in agent (amended 2026-12-03 under the product owner's ruling b, "Server issues it, as designed").** At OXPd main `86a7a2f1` the credentialed run has an entry point: the server's operator verb `oxpd1-onboard-agent` (`src/Datasec.Suite.Onboarding/README.md:87` `## The credentialed run (internal; the server's operator verb)`, MEASURED by `grep -n`; this kit's earlier pointer to `:87` "no entry point" was true at `7618be4a` only). That run refuses a device that lists ANY other sign-in agent (`RefusedForeignAgent`, README `:69` O3, in a dry run too) and gives no credential to an agent the device already lists (`:96` C2). An uncredentialed test agent left by this kit would therefore block the credentialed agent of kit B2558 until undone. So this kit writes the CA (if absent) and the button only, reads the agent list once (R-AG, Step 5) as kit B2558's independent precondition, and the product owner's Sign In press (K2) moves to kit B2558.

## THE PLACES AND VALUES
`<project>`, `<mac>`, the printer, the azbridge recipe, THE SECRET and the tools: exactly kit B2547B's (`2026-12-03_B2547B_SEAT-X227_oxpd2-m577-to-azure-server-tls.md`, sections THE PLACES AND VALUES, THE AZBRIDGE RECIPE, THE TOOLS, THE SECRET), with the lane `<project>/.tools/b2547c-x228` and labels `x228-*`. STATUS `<project>/1_Project_Definition/Briefs/2026-12-03_B2547C_X228_STATUS.md`. Host `https://printsuite.mock.datasec-rd.com` = `<H>`.
- (`<AGENT-SERVICE>` and `<PROMPT-PAGE>` are not written by this kit after the amendment; kit B2558's agent names them.)
- `<BUTTON-TARGET>` = `<H>/panel/entry` (`src/Datasec.Suite.Server/Panel/PanelRoutes.cs:36` `EntryPath`, mapped as a POST at `ServerHost.cs:194`, MEASURED). Whether the M577 opens a button's target by POST with the UI context header our entry reads (`PanelRoutes.cs:45` `UiContextHeader = "OXPd.UIContextId"`) is UNMEASURED (Q3).
- `<BUTTON-ID>`: ONE NEW UUID from `/usr/bin/uuidgen` at Step 6, lower-cased, printed into STATUS.
- Name: button title `Datasec X228` (1 to 100 UTF-16 code units, lab README `:80` to `:82`, MEASURED).

## BACKLOG ITEM 284'S FIVE DIFFERENCES (`BACKLOG.md` item 284, MEASURED by `sed -n` at drafting; each carried or recorded)
1. WS-Addressing August 2004: every run carries `--addressing 2004` (as X191 and X218 did, RELAYED).
2. An icon: the lab sends none (no `--button-` icon option at main: lab README `:76` to `:82`, MEASURED). **Recorded:** whether the button shows blank or is refused (the product owner's look, K1). A refusal is a FINDING; adding an icon is a code lane.
3. The endpoint path: the lab uses the fixed path (`Oxpd1Client.cs` line 100, RELAYED from item 284). **Recorded:** R01's printed service lines into STATUS; a UIConfiguration path in them that differs from the fixed one is a FINDING (whether `oxpd1 read` prints the discovery tree's UIConfiguration resource: UNMEASURED).
4. Basic at once: the lab sends Basic on the first request (item 284 point 4). **Recorded:** a 401 at the read before a write (exit 6) is a FINDING named as this point, never a retry.
5. Position 1: no `--button-position` (the lab's default is 1: README `:76` to `:77`, "and `--button-position` when not 1", MEASURED).

## THE WORK
0. **Step 0 and STATUS-NOW** (B2547B's form): REFUSE checks first; FIRST line `PROGRESS B2547C-X228: PENDING` within 5 minutes; S3's answers in their words; target READY = Step 0 + 120 minutes; HARD STOP = S6.
1. **PRIOR-WORK CHECK and setup.** Over every `*STATUS.md` in `Briefs/`: files holding `RegisterTopLevelButton` AND `--execute` AND `printsuite` (case-blind, controls each alone at least 1 or named 0 with the control that fired): 0, or STOP. The tools by sha256; `envsecret.py --shape` OK; clone at S2; the lab built (B2547B Step 1's two heavy jobs with `B2547C seat X228`). `lsof -nP -iTCP:443 -sTCP:LISTEN` prints nothing.
2. **T0 and R01** as B2547B Steps 3 and 4 (pins PREDICTED NEWPIN2 `436488252755208c399c5b3fedc9db026804bc889e664dfb32c5d98138911fac`, RELAYED). R01's output whole into STATUS (difference 3).
3. **AZ1 up** (label `azb1`), the self-check `curl ... --cacert '<ROOT>' '<H>/health'` prints `ok` (else STOP).
4. **C1, the CA (onboarding's first item):** `ImportCaCertificate --certificate '<ROOT>'` dry, then executed ONCE. PREDICTED (B2547B kept it): `the certificate is already in the device's CA store`, exit 0, nothing written. `applied Yes` instead: recorded (B2547B's CA was gone) and its undo owed.
5. **R-AG, the device's sign-in agent list (a READ; A1 REMOVED by the amendment):** ONE `oxpd1 read 192.168.8.157` through `lab_run_env2.py` (label `r-ag`) with the same `--run @RUN@ --credentials-file @CRED@`, pins and `--addressing 2004` as Step 4's C1 run, plus `--read GetAuthenticationAgentRecords`. Record its `answer:` line whole in STATUS and the count `<n>` of agent records in it, by program (`len(re.findall(r'<(?:\w+:)?AuthenticationAgentRecord[\s>/]', answer))`; control: the same count over the line `<x><AuthenticationAgentRecord><id>1</id></AuthenticationAgentRecord></x>` prints 1). PREDICTED `<n>` = 0 (the last read, 2026-11-24, answered the empty `<GetAuthenticationAgentRecordsResult ... />`, RELAYED `Briefs/2026-11-24_B2044_STATUS.md:124`). `<n>` above 0 is a FINDING for Tuesday, never a reason to write: every listed agent stays (no `UnregisterSignInAgent` in this kit), and kit B2558 cannot start (its credentialed run refuses a foreign agent). Exit 6 (password refused): STOP (one attempt of five spent; never re-run).
6. **B1, the button:** dry run `... --write RegisterTopLevelButton --button-id <BUTTON-ID> --button-title 'Datasec X228' --button-target '<BUTTON-TARGET>'` (undo line into STATUS), then `--execute`, ONE call. PREDICTED `Answered 200 applied Yes`, `undo owed ...`, and the read after naming whether the id is listed ("may return before the new button ... has become manifest", lab README `:142` to `:143`, MEASURED). Any refusal: the fault whole, a FINDING (difference 2, 3 or 4 named if it fits), no retry.
7. **K1, the product owner's look (NEEDS KAM, azbridge up, at most 30 minutes from Step 3; K2 MOVED to kit B2558).** Write the NEEDS KAM line K1 below into STATUS with the clock from `date`, then wait for Tuesday's relay of his answer by re-reading `<project>/1_Project_Definition/Briefs/2026-12-03_B2547C_X228_ANSWER-1.md` every 3 minutes (Tuesday writes it); count the azbridge log's `LocalForwardBridgeConnectionStart` lines before and after (the printer's calls to our server). No answer within 30 minutes of Step 3: record `K1 NOT ANSWERED`, go on.
8. **AZ1 down** (B2547B's stop, checks and keychain move).
9. **Keep or undo (D1, Q2).** Default: the button STAYS for the product owner's own testing and D4; its printed undo goes into STATUS as `UNDO OWED (kept by design)`; `oxpd1 undo-owed '<lane>/session'` lists it. Undo now only if S3's Q2 = b: B1's undo, ONE call, read back.
10. **STATUS sections:** Step 0 | Q-ANSWERS | PRIOR WORK | THE TOOLS | BUILD | T0 | R01 (difference 3) | AZ1 | C1 | R-AG | B1 | K1 | CONNECTIONS | AZ1 DOWN | KEYCHAINS | UNDO-OWED | THE FIVE DIFFERENCES (each: carried, recorded or a finding) | NEEDS KAM | DEVIATIONS | NOT RUN | FOR RECORDS | FOR TUESDAY. **LAST LINE, EXACTLY one of:** `READY B2547C-X228: ca <ALREADY|TAKEN|word> | agent skipped (Q-P8) | agents <n> | button <word> listed <yes|no|unknown> <BUTTON-ID first 8> | panel <what K1 saw|NOT ANSWERED> | conn <n> | kept, undo owed <n> | azbridge stopped` | `STOPPED: NEEDS TUESDAY <one question>` | `BLOCKED: <reason>` | `HANDOVER B2547C-X228: next <step> | done <steps>`.
11. **CONTEXT BAND:** at about 75%, azbridge stopped and every printed undo named, write `<project>/1_Project_Definition/Briefs/2026-12-03_B2547C_X228_HANDOVER.md`, last line `HANDOVER B2547C-X228: next <step> | done <steps>`.

## THE NEEDS-KAM LINES (in these words; the window is Stamp S7's, PREDICTED Friday 2026-12-04 afternoon)
- K1: `NEEDS KAM (by <date + 30 min>): please look at your M577's home screen now: is there a button named "Datasec X228"? If so, tap it once and tell us in a few words what the screen shows (a page, an error, nothing).`
- (K2 moved to kit B2558, word for word, after its credentialed agent is on the device.)
- N1 (only if T0 cannot print): B2547B's N1.

## THE READING
| Seen | Meaning (Tuesday's, not the seat's to decide) |
|---|---|
| B1 `applied Yes`, the button listed, K1 sees the button | registration works with the lab's client at main (item 284's run recorded) |
| K1's tap: connections counted at azbridge after the tap | the device opened our panel target by name over the path B2547B proved |
| K1's tap shows an error page from our server | the target's method or header (Q3) is the next code question |
| R-AG `<n>` above 0 | an agent another party (or an earlier run) left: kit B2558 cannot start; Tuesday's |

## PARTITION
**Yours:** `<lane>/**`; `Briefs/2026-12-03_B2547C_X228_*`; on the printer C1 (if not present), B1 and its undo if Q2 = b, and ONE read of the agent list (R-AG); NO sign-in agent write of any kind; one listener on `<mac>:443`. **NOT yours:** every repository path (the credential entry point is a code lane, not this kit); Azure; the X191 CA, the network identity, the Test service, the sign-in method setting and every other printer setting; the X219 library paths and the B2544 kits' paths (no path in common, DERIVED). **Order:** after B2547A and B2547B READY; no other device seat beside it.

## STANDING LINES AND HOLDS
As kit B2547B's, word for word, plus: at most ONE executed write each of C1, B1 (and each undo once); no `RegisterSignInAgent` and no `UnregisterSignInAgent`; no Print-URI; no page; no `EnableTestService`; no write to the printer's sign-in method or any EWS page. **No history.md entry, even at wrap: STATUS only.**

## REFUSE AT ONCE
A slot unfilled or last line not `READ-WHOLE-BY-TUESDAY: DONE ...`; S3 not answering Q1 to Q3 in words; B2547A's or B2547B's last line not `READY ...`; B2547B's line not holding `ca kept` (unless S3's Q2 for B2547B was b); `<lane>` exists; a device seat or azbridge live (a `Datasec/OXPd2-X232` or `Datasec/OXPd2-X233` pane among them); S6 passed; S7 names no window.

## Questions with defaults
- **Q1 (STOP-CLASS): the credential. ANSWERED by the amendment** (Tuesday's Q-P8 under the product owner's 2026-12-03 ruling b): this kit writes NO sign-in agent (A1 removed) and asks no Sign In (K2 moved to kit B2558); the credentialed agent is kit B2558's, run after this kit. S3 states it in words.
- **Q2 (STOP-CLASS): keep or undo.** Default **a**: the button stays (undo owed, named) for the product owner's tests. **b**: undo it at the end.
- **Q3 (STOP-CLASS): the button's target.** Default **a**: `<H>/panel/entry` (the server's entry, a POST). **b**: `<H>/panel/apps` (a GET page, `PanelPaths.cs`: `Apps = "/panel/apps"`, MEASURED).
- Q4: MOVED to kit B2558 with K2 (unchanged there: recorded; choosing our agent as the sign-in method is a later kit).
- Q5: gate. Default: none; Tuesday reads STATUS whole and relays K1/K2.

## Stamp
- (S1) STAMP (STAMPED, time AEDT, date, by seat; read whole; grant rows 18 and 25 re-printed): ____
- (S2) STATE AT THE STAMP (origin main = BASE; B2547A's and B2547B's READY lines; panes; the lane absent): ____
- (S3) Q-ANSWERS (Q1, Q2, Q3 IN WORDS; Q4, Q5): ____
- (S4) LAUNCH WINDOW (daytime, inside S7): ____
- (S5) PORT AND MODEL RECEIPT (443 on `<mac>`; `claude-opus-5-5`, `models_latest.json` line 17; Opus by OXPd `CLAUDE.md:7`): ____
- (S6) HARD STOP (READY = Step 0 + 120 min; azbridge stopped and undos named first): ____
- (S7) THE PRODUCT OWNER'S WINDOW (the card's answer: day and hours he can look at the panel): ____
**Launch (Tuesday), after the Stamp:** `bash /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/launch_when_cool.sh Datasec/OXPd2-X228 "CLAUDE_CONFIG_DIR=/Volumes/Datasec_DEV/TUESDAY/4_Credentials/.claude BRIEF_SEAT_LEVEL=opus bash '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/brief_seat.sh' '/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2' '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-03_B2547C_SEAT-X228_oxpd2-m577-onboarding-one-button.md'"`

READ-WHOLE-BY-TUESDAY: ____
