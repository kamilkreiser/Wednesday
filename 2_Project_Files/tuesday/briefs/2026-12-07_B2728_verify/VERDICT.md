# VERDICT B2728: G1 gate of OXPd_2 `b2721b/x310-up-repeated-job`, round 1 of 2

Head `0412658f08b14dd40dc019ad8d1f7be7af2794ba` on main `4e0ea1800986f5d3d95365d1e0824f6043361d3b`.
Review by READING. **NOT RUN by this gate: any .NET build, test or mutant; CodeQL (no pull request yet); any device, tenant or service.** Test results below are read from the seat's logs and from GitHub's job logs.
Evidence beside this file: `gh_reads.txt` (GitHub, GET only), `scans.txt` (scans of the seat's clone at the head).

**Blocker 0, Major 0, Minor 2, Info 4.** The change does what Q-B1 rules. Both Minors concern the future host wiring; neither is reachable today, because no job source and no job map is wired.

## Findings

### F1 (Minor): two DIFFERENT jobs can share an id text once a source is wired, and the second is then hidden silently
- FOUND: `Distinct` takes equal `JobId` text as the same job (`UniversalPrintRoutes.cs:480`-`:493`). Nothing in the host's contract says that text is unique across the user's jobs (`PanelHeldJobs.cs:10`, `:17`-`:21`: "its id").
- The repository treats a cloud job id as belonging to one printer: the job address is `/printers/{printerId}/jobs/{jobId}` (`IppRequestBuilder.cs:281`); the job map and the link ledger key on (registration, cloud job id); there is one registration per (printer, flavour) (Registration `README.md:28`).
- `IPanelHeldJobs.ListAsync` takes no flavour or registration, serves both the pick page and the pull dialog, and promises "every held job of the session's user". A source that joins two registrations and passes the bare number can list two documents as `5`. The second is then not shown, not counted and not released, with no sign of it.
- Not a regression that prints wrongly: before this change the same collision was a 500 on the pick page, or one id asked twice in a pull. `PanelRef.HeldJob(id)` and `ReleaseAsync(jobIds)` already could not tell the two apart. The change turns a visible fault into a silent one.
- The ruling Q-B1 stands if the id is unique. OWED: state in `PanelHeldJob` / `IPanelHeldJobs` that the id text names one job across every registration the source lists (for example registration plus number), with a cell in the change that wires the source. Those files are outside this lane's owned paths.
- TESTED: by reading the code paths named. NOT TESTED: whether the service's numbers do collide between printers (UNMEASURED); no source exists to run.

### F2 (Minor): the new README duty "write none in any form" cannot be met as written
- FOUND: Release `README.md:70`: "The host's duty is to hand a registration id to none, and to write none in any form."
- The code gives the caller the opposite duty: "the caller keeps it and maps its own printer and flavour to it" (`RegistrationId.cs:7`-`:8`; Registration `README.md:27`-`:28`). `IRegistrationKeys` has no member that lists registrations, and every read needs the id, so a host must store the id to find its certificate after a restart. The library itself writes the id as the secret's name and in the record (Registration `README.md:47`-`:49`).
- The sentence follows owed item 367's wording. Its evident meaning is logs and general serialised output. OWED: say that, and except the registry's own store.
- TESTED: by reading the texts, the interface and the record description. No behaviour is affected.

### I1 (Info): no cell holds a repeat whose name, pages or time differ
Every repeated row in UP37 and UP38 is an identical `Job(n)`. A version that keeps the first PLACE but the last entry's DATA would pass both cells (by reading; not run). The code is right: it keeps the first entry whole.

### I2 (Info): the Server README does not name the rule
`src/Datasec.Suite.Server/README.md:415`-`:417` and `:428`-`:430` still say the list is sliced and "every job read gets a handle", with no word on a repeat. Not false for one job, but incomplete. The kit put this file outside the lane.

### I3 (Info, landed): the press releases the session's LAST pull set
The dialog's form carries only the form key. If a second dialog is drawn in the same session, a press on the first, still on screen, releases the second's set. It is documented ("the session's last pull dialog") and unchanged here.

### I4 (Info, landed): a pull of more than 1024 distinct jobs cannot be released
`AddRef` drops the oldest handles beyond `MaxHandles` (1024, `PanelSessions.cs:27`, `:263`), so the all-or-none take fails and the press is 404. Nothing is released. The seat names it outside the frame.

## The kit's G1 questions, one by one
| Question | Answer |
|---|---|
| A repeat still counted or asked twice on either read | No. `Distinct` is at `:111` and `:219`, the first statement after each read. |
| Dropped from the page but kept in `next` or the 404 bound | No. The bound (`:114`), the slice (`:121`) and `next` (`:126`) all read the distinct list. |
| The LAST place kept | No. An entry is added only when its id is first seen. |
| Ids compared with case folded | No. `StringComparer.Ordinal`; the session's handle key compares the same text ordinally. |
| The read made twice | No. One `ListAsync` per GET (`:95`, `:203`); no other caller in the Server project. |
| A job listed once lost | No, if ids are unique. See F1 for two jobs with one id. |
| A handle, id or name newly rendered or logged | No. No added log line; only `JobId` is read, and it is not written. |
| A public member | None added (count 0; control fired). |
| A text that says more than the code | F2 only. See the texts below. |
| JM07 passing without the argument check running first | No. With a sweep placed before the check, both rows fail: expected 1, actual 0. |
| Item 11: a value a caller can choose | None reaches the new code. The pull GET reads no query; the pick page reads only `page`; ids come only from the source. |
| Hosted run and CodeQL | Hosted run green (below). CodeQL NOT RUN: it runs on the pull request and must be read there. |

## The commission's four points
1. **Q-B1.** The code does exactly that: once, first place, in the two reads and nowhere else. `ReleaseAsync`, `PullAsync` and `ReleaseTakenAsync` are unchanged. The attack on the ruling is F1.
2. **The person's path.**
   - Pull: one distinct list makes the handles, the set and the count. The press takes that set, all or none, and asks for those ids once. Shown count, kept set and released set are the same.
   - Pick: the rows drawn carry the handles; the form releases only the handles posted, each once. A handle posted twice is 400.
   - Across pages: each page is its own read, so a list that changes between pages can repeat or skip a row. That is landed behaviour; within one unchanged list the pages do not overlap.
   - List changed between page and press: the press does not read the list again. A new job is not released. A job that has gone is still asked for, and the source's counts report it. A job already released from the pick page makes the pull press 404, with nothing released.
3. **Texts.** The routes summaries match `:95`-`:128` and `:203`-`:236`. The job map summaries match `JobMap.cs:59`-`:67` and `:154`-`:180`. "No host creates a map yet" is true: `JobMap` is named in three Release files only. RS02 does pin the first three masks and RS04 the registration id. The `RegistrationId` summary is true. The exception is F2.
4. **Mutants, hosted run, main's move.**
   - Mutants: 7 of 7 red in the expected cells, 19 failing rows, read in the seven logs. Each fails on an assertion (page text, status, released list, count). Time-out words: 0 in all seven logs (control `[FAIL]`: 19). `mHeldNoDistinct` shows a 500 on two rows, and a wrong next-page link on the third.
   - The head's routes file and `JobMap.cs` have the same sha256 as the files the mutants were applied to.
   - Hosted run 47696731885, attempt 1, at this head: linux total 5311, failed 0, skipped 4; windows total 5311, failed 0, skipped 21; 162 unit tests, floor 162; rules clean, 1135 files; guards 48/46 and 49/47. 5301 + 10 = 5311.
   - Main moved by pull request 217: two files, none of this lane. The patch is identical before and after the rebase (same patch id). Re-run after it: restore, build, three test programs (772, 547, 81, failed 0) and the whole solution (5311, failed 0). Not re-run: mutants and publish, as the kit says; the hosted run covers both guard pairs.

## Re-measured at 07:31 AEDT
Main `4e0ea180`; branch at the head; ahead 1, behind 0; one commit; six files, all modified; linux, windows, rules and secret-scan success; open pull requests 0.

## Notes on this gate's own work
- A first scan using `\b` in `git grep` returned a false zero for `RegistrationId`. It was redone by whole word; `scans.txt` holds the corrected run.
- One wide text search of the project's definition folder was slow and was stopped before it ended. Nothing here rests on an absence from it.

GATE B2728-X310: GO WITH FINDINGS
