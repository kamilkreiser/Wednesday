# VERDICT B2962 on seat X418 (kit B2960A), G2 round 1 of 2, CODE-ONLY tier
Gate run Thu 2026-12-10 09:06 to 09:08 AEDT (`date`). Head `17f0e45642e9e2264a1973470633e2dd0d7b8eeb`, BASE `e6342f79`, main now `23db7f7a`. Read only.

## FOUND
| # | Severity | file:line | Instrument |
|---|---|---|---|
| F1 | Minor | src/Datasec.Suite.Adapters.Oxpd1/README.md:56 (not in the diff) | `git grep -n -i -F 'seven committed bindings'` at the head: the same stale count as TS:28 ("Over every operation of the seven committed bindings"); 14 bindings are committed (below). Outside the owned paths and outside BACKLOG 458's three texts, so the seat was right not to touch it; it needs its own kit. |
| F2 | Minor | src/Datasec.Suite.Adapters.Oxpd1.Agents/Action/README.md:6 (not in the diff) | `git grep -n -i -F 'in this repository yet'`: "no contract file of the action agent is in this repository yet, so the constants cite the jar" is untrue after 1.9 (4 action files are in `hp/` and `inputs.sha256`). The kit's PARTITION gives the Action README to queued X417, so route it there. `cite the jar` itself: 0 hits repo-wide. |
| F3 | Observation | contracts/oxpd1/README.md:9-10 | "the other 11 ... come from 1.9.0 alone and have no pair here": the repo cannot show that no 1.8.4.1 file exists for `faults.xsd`. No 1.8.4.1 file list was read (kit UNMEASURED, Q1 a, STATUS FOR RECORDS says so). No old wsdl or xsd imports `faults.xsd` (git grep), which is consistent but not proof. Accepted as declared. |
| F4 | Observation | src/Datasec.Suite.Adapters.Oxpd1/README.md:216 and src/Datasec.Suite.Lab/Commands/Oxpd1/README.md:316 | "unchanged from 1.8.4.1 apart from line endings" survives, scoped to "the services used" (Test, CertificateManagement, UIConfiguration, DeviceInfo...). Those are among the 35 pairs, so it stays true. No action. |
| F5 | Observation | STATUS D3 | The head was not rebased (main moved after the push). Compare vs main: diverged, ahead 1, behind 1. The merged tree is PREDICTED 6184 / 1211, not measured; it is for Tuesday at the merge. |

No Blocker, no Major.

## TESTED
1. Q1, each new sentence true at the head tree (`git ls-tree`, `git grep`, by me):
   - `contracts/oxpd1/hp`: 46 files; `inputs.sha256`: 46 lines.
   - 11 files of 1.9 = domain_action 1 + faults 1 + service_action 3 + service_actionagent 3 + service_security 3 = 11; 46 - 11 = 35. README:9-10 true; README:24-26 "11 files" true; README:13-14 "35 pairs" untouched and true.
   - 14 `*Soap12Binding.wsdl`, each holding 1 binding and 1 port (14 / 14 / 14); `StubDevice.cs:237` pins `ports != 14`. So `seven bindings` at README:16 (first set) is untouched and true of that set.
   - AN:4-7: the three actionagent files and `actiondomain.xsd` are all under `hp/` and listed with a SHA-256 in `inputs.sha256` (4 action/actiondomain lines, plus faults and action service). Both new AN sentences true. "these constants are copied from them" matches the file's own claim and PR 284's read-back.
   - TS:28 now gives no count: true.
2. Q2, old claims: `unchanged from 1.8.4.1 apart from line endings), the jar` 0 in README; `the 35 pairs are byte-equal` 1; `in this repository yet` 0 in AN; `seven committed bindings` 0 in TS; `cite the jar` 0 repo-wide. Residuals are F1, F2, F4 only. Rest of contracts/oxpd1/README.md read whole (lines 1-65): no other sentence made untrue by 1.9.
3. Q3: the diff has exactly 3 M (BASE compare, by `git diff --name-status --no-renames` and by GitHub compare: ahead 1, behind 0, same 3 files); numstat 2/1, 2/2, 1/1 (= prediction); 5 added lines widths 114/113/117/87/103 (by `awk length`); non-ASCII bytes in the diff 0; AN changed lines all begin `///`; no constant, code or test-logic line touched (the TS change is inside a `<summary>`).
4. Q4: hosted push run 48413711798 on this head, all 4 jobs success, attempt 1 (job logs by GET with `--allow-escape-sequences`): linux `total: 6175` x2, `failed: 0`, `0 Warning(s)`, GUARD clean (48 files); windows `total: 6175` x2, `failed: 0`, GUARD clean (49 files); rules `RULES: clean (1209 files)`, floor 162/162; secret-scan `no leaks found` x3. No open PR for the branch (GET, 0); branch tip by GET = the head.
5. Q5: no B-number, seat id or name in the 5 added lines (0 hits) or in the commit message; commit message true at source (fourteen bindings, 35 / 11, SHA-256 listing); identity configured (`Kam Kreiser`, equal author and committer) with the required Co-Authored-By trailer. STATUS D1 TRUE: the Oxpd1.Tests csproj lines 10-11 reference only Adapters.Oxpd1 and Logging, so the kit's "builds AN's project too" was wrong; the seat built AN's project itself. STATUS claim of PR 284 timing: main by GET = `23db7f7a`, PR 284 touches 2 AGT files only.
6. Against main `23db7f7a` (`git diff --name-only` of the merge-base range and GitHub compare): behind 1, PR 284's two paths vs this branch's three paths share none. PR 284's cells (`ActionNamesReadBackTests.cs`, `SecurityNamesReadBackTests.cs`) read the constants of `Oxpd1ActionNames`/`Oxpd1SecurityNames` and `hp/` XML files only (`Load(...)` of actionagent.wsdl/xsd, ActionAgentSoap12Binding.wsdl, actiondomain.xsd, common.xsd, security.xsd); they read no comment line of AN, nor the README or TestServiceTests, and no `inputs.sha256`. The change cannot break them.

## NOT TESTED
- Any local build or run (forbidden here). The merged tree (head onto `23db7f7a`) hosted numbers: PREDICTED 6184 / 1211, not measured; `git merge-tree` was refused by the seat's hook as a write verb, so cleanliness rests on the disjoint path lists above.
- Whether 1.8.4.1's jar holds `faults.xsd` (F3). Jar signature, CodeQL (not run locally, as STATUS says).
- Seat-side steps beyond the commit (words.py, planted-byte controls, local rules run): STATUS claims, not re-run.

## HOW
`git -C <seat clone>` read verbs (show, diff, grep, ls-tree, rev-list, merge-base) and `gh api -X GET` on datasecau/OXPd_2 with the project `GH_CONFIG_DIR`; no fetch, no write in the repo; scratch only under the scratchpad.

GATE B2962-X418: GO WITH FINDINGS
