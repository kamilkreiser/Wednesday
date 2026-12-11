STARTABLE: kit B3110A (X489, UP-A) YES once Tuesday stamps S1-S8 and answers Q1-Q5 (defaults stated). It is not OXPd2-only. It shares no path and no test project with live X487. It queues for heavy slot 2 through heavy.py. Read Q2 first: what the service's Get-Jobs answer carries is UNMEASURED. If it carries no originating user value, every Pull plan built on this lane is NothingToRelease until a device or service measure is made.

# B3110 DRAFTER REPORT: Universal Print lane UP-A (seat X489), OXPd_2

Drafter B3110, Opus, in session. Started after `date` printed Sat 12 Dec 2026 01:10:27 AEDT; this report was written after `date` printed 01:18:58 AEDT. Files written, all in Tuesday's briefs:
- `2026-12-12_B3110A_SEAT-X489_oxpd-universal-print-upa.md`: 74 lines, 19004 B, sha256 prefix b4d84273e8adf584. Stamp slots S1-S8 and READ-WHOLE are left `____`; S2 carries the drafter's blobs for Tuesday to re-measure.
- its `.measured` sidecar: 25 lines, one per claim.
- this report.

Nothing else was written except scratch files in my session scratchpad (`/private/tmp/claude-501/s/870654169723/scratchpad/b3110/`: the main tarball and its extract, `partition.py`, and the stamp_check outputs). Nothing was written under `!CODING`. No Jira, no message, no code, no compile.

## BLUF
1. **What the kit does.** One commit on `b3110a/x489-universal-print-job-list-and-release-core`, libraries only:
   - **Reader.** A Get-Jobs answer reader, `IppAnswerReader.GetJobs` returning the new record `IppListedJob`.
   - **Cloud job service.** A new public `CloudJobService` in `Datasec.Suite.UniversalPrint.Cloud`:
     - it lists held jobs as `HeldJob`;
     - it releases a `ReleasePlan` (Fetch-Job, then Acknowledge-Job, then the delivery seam `ICloudJobDelivery`, then `JobMap.Add`), stopping at the first failure with a `CloudReleaseOutcome`;
     - it reports a job's end (Update-Job-Status, then `JobMap.Remove`).
   - **Item 502.** The client refuses an answer whose request address is not the one it sent.
   - **Item 503.** Two summaries are corrected.
   - **README.** The Release README limits line is updated.
2. **Size.**
   - 12 owned paths: 7 added, 5 modified.
   - 23 new cases, PREDICTED: GJ 10, CJ 10, CX10 3. The red-first run is predicted to fail 22 (CX10 row 3 is green at BASE).
   - 10 mutants with PREDICTED red sets.
   - Hosted values: `--total T+23`, `--rules S2+7`.
3. **Partition.** The drafter's program checked the 12 paths against X487's 13, the records files, `apps/`, AdminApi and any csproj, lock or slnx file: 0 hits. Three planted controls each fired. The test project is UniversalPrint.Tests, not Server.Tests.
   - The core library is referenced by Jobs, AdminApi, Lab and Cloud. So the seat's whole-solution run at Step 5 rebuilds them; Server is rebuilt through them as well.
   - X487 may land first. The kit's Main-moved rule handles that, and a rebase cannot conflict on these paths.
4. **`stamp_check.py`.**
   - Launch mode: rc 0, 25 of 25 claims measured.
   - Stamp mode, with `STAMP_CHECK_REPO` set to the 16066f1a extract: rc 0. The read-list total is 109745 B against a cap of 153600 B; every large file is ranged.
5. **Over the size target.** The kit is 19004 B; the commission aimed for 10-15 KB. That is the same overrun as B3105A (20.3 KB). The extra size comes from the closed SPEC 4 signatures and the 10 mutants. If a cut is needed, Tuesday may move SECURITY or the WHY bullets about the test fixture and infra_hpam into the Stamp.

## FINDINGS FOR TUESDAY (severity not ruled)
- **F1 (Q2).** The Get-Jobs request is pinned to a Workpath wire fixture with no `requested-attributes` (`UT/IppRequestBuilderTests.cs:11-13`).
  - From memory, not fetched: RFC 8011 says such a request returns only `job-uri` and `job-id`. If Universal Print does the same, `HeldJob.OriginatingUserUri` is null and the user match refuses every job.
  - The kit takes the user value from the answer only (safe), and it keeps the request unchanged by default.
  - Settling it needs a measure against the service, which is cards K1 and K2 (the product owner's).
- **F2.** The sweep named the `infra_hpam-main` reference source as the possible place for the answer shape. It is Terraform: 21 `.tf` files, and 0 hits for get-jobs, requested-attributes or originating. So no in-repo or reference source shows a Get-Jobs answer from the service.
- **F3 (Q3).** The address each job operation is POSTed to is UNMEASURED. The kit uses the job-uri as the default.
- **F4 (Q4).** If a delivery fails after Acknowledge-Job, the job is left with the service (Limit L3).
- **F5.** The document path is not in this lane:
  - `CloudIppClient.SendAsync` reads only the IPP packet and disposes the response, so a Fetch-Document's bytes cannot pass through it as it stands.
  - The delivery seam is where that lives (Print-URI with `LinkLedger`, or a client change), and it is later work.
- **F6.** The control in the commission's PRIOR WORK form, `heads/b3105a`, is 0 at 01:10 because X487 has not pushed yet. The kit uses `heads/b3050a` instead.

## FACTS MEASURED (instrument)
- **Main.** `gh api -X GET branches/main` -> 16066f1a7907f116d255acfae6a6fecd4f98d05f (2026-12-11T13:39:35Z). Open PRs 0. `matching-refs/heads/b3110a` 0.
- **Blobs at 16066f1a** (contents `.sha`, first 10 hex):

  | Path | Blob |
  |---|---|
  | IAR | 1a2b9a0989 |
  | CIC | cd36c2afd4 |
  | CIE | 6df2ff1908 |
  | RRM | cfbb417b1c |
  | CXT | aa8a130ceb |

  The new paths return 404 (checked: IppListedJob.cs, CloudJobService.cs, GetJobsAnswerTests.cs).
- **X487 at 01:13.** The STATUS last line is `WORKING: Step 2 cells first 2026-12-12 01:10:09 AEDT`. The baseline is Server.Tests S0 1358.
- **Machine at 01:13.** `heavy-slots` 2; no owner.txt in slot 1 at that moment; load 2.81.
- **Code facts.** Every code fact in the kit was printed from the tarball extract, and each one is in the sidecar.
- **Not measured.**
  - The UniversalPrint.Tests total at BASE (the seat's S0).
  - Hosted T and the rules count at main (Tuesday's S2; kit B3105A's S2 read T 6591 and rules 1308 at this same main).
  - Anything at the print service.

DRAFT B3110: DONE
