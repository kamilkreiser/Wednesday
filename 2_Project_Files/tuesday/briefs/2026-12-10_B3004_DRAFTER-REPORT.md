STARTABLE: YES after the stamp. Kit X442 carries 7 BACKLOG items' code-only points (169 download half, 193, 132, 202 identity write, 203, 205, 191): 9 owned paths, 4 cells (6 rows), 3 mutants, one rule with a reply effect (Q1).

# B3004 DRAFTER REPORT: OXPd_2 Lane H part 2 (X442)

Drafter B3004 (claude-opus-5-5), Thu 2026-12-10, reads 23:07:29 to 23:15:30 AEDT (`date`). Writes: the kit, its `.measured`, this report (plus scratch under my session scratchpad). Kit file did not exist at start. Marks: MEASURED / RELAYED / DERIVED / PREDICTED.

## Outputs
- Kit `2026-12-10_B3004A_SEAT-X442_oxpd-lane-h2-graph-modules.md`: 10233 B. Stamp S1-S7 `____`, last line `READ-WHOLE-BY-TUESDAY: ____`.
- Sidecar `.measured`: 28 claims, 28 measured; `stamp_check.py <kit>` rc 0 (launch mode; the 14 repo aliases are sized at the stamp with `STAMP_CHECK_REPO`).
- Seat read list (by program, `git show 73a0af43:<path> | awk` ranges): CLAUDE.md 12166 B whole + ranges 44930 B = **57096 B** (kit itself 10233 B more).
- My own read list (template set + commission, `wc -c`): 60448 B, plus BACKLOG items extracted to scratch (10 items, ~30 KB) and source ranges.

## Facts measured
- main = `087be3f3ba9b8251d806ed97f546a18bd657afbf` (gh api GET 23:07:46), parent f66bed94, tree f3f997b8 = 73a0af43's tree (PR 291's head). All reading was done at 73a0af43 in the read-only x438 lane clone.
- Open PRs 0. X437 `a76762cd` is 1 ahead and 0 behind of main, 10 files, none in this kit's paths. `matching-refs/heads/b3004` is 0 (control b2836 is 4). `<project>/.tools/b3004a-x442` is absent. There are 0 `x442` names in Briefs. `heavy-slots` = 2. dotnet = 10.0.404. The `<src>` sha16 values are unchanged from X438's S6.
- `src/Datasec.Suite.AdminApi/UniversalPrint/` is free of every live lane. X437's file list has none of it, open PRs are 0, the records seats own only CLARIFICATIONS and BACKLOG, and X440/X441 write nothing in the repo. Nothing outside AdminApi references `Datasec.Suite.AdminApi` (git grep: 0; control: the csproj 1), so the Server does not call it. The UP items rank last for that reason.
- Expected hosted T at main = 6249 (73a0af43's hosted run, same tree; RELAYED from the B3002 verdicts). Tuesday re-reads it in S2.

## Items: in, how, rank (by what the Server calls)
1. **169 download half** (print, `PanelRoutes.cs:525`): the code refuses an item with no size before the fetch. **The F12 `over` collision is resolved**: that row's item gets size 5 and still ends TooLarge, because `ReadBoundedAsync` (`MF:217-218`) runs before the length check (`MF:187`). New row F11 `nosize`, the only red at BASE. Also one ODR line: an upload's stored name is not compared. Reply effect: a sizeless item on the print path answers 503 TryLater (`PR:527-529`) where it printed before (Q1).
2. **193**: one SPR line (a member named twice is read by its last copy). The **stale comment** `SB:132-133` becomes "absent, empty or only white space", the verdicts' M1 rule.
3. **132**: the ODR opening's "Nothing else." is narrowed to the four forms. One ODR limits line: no next-link length bound, and the ordinal repeat check (the case/escape repeat is RELAYED from the PR 50 review).
4. **202 identity store PATCH** (`CsaStore.cs:137-140`): pin cell E13 (429, 503) on E08's existing rig, plus one IR line. `src/Datasec.Suite.Identity/` is not X437's (X437 owns Identity.Entra).
5. **203**: pin cell D12 (`plain`, `plus`) and one UPR line. I chose to name the limit in the README, not to align the bounds (Q3).
6. **205**: four UPR lines: the padded expiry, the unverified signature, the signer's exception, deterministic signed text.
7. **191**: one UPR line: the submit takes any success status.

## Dropped or not taken
- **OneDrive download time-out cell**: it needs an async fake and a FileRig option (`FileFake.cs`). Changing a fake is out of scope by default (Q2), so it is not in the kit.
- **Graph README line (item 201)**, which verdict A lists as open under 202: **201 is CLOSED [x]** (PR 122, 82f12898, C-196). Verdict A's line is stale, and there is nothing to do.
- 193 "ids that end in a dot": a kept coordinator rule (C-122), not code. 169's ~488 MiB allocation: needs a measurement. The default Authorization header and the unbound download host are already in ODR:74-76 and ODR:85-87. 191's retry set and the first-service-run points need the service. 205's "not built" list is later slices.
- 257/264 (on B2994's H2 list) are not in this commission's candidate list and were not measured.

## Questions for Tuesday (defaults)
- **Q1** (kit Q1, S4) 169 refusal on the live print path: default **(a) refuse**, as part 1's ruled Q1 for upload. (b) drops the code and keeps text saying a sizeless item is taken.
- **Q2** Own `tests/Datasec.Suite.OneDrive.Tests/FileFake.cs` for the download time-out cell: default **(a) no**, it goes to a later kit (H3). Kit Q2 (a rig that cannot answer a row): default STOP q.
- **Q3** 203: default **(a) README limit + pin cell**. (b) aligning the bounds (lowering `PC:48` or raising `DM:49`) changes which certificates or assertions are taken; that is a design choice, so it is not taken.
- **Q4** Is the item set too wide for one G1 commit (9 paths, 4 test projects built)? Default: no. The code change is 2 lines; the rest is README text and pinning cells.

## UNMEASURED / PREDICTED
- No build. No cell or mutant text has compiled. D12's lengths are from a python model of `DM:195-229`: plain 126249 chars, plus 699662 (bound 262144; the mutant's 1048576 lets plus pass). This is DERIVED.
- E13 expects 5 requests, by analogy with E08's 400/403 rows (`ET:164`); PREDICTED.
- mResendAll's run time on the Identity rig is UNMEASURED.

## Outside the fences
None crossed. Git: only `show`, `grep`, `ls-tree`, `rev-parse` and `cat-file`, with `--no-optional-locks`, in the read-only x438 clone. GitHub: `gh api -X GET` only, under OXPd_2's GH_CONFIG_DIR. One `dotnet --version`. I opened no `4_Credentials`/`3_Access_Keys` file. One hook refusal ran nothing (an unquoted `======`). The old sidecar from my first `--init` was moved to scratch (`b3004/old.measured`), not deleted.

DRAFTER B3004: DONE
