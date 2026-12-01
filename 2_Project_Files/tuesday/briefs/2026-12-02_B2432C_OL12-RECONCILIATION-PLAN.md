PLAN B2432C: 5 lanes

# B2432C: OXPd lane OL12 (OXPD2-76, reconciling an unknown result), a read-only plan

Commission `tuesday/briefs/2026-12-02_B2432_OXPD-OL1-OL5-OL12-AND-MPS-READINGS_COMMISSION.md` lane C (read whole); `tuesday/DRAFTER_RULES.md` (read whole); sweep `2026-12-02_B2418_SWEEP.md` (read whole, row OL12 at its line 51). Clocks by `date`: first `Wed  2 Dec 2026 09:33:51 AEDT`, last before writing `09:37:31 AEDT`. Scratch `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s359/d2432c/` (`tree.txt` the main tree; `src/` 172 raw files at main; `ci.yml`; `pr122.txt`, `pr123.txt`; `disjoint.py`). No kit, no seat. Nothing written to any project, repository, tracker, board or mail; no build, no test run, no lock.

## BLUF
- **Main `fdba40d7811ac911dcfb7a8e3bc0e65a2b1a5896`** (PR 121; `gh api -X GET commits/main`, read 09:34:03). Open PRs 122 and 123 only. Tree 974 blobs, `truncated` False (control: `build/release_guard.py` 1).
- **The ticket's Done-when** (OXPD2-76 text as dumped by sweep B2418, `fleet/state/s357/d2418/ox/76.txt`; RELAYED, not re-read today): "tests against fakes show one job, one file and one message after each ambiguous failure and retry, and the partial-success path keeps the object id."
- **Every flow already has fakes; none has a reconcile-then-retry cell.** What exists makes the FIRST try safe (nothing resent blind). Nothing yet takes an unknown result, looks at what the service holds, and then retries or stops.
  - Print: missing.
  - Upload: half done. The name-conflict rule stops a second file, but nothing finds the first one.
  - Send: half done. The draft is kept, but nothing checks whether it went.
  - Enrolment: nearly done. The engine reads before it writes; one cell is missing.
- **5 build lanes, one per module.** C1 Jobs (print), C2 SharePoint (upload and partial success), C3 Mailflow (send), C4 Teams (upload and post), C5 Onboarding (enrolment; starts **after X181 lands**). The program printed 0 overlap of C1 to C4 with X178, X181, X182, OL1 and PRs 122/123. C5 overlaps X181 on 20 of 20 paths by design, so it waits. C1 to C4 can start now beside the live lanes, one heavy slot each.

## 1. What is on main, per flow (MEASURED at `fdba40d7`, raw files by `gh api -X GET`)

Cell counts use the indented pattern `^[[:space:]]+\[Fact` and `^[[:space:]]+\[Theory`; the column-1 count `^\[Fact` read 0 in every folder.

| flow | module and fake | cells (Fact / Theory) | what already holds | what is missing for OXPD2-76 |
|---|---|---|---|---|
| **print** | `src/Datasec.Suite.Jobs/PrintJobSender.cs`; `tests/Datasec.Suite.Jobs.Tests/FakeTransport.cs` (`FakeTransport : IIppTransport`, line 36) | 66 / 20 | The transport sends once: `HttpIppTransport.cs:13` says "no retry", and cells N12 and N13 pin it. A late answer ends `ResponseTimedOut` (`PrintJobSender.cs:279`, `:331`; cells J08 x2). `GetJobs = 0x000a` exists in `Ipp/IppOperation.cs:12`. | **No reconcile.** After `ResponseTimedOut` or `TransportFailed`, nothing reads whether the printer made the job. The only caller (`Server/Panel/PanelPrinter.cs:62` to `:67`) turns every failure into one `PanelPrintException`, and its `JobName` is a constant (`PanelPrinter.cs:37` `"OneDrive document"`), so the job name cannot tell two attempts apart. `job-uuid` appears 0 times in `PrintJobSender.cs`. **No cell shows one job after an unknown result and a retry.** |
| **upload (SharePoint)** | `src/Datasec.Suite.SharePoint/SharePointFiles.cs`; `tests/.../SharePointFakes.cs` (`FakeGraph`, `Rig`) | 7 / 10 | One session per upload with conflict behaviour `fail` (`SharePointFiles.cs:33`; cell S10). The column write is its own call: `UploadAsync` at `:70` returns the `LibraryItem` and `SetColumnValuesAsync` at `:142` takes its `listItemKey`, so the object id is not lost by construction. | **No cell for the partial-success path** (upload stored, column PATCH fails, PATCH retried alone, one file, one session call). **No reconcile after an unknown upload** (a final piece that times out): a retry today asks for a new session and gets the conflict refusal (README:62-63, "leaves as the Graph layer's own `GraphCallException`"), and nothing finds the stored item and checks it by size. GitHub code search (index age UNMEASURED) finds `SetColumnValuesAsync` only inside its own module, so no caller joins the two steps yet. |
| **send (Mailflow)** | `src/Datasec.Suite.Mailflow/MailComposer.cs`; `tests/.../ComposeFakes.cs` (`FakeComposeGraph`, `ComposeRig`) | 21 / 17 | An unknown send keeps its draft (`MailComposer.cs:109` to `:113`, `SendOutcomeUnknown`; cells C11, C17). After a 429 or 503 the POST is not sent again (README:114-115). | **No reconcile.** After `SendOutcomeUnknown` nothing reads whether the draft went before a retry. The README (lines 118-119) says whether Graph acts on a request it answered 401, 429 or 503 is UNMEASURED. **No cell shows one message after an unknown send and a retry.** Also open in the module's own text (`MailComposer.cs:122` to `:125`): a 500, 502 or 504 counts as a refusal and the draft is DELETED, "that this is the rule wanted for those three is not settled". That is a send whose outcome is unknown under RFC 9110 15.6. |
| **upload + post (Teams)** | `src/Datasec.Suite.Teams/TeamsFiles.cs`, `TeamsMessages.cs`; fakes `TeamsFake.cs`, `TeamsUploadFake.cs`, `TeamsMessageFake.cs` | 16 / 24 | Upload uses conflict `fail` (`TeamsFiles.cs:26`). The post is a POST (`TeamsMessages.cs:110`) and is not resent after a throttle (cell M12). | Same gap as SharePoint for the upload. For the post, nothing reads the channel for a post carrying that file before posting again. **No cell shows one file and one post after an unknown result.** |
| **enrolment (Onboarding)** | `src/Datasec.Suite.Onboarding/Oxpd1Onboarder.cs`; fakes `OnboardingFakes.cs`, `OnboardingStubDevice.cs` | 26 / 18 | The engine reads every listing before any write. An item already present is `PresentBefore` and is not written (`Oxpd1Onboarder.cs:62` to `:65`). An unknown write stops the run as `MayBeWritten` and the manifest owes an undo (cells B09, B10). A second run writes nothing (cell B15). | **One cell is missing:** an add that the device APPLIED but answered Unknown, then a re-run, should give one row, `PresentBefore`, and zero adds. The fake cannot script that today: `FakeWrite.Unknown` returns before the row is held (`OnboardingFakes.cs:79` to `:80` vs `:89` to `:99`). **X181 owns this folder.** |

The CI predicate is read, not changed. `ci.yml` runs `dotnet test -c Release --no-build` over the solution (`ci.yml:49`, `:107`; `Datasec.Suite.slnx` is in the tree) and names no test project (`Graph.Tests` 0 hits, control `dotnet test` on 3 lines: 49, 62 (an echo), 107). A new `.cs` file inside an existing test project therefore runs in CI with **no `.github/**` edit**. That folder is OL1's, and no lane here touches it.

## 2. The lanes (propose; Tuesday picks)

Every lane is library-only, uses fakes only, sends nothing to any tenant, device or HP, and writes the red cell first. Its kit form is the latest OXPd build kit (B2422A / B2420A): own clone, `heavy.py`, `-p:NuGetAudit=false` on every restore, build and publish line, and mutants. It carries red handling for BOTH live classes (247 and 204). It makes ONE push and opens no PR. The gate is G2, as the sweep graded the other review-proposal lanes. Sizes are the drafter's estimate: S is about 3 to 6 cells, M about 6 to 12 cells plus one new library method.

| lane | owns (prefix; every path under it at main, plus new files) | new work | cells (red first) | size | order |
|---|---|---|---|---|---|
| **C1 print** | `src/Datasec.Suite.Jobs/**`, `tests/Datasec.Suite.Jobs.Tests/**` (33 paths; `Jobs.Transport` is NOT owned) | A correlation the caller can set: a per-attempt job name token, or `job-uuid` if the printer takes it (UNMEASURED: HP support of either). A `FindJobAsync`: Get-Jobs with `requesting-user-name`, matched by that correlation. A documented reconcile rule: after `ResponseTimedOut` or `TransportFailed`, find first; send again only on a sure "not found". | R1: answer lost after the fake made the job, then reconcile and retry: one job. R2: refused before the job, then retry: one job. R3: Get-Jobs itself unknown: STOP, no resend. R4: correlation mismatch: not matched. Fake: extend `FakeTransport` to hold the jobs it made. | M | now (no live overlap) |
| **C2 SharePoint** | `src/Datasec.Suite.SharePoint/**`, `tests/Datasec.Suite.SharePoint.Tests/**` (19) | A `FindStoredAsync` (GET of the item by path, then size checked against the length sent). A README rule for the partial-success path. Optionally one composite `UploadWithColumnsAsync` whose failure carries the stored `LibraryItem`. | P1: upload ok, PATCH fails, PATCH retried with the same key: 1 session call, 1 file, id kept. P2: last piece unknown, then find: stored, no second session. P3: find says absent, then one new session. P4: size mismatch: refused, not adopted. | M | now |
| **C3 Mailflow** | `src/Datasec.Suite.Mailflow/**`, `tests/Datasec.Suite.Mailflow.Tests/**` (19) | A reconcile after `SendOutcomeUnknown`: read the kept draft (still a draft, so send again; gone or not a draft, so treat as sent). Which Graph shape says "sent" is UNMEASURED, so the shape is a Q for Tuesday. Settle the 500/502/504 row (Q3). | M1: send unknown but sent, then reconcile: no second send, one message. M2: send unknown and not sent, then one more send: one message. M3: the reconcile read is itself unknown: STOP. M4: a 500/502/504 row, as Tuesday rules. | M | now |
| **C4 Teams** | `src/Datasec.Suite.Teams/**`, `tests/Datasec.Suite.Teams.Tests/**` (22) | The C2 find for `TeamsFiles`. For `TeamsMessages`, a bounded read of recent channel posts for one carrying the file's id before posting again. | T1 to T3 as P2 to P4, then T4: post unknown but posted, reconcile finds it: no second post. T5: not found: one post. | M | now, or after C2 so it copies C2's find shape (recommended) |
| **C5 Onboarding** | `src/Datasec.Suite.Onboarding/**`, `tests/Datasec.Suite.Onboarding.Tests/**` (20) | No library change expected. A new fake shape `FakeWrite.AppliedUnknown`, added in a NEW test file or beside `OnboardingFakes.cs`. | E1: an add applied but answered Unknown, then a re-run: one row, `PresentBefore`, zero adds. E2: the undo of that manifest removes exactly that row. | S | **after X181 lands** (it owns these 20 paths) |

**Partition (by program, `disjoint.py` over `git ls-tree` at `fdba40d7`, prefix ownership).**

| lane | paths | X178 | X181 | X182 | OL1 set | PRs 122+123 (9 files) |
|---|---|---|---|---|---|---|
| C1 | 33 | 0 | 0 | 0 | 0 | 0 |
| C2 | 19 | 0 | 0 | 0 | 0 | 0 |
| C3 | 19 | 0 | 0 | 0 | 0 | 0 |
| C4 | 22 | 0 | 0 | 0 | 0 | 0 |
| C5 | 20 | 0 | **20** | 0 | 0 | 0 |

- Lane-vs-lane overlap: 0 pairs.
- Controls that can fail: C5 vs X181 printed 20 (it fired). A Graph-folder path matched PR 122's files (True).
- C3 and C4 call `Datasec.Suite.Graph` but must not edit it. That folder is PR 122's (lane OL8) until it lands; a lane that needs a Graph change STOPS to Tuesday.

## 3. Questions for Tuesday (each with a default)
1. **Print correlation:** a per-attempt `job-name` token, or `job-uuid`? Default: the job-name token, since `job-uuid` support on the M577 is UNMEASURED. Cost: the job name shown on the device carries a short suffix.
2. **The print caller:** `Server/Panel/PanelPrinter.cs` (constant name, one exception for every failure) must use C1's reconcile for the panel to benefit. That file is in `Panel/**` (OL3's folder in the sweep). Default: C1 is library-only, and the caller change rides the OL3 kit or a later C1b after OL3, not now.
3. **Mailflow 500/502/504:** keep the draft (outcome unknown) or delete it as now? Default: keep it as unknown. That is a coordinator's call inside the ruled feedback (SEC-06 "reconcile ambiguous results before retrying"). Cost: one changed rule and its cell.
4. **OneDrive upload** (`src/Datasec.Suite.OneDrive/MyDriveFiles.cs:35`, the same conflict `fail` rule, and the panel's scan target) is not named in OXPD2-76's frame (SharePoint, print, send, enrolment). Default: add it to C2 as a sixth folder only if Tuesday wants scan-to-OneDrive covered now; otherwise leave it out and note it in OXPD2-76.
5. **"Enrolment" reading:** read as device onboarding (`Onboarding`), not Universal Print registration (`UniversalPrint/Registration`, owed 161's folder, lane OL10). Default: Onboarding only. UNMEASURED: the feedback's own meaning of the word.

## 4. UNMEASURED and disclosures
- Every Graph and IPP answer the cells script, and HP support for Get-Jobs filtering and `job-uuid`.
- The ticket text is the sweep's dump (RELAYED); Jira was not re-read today.
- The sizes are estimates.
- No test was run and nothing was compiled.
- Code search index freshness.
- Reads: `gh api -X GET` only, under OXPd's own `GH_CONFIG_DIR`. No recursive search under any project folder; every grep ran over the scratch copies. No `Source_Documents/`, `3_Access_Keys/` or `4_Credentials/` content was read (only the `.gh-config` directory, by path). No card was read.
