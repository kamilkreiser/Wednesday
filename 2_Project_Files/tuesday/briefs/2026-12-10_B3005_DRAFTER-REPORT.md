STARTABLE: YES after the stamp (kit B3005A, seat X443). It is a words-only round on X437's a76762cd, and main is still 087be3f3.

# B3005 DRAFTER REPORT: OXPd_2 X443, the X437 words-only fix round

Drafter B3005 (claude-opus-5-5), Thu 2026-12-10. My first `date` read after reading the commission was 23:13:18 AEDT and my last was 23:17:29 AEDT. The commission file was absent at my first look (23:13:08); I started over once Tuesday said it had been rewritten, and nothing from before that counts.

I wrote three files:
- the kit `2026-12-10_B3005A_SEAT-X443_oxpd-x437-readme-fix-round.md` (9189 B);
- its `.measured` sidecar (11 of 11 claims measured; `stamp_check.py` rc 0 in launch mode, and rc 0 in stamp mode with `STAMP_CHECK_REPO` set to the X437 lane clone at a76762cd);
- this report.

My scratch folder is `/private/tmp/claude-501/s/134979776364/scratchpad/b3005/`: `proto/` holds the prototype files, `tools/words_fix.py` is the prototype edit program, and `tools/words.py` is a copy of the `<src>` scanner.

## BLUF
- The kit freezes four exact text replacements, OLD1 to OLD4. OLD1 to OLD3 are in `src/Datasec.Suite.Server/README.md` (lines 364, 895 and 896) and OLD4 is in `Oxpd1/PhoneLinkRoutes.cs:37`.
- It freezes the blob shas the edits must produce: README `0c3728bf53...` and PhoneLinkRoutes `423d13b19e...`. These come from a round trip of the kit's own text, so any copying slip shows up as a different blob and is a STOP.
- The 12-line commit message is frozen whole, with its sha256 `29f5aaad...`.
- Checks:
  - build with 0 warnings;
  - Server.Tests with total 1268 and 0 failed;
  - `RULES: clean (1217 files)`;
  - words.py, the X4nn pattern and the non-ASCII count, as in X437's Step 5;
  - the hosted run with `--total 6256 --rules 1217`.
- There is no whole-solution run (Q1) and no Entra.Tests run.
- The gate after this is G1 round 2, with one reader.

## The fix list as drafted (each item beside its verdict line)
- **(i) A Minor-1.**
  - The README now says that a panel session made by the panel's own sign-ins has the three-minute broker idle time: `PanelSignIn.cs:391` and `PanelPhoneSignIn.cs:798` pass `PanelSessions.IdleTimeout`, and `PanelSessions.cs:30` sets it with `FromMinutes(3)`.
  - It says that a panel session opened by `POST /panel/entry` with the agent's (token, device) pair rests on the agent's 330-second broker session. In `PanelRoutes.cs`, line 115 builds `new SessionHandle(token)` and line 126 calls `sessions.Open(handle, device!)`; the agent's session comes from `AgentHandlers.cs:86` `FromSeconds(330)`, used at `:138`.
  - At 895-896 the README says that for the agent-token path, the scan's three minutes alone forget the upload. This is true by README 893-894: an open scan is bound to the panel session's three minutes until its upload begins.
- **(ii) A Info-1.** `PR:37` changes "a later callback" to "a racing callback". Nothing else changes.
- Every cited line was printed by `git show a76762cd:<path> | awk` between 23:13 and 23:15. The kit's WHY section carries each one.

## Facts re-measured (instrument, then control)
- **Refs and PRs** (`gh api -X GET` under OXPd_2's GH_CONFIG_DIR, 23:13:42):
  - `matching-refs/heads/b2994a` returns one ref, `b2994a/x437-oxpd-phone-sign-in-server` = a76762cd833206c7e8e7a7d1845348774310b921.
  - main = 087be3f3ba9b8251d806ed97f546a18bd657afbf.
  - PRs with that head (state all): 0. Open PRs: 0.
  - `heads/b3005`: 0. Control `heads/b2836`: 4.
- **Blobs** (`ls-tree`):
  - At a76762cd: README 2c69fa316b, PhoneLinkRoutes 8c10916d5c.
  - At 087be3f3: 45d97ab875 and 5d1fc9829f, the X437 kit's BASE values, which is the control.
- **Counts at a76762cd.** Each OLD appears once in its file. A positive control in the same file, `three minutes`, counts 6. The round trip from the kit text gives the Rule 2 blobs.
- **Line count.** The README stays at 954 lines; `wc -l` before and after is 954 and 954.
- **Prototype checks** on the message and the 4 added lines:
  - words.py prints `WORDS: clean (2 files)` with rc=0, and `--control` prints `CONTROL FIRED: 13 of 13`.
  - The X4nn pattern counts 0 and 0; control `_X437_` counts 1.
  - Non-ASCII bytes: 0 in the added lines, the message and the whole edited README.
  - The new README wording contains no word the scanner bans.
- **No test reads README text.** `git grep README` over tests, build and the yml files: no test holds the README text the edit changes, so no test breaks. The control is that the same grep finds other README mentions (several Tests files).
- **Hosted numbers for a76762cd** (run 48540214309, from the X437 lane logs `hosted_a76762cd`):
  - `total: 6256` appears twice in the linux log;
  - skipped 4 (linux) and 21 (windows);
  - GUARD 48 and 49;
  - `UNIT-TEST FLOOR: ran 162, floor 162`;
  - `RULES: clean (1217 files)`;
  - `hosted3.out` ends with `HOSTED a76762cd...: PASS`.
- **Tracked files.** `ls-tree -r a76762cd | wc -l` gives 1217, and this round adds no file.
- **Other.** `<lane>` `.tools/b3005a-x443` is absent. Names containing `x443` in `<briefs>`: 0 (control `x437`: 3). heavy-slots reads 2. dotnet is 10.0.404. The `<src>` tool sha256 first-16 values equal B2994A's S6.

## Chain inputs (step: input, and where it comes from)
| Step | Input | Source |
|---|---|---|
| 0 | the kit, the Stamp, `<src>` shas | the stamp |
| 1 | `<lane>`, tools, clone, branch, owned list | made in Step 1 from origin |
| 1a | message file | frozen in the kit |
| 2 | the OLD/NEW block and the blob shas | the kit, applied to the Step 1 checkout |
| 3 | the staged 2 files and `build/repo_rules.py` | Step 2, and a76762cd |
| 4 | the message and the added lines | Steps 1a and 2 |
| 5 | the commit | Steps 3 and 4; hosted numbers come from S2 or from a moved main's push run |

## Read list (`wc -c`)
- The kit: 9189 B.
- `<project>/CLAUDE.md` whole: 12166 B.
- Ranges at a76762cd, 9269 B in total:
  - README 220-226, 250-266, 360-366 and 888-898;
  - PhoneLinkRoutes 30-45 and 145-172;
  - AgentHandlers 80-87 and 136-139;
  - PanelSignIn 388-392;
  - PanelPhoneSignIn 795-799;
  - PanelSessions 28-31;
  - PanelRoutes 114-126.
- **Total 30624 B**, under the 60 KB cap. `stamp_check` in stamp mode counts the ranged files whole as an upper bound (272542 B) and passes them under rule (a).

## D-decisions
- **D1.** The fix is four exact replacements checked by blob sha, not prose instructions. Words cannot drift, and the seat never composes text of its own.
- **D2.** The README text uses "330 seconds", the README's own form at line 224, not "330 s". It also leaves README 282, 377 and 892 alone: each is true for both paths, and the commission's list is closed.
- **D3.** The message carries the same Co-Authored-By trailer as a76762cd's message.
- **D4.** The owned list is `diff a76762cd HEAD`, exactly `M` of the 2 files. The plant is `S/Oxpd1/PhoneLink.cs`, one of X437's own paths.
- **D5.** If main has moved, the seat rebases and pushes with `--force-with-lease` pinned to a76762cd. Both commits then get new shas, and G1 round 2 reads the rebased pair (Q2).
- **D6.** `PanelSessions.cs:29` ("the panel's own sign-ins give the broker the same idle time") is already true and is not in the list, so it is left alone.

## Q-questions for Tuesday (each with a default)
- **Q1 (in the kit), whole-solution run.** The template's RULES section and DRAFTER_RULES.md require no whole-solution run; only the template's THE WORK Step 4 runs one, and that is for a code round. Default (a): no local whole run; the hosted run is the whole check.
- **Q2 (in the kit), main moves before the push.** Default (a): rebase and push with the lease. Option (b) is a STOP.
- **Q3 (report only), the commit message's word "racing".** It also explains the 400 in the new commit's body; a76762cd's own body still says "a later callback", which cannot be amended. Default: leave it, because the squash PR body Tuesday writes uses verdict A's text, which already says "racing".

## UNMEASURED
- Any build or test of the edited files. I hold no lock and compiled nothing; the .cs change is inside a `///` comment.
- The Server.Tests total of 1268 at a76762cd is RELAYED from X437's STATUS (Step 3, third pass). The lane's `r3-server.log` of 21:57, from the second pass at 5b1d6307, prints `total: 1268`.
- The pane list.
- Whether main moves before the seat starts.

## Outside the fences
None crossed.
- In the X437 lane clone I used only `git --no-optional-locks` with `show`, `log`, `rev-parse`, `grep`, `ls-tree` and `status --porcelain`.
- `gh api -X GET` ran only under OXPd_2's GH_CONFIG_DIR.
- I ran one `dotnet --version`.
- I ran `words.py` only on a scratch copy, over my own prototype files.
- I wrote nothing in `!CODING`.
- Hooks refused three Bash calls before they ran: one with a `cd`, one with an unquoted `=====`, and one with an `rm` of my first sidecar. I moved that sidecar to the scratchpad as `old.measured` and ran `--init` again after trimming the kit to 9 KB.

DRAFTER B3005: DONE
