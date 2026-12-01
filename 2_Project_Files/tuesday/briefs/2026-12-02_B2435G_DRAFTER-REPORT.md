STARTABLE: YES

# B2435G drafter report: seat X186, OXPd OL12 C2 (SharePoint upload reconcile)

Kit `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-02_B2435G_SEAT-X186_oxpd2-sharepoint-upload-reconcile.md` (221 lines), sidecar `.measured` beside it (113 claims, 113 measured; `stamp_check.py <kit>` rc 0). Scratch `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s359/d2435G/`. Clocks by `date`: first `Wed  2 Dec 2026 09:40:09 AEDT`, last before this report `09:51:01 AEDT`.

## BLUF
- **Startable at main `82f1289864dd6cf5bccae89dfb3901462134e17e`** (pull request 122 landed; open PR 123 only). The BASE push run was green on attempt 1 for all four jobs: total 3982 on both legs, linux 3978 / 4 skipped, windows 3961 / 21 skipped, rules 975, unit 121 / floor 121, guards 40 / 41. Step 1 needs no `hosted3.py` run on BASE.
- **The lane adds one find and one reconciled upload.**
  - `FindStoredAsync`: a GET by path. 404 gives Absent. A file of exactly the length sent gives Stored. Anything else at that name gives Differs. Any other failure leaves as it is.
  - `UploadReconciledAsync`: a failure of the session call leaves and makes no find. A failure of the pieces or of the stored read makes ONE find: Stored is adopted, Differs is returned, Absent gives ONE new upload. A cancellation makes no find.
  - A pin cell (UR01) shows the partial-success path keeps the stored item's id and list-item key.
- **Size:** 4 paths (2 A, 2 M), no csproj, lock or Graph line. Cells UR01 to UR09 (25 cases); 7 mutants. Opus, G2, round 1 of 2.
- **Partition:** overlap 0 against E/C1, F/C3, X181, PR 123, X182 and X183 (program, controls fire).

## FACTS RE-MEASURED (instrument; control)
- main sha, PRs, tree: `gh api -X GET` (tree 975 blobs, `truncated false`; control: `build/release_guard.py` present 1). Each of the 19 SharePoint blobs plus 9 others was fetched raw, and `git hash-object` equalled its tree sha.
- Tarball of BASE: 975 files extracted, equal to the blob count. Certificate, key and Source_Documents paths were excluded at extraction.
- BASE hosted numbers: job logs by GET `--allow-escape-sequences`, sized 70030 / 66344 / 38393 bytes; `grep -i` for total, succeeded, skipped and failed.
- Cell census of `tests/Datasec.Suite.SharePoint.Tests/` (indented pattern): Fact 7, Theory 10, InlineData 47, so 54 cases. The column-1 count is 0.
- New names (`FindStoredAsync`, `UploadReconciledAsync`, `StoredLookup`, `StoredState`, `ReconcileTests`, `UR0`, `UR1`): 0 files each. Control: `S10_` in 5 files.
- Who references the module: only the slnx and the test csproj. `SharePointFiles` appears in 5 files, all in the two owned folders.
- S14 counts the `SharePointFailure` kinds (4 at BASE, so `texts.Count` 10). A new kind would turn a landed cell red, so the kit uses a result type.
- `catch` count in `SharePointFiles.cs` at BASE is 3. The kit predicts 6 at the head.
- Partition: `fleet/state/s359/d2435G/prog/disjoint.py` produced `disjoint_out.txt`.
- `matching-refs/heads/b2435` 0 (control `heads/b2` 85). `.tools` holds 0 names with `x186` (control `x181` 1). heavy-slots reads `2\n`.
- Tools: five copied by `cp -n` from `s358/d2422A/seat-tools`; `cmp` equal and sha256 equal to kit X181's list.

## D-DECISIONS (Tuesday's defaults, in the kit)
- D1: `StoredState` and `StoredLookup`, with a fixed `ToString`.
- D2: the find.
- D3: the composite. `UploadAsync` is split into two private helpers and keeps its behaviour.
- D4: the README gets an eighth call, the reconcile rule, the partial-success rule and Limits.
- D5: test helpers in the new file only. These are `NoWait : IGraphDelay`, `MaxPieceRetries = 1` and a scripted library behind the landed `FakeGraph`. The landed `Rig` is not used because it has no delay seam.

## Q-QUESTIONS (each with its default)
- Q1: Opus, gate G2 (default) or G1.
- Q2: find plus composite (default) or find only.
- Q3: every failure after the session address was read counts as unknown (default), or only Timeout, Transport and UploadSessionGone.
- Q4: partial success is a pin cell and a README rule (default). The alternatives are `GraphResend.Allowed` on the fields PATCH, or an upload-with-columns composite.
- Q5: reds by the 247 and 204 signatures.
- Q6: names and window. READY at Step 0 + 200; push by Step 0 + 170.

## CHAIN INPUTS
Step 0: the stamp. Step 1: `<src>`, heavy.py (S8), the origin. Step 2: the clone at BASE. Step 3: BASE built, UR01 text. Step 4: the reading, the decisions, UR01's file. Step 5: the compiled tree and `mutants_x186.json`. Step 6: the green tree. Step 7: the staged tree, words.py, the message. Step 8: the commit, hosted3.py. Each input is made by an earlier step or exists at BASE.

## UNMEASURED / NEVER RUN
- Nothing was compiled or run: no build, test, mutant or any seat tool. All C# is the seat's.
- PREDICTED: `Total: 54`, 56, 79; `LIST: 7 mutants...`; `MUTANTS: 7 of 7...`; hosted 4007 and 977.
- How Microsoft Graph answers a GET by path, including the 404 and read-after-write: UNMEASURED.
- The ticket text is RELAYED through plan B2432C; Jira was not read.
- Ports: none assigned and none used. The fake is in-memory.

## OUTSIDE-THE-FENCES DISCLOSURE
- Reads were `gh api -X GET` only, under OXPd's own `GH_CONFIG_DIR` (used by path only): commits, pulls, trees, blobs, the tarball, the runs, the jobs, and the job logs with `--allow-escape-sequences`, each sized.
- No recursive search ran under any project folder. Every recursive grep ran over the scratch tarball.
- Not read: `Source_Documents/`, keys, `4_Credentials/` content, and any card, ledger, scoreboard or staged brief.
- Nothing was written to any project, repository, tracker or mail. My writes were the kit, its sidecar, this report and the scratch folder. A first sidecar was moved to scratch `measured.v1` (not deleted) and re-initialised after edits.
