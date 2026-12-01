STARTABLE: YES

# B2435F drafter report: lane F, seat X185, OXPd OL12 C3 Mailflow (send reconcile + Q3)

Kit: `tuesday/briefs/2026-12-02_B2435F_SEAT-X185_oxpd2-mailflow-send-reconcile.md` (228 lines) and its sidecar `.measured` (133 claims, 133 measured; `stamp_check.py <kit>` rc 0). Clocks by `date`: first `Wed  2 Dec 2026 09:40:07 AEDT`, last before the kit `09:45:23`, last before this report `09:50:14`. Scratch `fleet/state/s359/d2435F/`.

## BLUF
- **The kit is startable once Tuesday stamps it** (S1 to S8, with `heavy.py` placed at `<src>` = `fleet/state/s359/d2435F/seat-tools/`; the other five tools are copied there and hash equal to kit X181's list).
- **BASE at drafting: `82f1289864dd6cf5bccae89dfb3901462134e17e`** (PR 122). Every job green on attempt 1 (RELAYED from Tuesday's `main_82f12898.out`): total 3982, linux 3978/4 skipped, windows 3961/21, rules 975, unit 121, guards 40/41. Open PR: 123 only (X179, Agents files).
- **The work:**
  - Q3 as Tuesday accepted it: 500, 502 and 504 on the send keep the draft as unknown. This changes one landed row: C10's `[InlineData(500)]` at `ComposeTests.cs:252` is removed, and a new C18 cell (500, 502, 504) is RED at BASE. That gives a real red-first run (Step 3, PREDICTED `Total: 142`, `Failed: 3`).
  - A reconcile: a `SendOutcomeUnknown` failure now carries the draft's reference (`MailComposeException.Draft`). `MailComposer.ReconcileSendAsync` makes ONE `GET me/messages/{id}?$select=isDraft`:
    - false → `SentBefore`.
    - 404 → `DraftGone`.
    - true → ONE more send (`SentNow`).
    - anything else → nothing sent, and the reference can reconcile again.
- **Size:**
  - 7 paths (2 A, 5 M), all inside the two Mailflow folders. No csproj, lock, package or reference change. No Graph or Panel line. No new `MailComposeFailure` member (C15 counts 8 texts).
  - 14 + 3 − 1 = 16 new cases: Mailflow `Total: 139` → `155` (PREDICTED). Hosted `--total 3998 --rules 977`.
  - 8 mutants.
- **Model:** Opus (project CLAUDE.md:7; routing row C2 at :92). **Gate:** G2 (:109, the plan's grading). Q-F6 offers G1.

## Facts re-measured (instrument; control)
- Main sha and open PRs: `gh api -X GET commits/main`, `pulls?state=open` → 82f12898, PR 123 (head fc124b09).
- Tree: `git/trees/main?recursive=1` → 975 blobs, truncated False. The tarball of the same sha → 975 files. The extraction excluded certificate, key and pem patterns and skipped 0 files (975 = 975).
- Partition: `disjoint.py` → F 19 paths; 0 against E (33), G (19), X181 (20), PR 123 (11), X182 (25) and X183 (19); all-lane overlap pairs 0. Controls: a planted Mailflow path is owned by F (1); the Graph path is not (0); the Panel.Mailflow test path is not (0); a planted F∩X183 path counts 1.
- Cell census of the Mailflow tests (indented patterns): `[Fact` 21, `[Theory` 17, `[InlineData(` 118. Column-1 counts are 0.
- New tokens: 0 files each. Control: `isDraft` is in 2 files, and `C17_` is found.
- Only the slnx and the test csproj reference Mailflow.csproj: 2 hits.
- The `Total:`/`Failed:` line form was copied from a REAL saved run (X181's `s1-onb.log`).
- The `LIST:`/`MUTANTS:` forms were read from `mutants_c3.py` lines 97 and 144.
- `heavy-slots` reads `2\n`. dotnet reports 10.0.404. The repo reports private=true, push=true. `matching-refs/heads/b2435` lists 0 refs (control `heads/b2` 85).

## D-decisions (all coordinator defaults, none the product owner's)
- **D1:** IsRefusal(GraphCallException); the three statuses are not refusals.
- **D2:** MailDraftRef MarkUnknown/TryTakeReconcile.
- **D3:** `Draft` on the exception.
- **D4:** enum `MailSendReconciled`.
- **D5:** a shared SendSettledAsync.
- **D6:** the reconcile order.
- **D7:** the one landed row.
- **D8:** the README.
- **D9:** a file-local mailbox model over ComposeRig.

## Q-questions for Tuesday (defaults assumed in the kit)
- **Q-F1:** the read shape is isDraft. Default: yes.
- **Q-F2:** a 404 is DraftGone and is never resent. Default: yes.
- **Q-F3:** exactly 500, 502 and 504 change. Default: yes, as accepted.
- **Q-F4:** remove C10's 500 row and add C18. Default: yes.
- **Q-F5:** an explicit ReconcileSendAsync, with no automatic resend inside SendAsync. Default: yes.
- **Q-F6:** a G2 gate. The alternative is G1.
- **Q-F7:** no records writes.
- **Q-F8:** names and window as written.
- For the stamp: S4 must answer Q-F1 to Q-F3 (a REFUSE line).

## Chain inputs (each made by an earlier step or present at BASE)
| Step | Inputs | Source |
|---|---|---|
| 0 | the kit, Stamp | Tuesday |
| 1 | tools + heavy.py; origin; S2 numbers | scratch; S8; GitHub |
| 2 | files at BASE | Step 1 |
| 3 | restored BASE; C18 text | Step 1; kit |
| 4 | tree after Step 3; decisions | Step 3; kit |
| 5 | compiled tree; mutants json | Step 4 |
| 6 | green tree | Step 5 |
| 7 | staged tree; words.py; message | Steps 6, 1 |
| 8 | commit; origin/main; hosted3.py | Steps 7, 1 |

## UNMEASURED
- How Microsoft Graph answers the read after a send (a new id, a 404, or `isDraft` false).
- Whether Graph acts on a send it answered 500, 502 or 504.
- Every number marked PREDICTED.
- Nothing was compiled. The frozen API (`SendSettledAsync`, the catches, `Volatile.Write`) has never been built, so an analyzer under TreatWarningsAsErrors may object. Step 4 catches this, and a mutant compile error is a STOP.
- Whether a `Transport` failure on a GET is resent by the layer. DERIVED: it is not. R04 does not count reads.
- Which ci.yml lines carry the NuGetAudit flag:
  - The flag appears on every restore, build and publish line the SEAT runs: lines 67, 116, 136, 140, 141 and 188, checked by grep.
  - Lines 66 and 68 describe the Server's publish and CI's own commands, so they carry no flag.
  - Line 162 is a table row.

## Outside the fences (disclosure)
- I downloaded the repository tarball with `gh api -X GET` and unpacked it into scratch. All greps ran over that copy. No recursive search ran under a project folder.
- I read one file of another lane's folder (read-only): `<project>/.tools/b2422a-x181/logs/s1-onb.log`, for the real `Total:` line form.
- I listed `<project>/.tools/`. I read `heavy-slots`.
- I ran `<project>/.tools/dotnet/dotnet --version`. Nothing was built.
- I copied five tools into my scratch with `cp -n`.
- I read Tuesday's `fleet/state/s359/main_82f12898.out` and the sweep dump `s357/d2418/ox/76.txt`.
- I read no card, no `Source_Documents/`, no key folder, and nothing in `4_Credentials/` beyond the gh-config path.
- No Jira, no mail, no writes to any project.
