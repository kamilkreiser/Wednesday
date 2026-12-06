STARTABLE: YES - all 16 edits frozen, two callers changed, 0 STOP-class Questions; it can build beside X309 and X313
READ LIST: 103760 B with the kit (72684 B without it)

# DRAFTER REPORT B2730C (commission B2730, lane C, seat X316, HEAVY slot, gate G1)

Read-only drafter (Opus 5.5) for Tuesday s461. Scratch `<d>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s461/d2730c`.
**Kit:** `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-07_B2730C_SEAT-X316_oxpd2-server-printer-calls-addressing-2004.md` (31076 B, 1 KB over the aim) and its sidecar `.measured`. `stamp_check.py`: rc 0, 48 of 48; 23 of the 48 are paths or command words, and their lines say so. **STOP pairs hashed by program in the last pass: 26 of 26 equal** (7 BASE, 7 AFTER, 12 tools).

## BLUF
- **The defect is real at source.** The sign-out and the scan start name no WS-Addressing version, so they send 2005/08.
- **The fix:** each of the two callers names 2004/08. No setting, no retry, no change of the library's default. Seven files modified, none added; 2 code lines in `src`, the rest comments, README and cells.
- **HP's own library settles the other printers as far as a document can:** `SoapProxy.cs:265-266` says "OXPd services require the "submitted" WS-Addressing from 2004; they don't use WS-Addressing "Final" from 2005". HP's UIConfiguration and Scan clients both derive from that class.
- **Still not measured:** the sign-out and the scan start themselves, on any printer, in either version. The kit forbids the seat to write that they failed or will work.
- **Lane A needs no new setting from this lane.**

## Census of the builders (`<d>/tools/census.py`: 525 C# files of `src`, 7 places, control 3 of 3)
| Place | Changes |
|---|---|
| `Server/Panel/PanelSessionEnder.cs:55` | yes, names 2004/08 |
| `Server/Panel/Oxpd1PanelScanStarter.cs:44` (one client, three calls) | yes, names 2004/08 |
| `Server/Oxpd1/Oxpd1OnboardAgentVerb.cs:275` | no: the operator must pass `--addressing` |
| Lab: `Oxpd1Command.cs:360`, `:885`, `:1418`, `Oxpd1EchoVerb.cs:312` | no: its own `--addressing` option |

## Design options and their cost (Tuesday decides at the stamp: Q-1)
- **(a) the callers name 2004/08: default, built.** A printer that took only 2005/08 would need a code change. None is known.
- **(b) an optional per-device value, default 2004/08.** It needs `PanelDevices.cs`, a rule, cells and the Server README, which X309 changes; so it starts after X309 lands. Nobody needs the setting today.
- **(c) the library's default becomes 2004/08.** Landed cells A01, A02, C07, K01, ZS04 and T03 pin 2005/08.
- **No retry in any option:** an empty 400 does not prove the printer did nothing, and a repeated start could scan twice.

## Tests
- N30 (sign-out POST through the host's ender) and N31 (the starter the host binds, all three calls) compare the header of the request the fake device received with a text written out in the test. The seat first runs them on today's product, where they must be the only two reds. Two mutants then show each cell guards its own caller.
- Landed tests that pin the old version or the options' shape are named in the kit (THE CELLS). None changes under (a).

## Prior work found
- `history.md:448` and `2026-11-24_B2044_STATUS.md:103-105`: the M577 read, 400 in 2005/08 and 200 in 2004/08. Line 171 of that STATUS already said a later lane may want the defaults changed.
- `history.md:433`, and the STATUS files of X228, X277 and X308: other M577 calls in 2004/08 answered 200, among them calls of the same two services as these.
- BACKLOG.md: lines 645, 684, 953, 2203 and 2429 speak of the switch and its default. No item names these two callers' version: 3 lines name the caller classes, 0 of them hold "addressing".
- The adapter README and the Lab README already state the M577 reading. `Oxpd1ClientOptions.cs:112-113` and `Oxpd1Soap.cs:12-13` did not; both are corrected.

## Beyond the commission's letter (each small, in the diff)
- The `Oxpd1Soap` summary: the same out-of-date claim.
- Adapter README, one false line: "Nothing in the repository calls it yet: the host's sign-out does not." The sign-out does call it.

## Overlap
- X309 (10 files, compare GET at `d679bce5`) and X313 (5 files, its kit and its clone's `git status`): 0 shared with the seven. `mainmoved_x316.py` over X309's head: hits 0, controls FIRED. Neither lane's own main-moved program lists a file of X316's. **X316 can build beside X313.**
- At 08:05:17 main was still `bd6f12b1` with 0 open pull requests. X309's STATUS ended `READY B2721A-X309: d679bce5959d2127216b2ae0a7d2614198a22397`; X313 was in its mutants.

## Stamp checklist items
- **11 (outside the frame):** named in the kit: the calls on a real printer; a printer that takes only 2005/08; the operator's command with `2005`; a future caller that names no version; the guest user and the UI context line.
- **13 (frozen rules against each other), pairs checked:** the two mutants' reds against the suite's 14 cells; the ban on public lines against 2 added code lines (0 hits); check (3)'s unchanged paths against the seven files (0 shared); the cells group leaving `src` unchanged against Step 3's `diff --quiet`; the word scan against the added lines and the message (clean).
- **14 (each REFUSE line on a correct state), values:** slots 8 now, 0 after the stamp; `heads/b2730` 0 (control `heads/b27` 11); lane folder absent; `Briefs/` names 0 (control 2); dotnet 10.0.404; gitleaks 8.30.1; 646 GiB free; `heavy-slots` 2. None fires **if S3 names the live OXPd2 panes** (X309 and X313 at drafting).
- **15 (other lanes by program):** above. **Who can call this with a chosen value:** nothing new is read; the version is a constant.
- **16 (a moved main):** if X309 or X313 lands before the stamp, put the new sha in S2 with its push run's numbers (total + 2, rules + 0). The edits touch no file of either. For `bd6f12b1` (run 47699623335): total 5311, rules 1135, unit 162, floor 162, skipped 4 and 21, guards 48, 46, 49, 47.

## WAIT LINES (the last line of `<project>/1_Project_Definition/Briefs/2026-12-07_B2730C_X316_STATUS.md`, or of the HANDOVER file)
- `READY B2730C-X316: <sha40>`
- `STOPPED: NEEDS TUESDAY <one question>` (the only mid-run hand-back; key the waiter on the prefix `STOPPED: NEEDS TUESDAY`)
- `BLOCKED: <reason>`
- `HANDOVER B2730C-X316: next <step> | done <steps>`

## Questions (3, none STOP-class; each default is built)
Q-1 the design (default a). Q-2 start now beside X309 and X313, land in any order, before the new server image (default). Q-3 READY by Step 0 + 120 minutes (default).

## Records owed
A new BACKLOG item (the highest number read is 393); `Design/02_architecture.md:250` and `:1345` still say UNMEASURED; the adapter README's "top-level buttons are not run against a device" is out of date.

## Differences between DRAFTER_RULES and the commission
The sidecar and scratch tools are the commission's. DRAFTER_RULES says Sonnet first; the commission and the project's CLAUDE.md line 7 say Opus.

## UNMEASURED / NEVER RUN
- The frozen C# was never compiled, and no cell or mutant has run. Every red, green and hosted total after BASE is predicted.
- `checks_x316.py` ran on a scratch copy only (9 of 9 PASS, 14 of 14 controls; a planted line in `ServerHost.cs` failed checks 1, 3 and 4).

## Outside-the-fences disclosure
- Writes: the kit, its sidecar, this report and `<d>` only. Nothing was written in the OXPd project. GitHub by GET only. No Jira, card store, mail, az, device or host HTTP.
- `<d>/proto/clone` is a scratch repository with trees and no commit. X313's clone was read with `git status` and `git log` (`--no-optional-locks`).
- Many reads were compound commands typed in the call, not one plain command per call as the commission asks. A few sent no output because a hook or the shell refused them, and were re-issued.
- One text search ran over HP's library, with folders named `certificates` and `keys` and `*.pem` and `*.key` files excluded. It ran past two minutes in the background and ended by itself.
