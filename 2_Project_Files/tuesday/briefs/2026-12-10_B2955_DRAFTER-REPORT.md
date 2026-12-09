# B2955 DRAFTER REPORT: kit B2955A, seat X415 (OXPd S4, the printer's number match of the phone sign-in by link). Datasec / OXPd_2 only

Drafter B2955, Thu 2026-12-10, measured 07:17:44-07:24:05 AEDT. Read whole: commission B2955; B2939 REPORT; template kit B2927A + its `.measured`; B2953 REPORT (sections 1-6, the corrections shape); `PanelPhoneSignIn.cs`, `PhoneLink.cs` (at BASE by raw GET). Read by range: B2935 (via B2927A S1 and B2953), `ServerHost.cs`, `HubPaths.cs`, `README.md` 285-342, `EntraSignIn.cs` 118-200, `PanelSignIn.cs` 320-420, `PhoneSignInPage.cs` 33-130 and 225-296, `PanelPhoneSignInCellTests.cs` (list of cells, 795-850, 1002-1284), `SignInFakes.cs` (grep), `PhoneLinkRouteCellTests.cs` (grep). CLARIFICATIONS.md by grep only (906689 B). Marks: MEASURED / RELAYED / DERIVED / PREDICTED.

Outputs:
- Kit `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-10_B2955A_SEAT-X415_oxpd1-phone-match-step.md` (10238 B, 60 lines, last line `READ-WHOLE-BY-TUESDAY: ____`).
- Sidecar `...B2955A_SEAT-X415_oxpd1-phone-match-step.md.measured`: `stamp_check.py <kit>` says 17 claims, 17 measured, rc 0. It holds 2 old lines (`5c669ca4`, `3b59d4c2`) from claims that were later reworded. They are marked "superseded" and are harmless. They are not deleted, because the no-rm rule applies.

## FOUND
- **BASE (MEASURED, GET 07:17:44):** main = `d2abf624824373f78c0ea4bd754028caf242bd19` (PR 282), one parent `da93e8ed`. Open PRs: 0. ci run 48393273036, jobs 148622664722 and 148622665098: `total: 6150` x2 each and `failed: 0`. Job 148622665062: `RULES: clean (1208 files)`. The tree has 1208 blobs (`truncated: false`). This matches Tuesday's relayed numbers.
- **B2939's citations still hold (MEASURED):** `compare/3ab03792...d2abf624` lists 28 files and none of them is a phone file. Only `PanelSessions.cs` changed outside contracts/AG, and it is used by `OpenAsync`, not changed by it. Re-printed at d2abf624:
  - `PS:129` ends states other than Linked/Away.
  - `PS:536` has the comment "Refused, Matching and Matched".
  - `PS:607-646` is `OpenAsync`. `OpenAsync(` appears once in the file, and that is its definition.
  - `pick` appears 0 times in `PS` (control: `PL:276` `Pick`).
  - `ServerHost.cs` has 0 `PhoneMatch` (control: `HubPaths.Phone` 4).
  - `HubPaths.cs:8` says "no route ... the three phone posts yet".
  - `README.md:333-334` says "not served yet".
- **Blob ids at BASE (MEASURED, `git/trees`):** PS `ac02ed60e2`, SH `b1d1360342`, HP `89045d041b`, RM `0aaa5dadfd`, PT `25d076407c`, PL `1dafcc49aa`, SignInFakes `bd615f3740`. `PanelPhoneMatchCellTests.cs` does not exist yet.
- **The trap that drives Rule 3 (MEASURED, DERIVED):**
  - `EndOf` (`PS:298-305`) calls `_cancel(SignInState)`.
  - `SH:106` wires that call to `EntraSignIn.Cancel`, which removes the pending sign-in.
  - `CompleteAsync` (`EntraSignIn.cs:140-160`) needs that pending sign-in, so it throws `StateUnknown`.
  - So if a Matched entry is dropped through `EndOf`, every redeem fails. Mutant 1 in Step 3 and cell M01 pin this.
- **The lifetimes (MEASURED):** AwayLife 10 min (`PL:73`), MatchLife 2 min (`PL:76`), Entra PendingLifetime 10 min (`EntraOptions.cs:94`), counted from Begin, which is the spend. A pick after 10:00 from the spend therefore cannot be redeemed. This is Q2, default (a): record it and pin it with cell M09.
- **Test that the change turns red (MEASURED):** `PT:810` C26 `..._is_ended_and_draws_the_refused_end` pins today's Refused-on-Matching behaviour. The kit rewrites it in place. `PhoneEntra` (`PT:1002`, filter `PT:1066`) answers only the device-code grant, so it needs an `authorization_code` branch. `SignInFakes.FakeEntra:96-113` is the pattern; that file is read-only for the seat.
- **Is the match screen approved? Yes (RELAYED):**
  - CLARIFICATIONS C-364: at 2026-12-08 20:11:25 Kam tapped a, "Approve as drawn", on `datasec-oxpd-phone-screens-redesign-approve-1208`. The design is "number match as three boxes with a blue outline, a blue number and a clear inside".
  - C-362 (18:27:35, "Yes, build it in") decided to have a number match with 3 choices.
  - Daily note 12-08 20:12 and 23:49: X366 built the redesign. Gate B2843 found 13 of 13 printer/number renders byte-equal to the drawing, and PR 242 landed `e23abb9d` at 12:48:42Z, after the approval.
  - PR 242's title still says "held for screen approval". That title is stale.
  - Follow-up X375 (F1-F3 fine-tuning) is separate. The kit does not change `PhoneSignInPage.cs`.
  - **No card for Kam is needed.**
- **Partition (RELAYED, from the B2956 commission line 19 and the B2953 section 3 overlap table):**
  - X413 writes `.tools/b2951a-x413/**` and its STATUS.
  - X414 writes no repo path.
  - R446 writes `1_Project_Definition/**` and Jira.
  - X415's repo paths are disjoint from all three. Its STATUS, HANDOVER and kit copy go into `<briefs>` under the `2026-12-10_B2955A_X415_*` names only. R446 owns that folder, so the kit names this as the boundary. Overlap was not checked by a program.

## TESTED
- `stamp_check.py <kit>` gives rc 0, 17 of 17 claims measured.
- The read list is advisory in launch mode. At the stamp, set `STAMP_CHECK_REPO` to a checkout at d2abf624 so the 9 repo paths resolve. Every repo file of 15 KB or more is ranged. As instructed, the list comes to 108884 B (kit 10238 + CLAUDE.md 12166 + X395K steps about 2507 + repo ranges 83973, measured with `sed -n | wc -c` on raw GET copies), under the 153600 B cap.
- Nothing was built, run, pushed or launched.

## NOT TESTED (PREDICTED or UNMEASURED)
- Hosted `total` of 6175 is PREDICTED: 6150 + 25 new `MT` cases (12 cells: 6 Facts and 6 Theories with 8+2+3+2+2+2 = 19 rows). C26 is rewritten, so its count does not change.
- RULES 1209 is PREDICTED: 1208 + 1 new file.
- The Step 2 red set (C26 + 25 `MT` cases) is PREDICTED, and it is STOP-class.
- Unchecked assumptions behind the cells:
  - `PanelRoutes.One` returns null for two `pick` fields (M02 row "two picks").
  - C03's GET answer for a post-only route (M11 copies it).
  - `PhoneEntra`'s id token passes `IdTokenReader` once a nonce is added.
  - `ITokenBroker` and `PanelSessions` are wired in `PhoneRig`. They are, by `ServerHost.Build`, which is DERIVED, not run.
- Not checked on a device: whether the M577 posts the match form with the binder cookie, and whether it follows the 303 to `/panel/apps`. The INT-1 hold stays until S4 is landed and gated, and the redeploy is X408.

## HOW
- `gh api -X GET` with the OXPd_2 `GH_CONFIG_DIR` set as a value only: `commits/main`, `pulls?state=open`, `compare`, `git/trees?recursive=1`, `pulls/242` and its commits, `actions/runs?head_sha`, `actions/runs/<id>/jobs`, `actions/jobs/<id>/logs` with `--allow-escape-sequences`, `git/matching-refs/heads/b2955a`, and raw `contents/<path>?ref=d2abf624` for 15 files into the scratchpad `/private/tmp/claude-501/s/837400179007/scratchpad/b2955/`.
- Local commands: `sed -n`, `/usr/bin/grep`, `wc`, `shasum`, `ls`, `<project>/.tools/dotnet/dotnet --version` (10.0.404).
- `<src>` tool sha256 values equal B2927A's S6 for clone.py, heavy.py, hosted3.py and words.py.
- No git verb in any project clone. Lane clones do not hold d2abf624, checked with `cat-file -t`. No file under `4_Credentials` or `3_Access_Keys` was opened. Nothing was written in any project folder.

## For the stamp (Tuesday)
- S2 = d2abf624, 6150/6150, RULES 1208, as measured above. Push-time prediction: 6175 / 1209.
- S4: Q1-Q3 defaults are (a).
- S3: X413's pane is allowed and X414's is allowed. Refuse only a pane named `Datasec/OXPd2-X415`.
- S7: needs one BASE heavy and one chain heavy, plus three mutants in Step 3. Duration is UNMEASURED.

DRAFTER B2955: DONE
