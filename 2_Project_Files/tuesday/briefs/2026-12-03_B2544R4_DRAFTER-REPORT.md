STARTABLE: YES WITH the seven open slots stamped, the three MEASURED slots re-read, and main cea60291's check-runs read 7 of 7 success at the stamp (4 of 7 done at 17:22:16); this is the LAST revision (Q20), and a later landing or word goes to the next records pass

# B2544 lane R: OXPd records kit R396 v3.3, the last revision (supersedes v1, v2, v3, v3.1 and v3.2), drafter report

The drafter was read-only, on Opus, for Tuesday s371. The coordinator said this is the last revision. The first `date` print for v3.3 was `Thu  3 Dec 2026 17:20:04 AEDT`, and main was re-read at 17:22:16.

**The kit**
- Path: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-03_B2544R4_SEAT-R396_oxpd2-records-v3-3.md`
- 878 lines, 0 bytes above 126, sha256 `29d7746c...`.
- Sidecar: 137 of 137 claims measured; `stamp_check` rc 0.
- `grep -c -E '_{4}'` prints 8 (the seven open slots and READ-WHOLE).
- The earlier kits are unchanged: v3 `a85e1e63`, v3.1 `5d0be6d4`, v3.2 `f87f34a8`. Do not launch any of them.

## Landings carried: pull requests 141 to 158 (18 squash commits, main `b7608eca` to `cea60291`)
**New in v3.3: pull request 158 (X225), recorded as C-L158**
- I read the merge back by GET:
  - squash `cea60291`, merged 17:19:37 AEDT;
  - one parent, `95448d0c`; committer GitHub;
  - tree `29e1b67a`, which equals the tree of the tested merge `b7103de9` (parents `95448d0c` and `349b55dd`); the head's own tree is `7fc96789`;
  - 2 files, 6 lines added and 4 removed;
  - the head's CodeQL reads "No new alerts".
- Gate: B2551 GO WITH FINDINGS @ 349b55d. Its I-1 to I-5 are information only, and C-L158 says none needs code.
- The cancelled first run is recorded as you asked. Run 47047487415 (pull_request, head `349b55dd`) reads `completed cancelled` by GET. Its `updated_at` is 06:10:49Z; I did not measure your 06:10:39Z. The head's check-runs hold one cancelled and one successful `linux` run, and the same for `windows`.
- What it closed:
  - **Owed item N1** loses the gate's m-1 (the README's Graph base-address row is corrected).
  - **Owed item N3** loses F7 (the routes' summary is corrected).
  - F8 and the module README's Universal Print "Not built" line stay in N3.
  - C-L149, C-L152 and C-L156 now say this.
- Main `cea60291`: at 17:22:16, 4 of 7 check-runs had completed success; `Analyze (csharp)`, `linux` and `windows` were still in progress. Open PRs: 0. The kit's P-G bounded re-read stops the seat on anything that is not success.
- `95448d0c` read 7 of 7 success at 17:20:54.

## Checks
- Scanner: 0 problems on 354 record lines and 21 Jira lines.
- His quotes: 23 of 23 EQUAL. Card literals: 22 of 22. REG-OLD: equal.
- PRIOR WORK (a): 0 hits over 58 texts.
- PRIOR WORK (b) adds `cea60291`, `pull request 158`, and the 141-to-158 history marker, each reading 0. History markers from earlier versions (141 to 157, 156, 154, 148, 147) also read 0.
- Counts: 25 C-entries (C-227 to C-251 expected), 6 ticks, 6 notes, 12 items (295 to 306), 6 comments.

## Questions
- **Q19:** answered — the PR 158 landing above.
- **Q20 (new, your ruling):** this is the last revision. No later landing or word re-drafts it. At the stamp, check only that `cea60291` reads 7 of 7.

## Disclosure
- Sidecar lines whose literal was already in v3 to v3.2 are carried from those sidecars; the new literals were measured fresh.
- Only the kit, its sidecar, this report and my scratch were written. No project, git, Jira or GitHub write.

DONE B2544R: /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-03_B2544R4_SEAT-R396_oxpd2-records-v3-3.md
