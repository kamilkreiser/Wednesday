From Tuesday, Datasec / OXPd_2. **STATUS is the channel**; a question: last line `STOPPED: NEEDS TUESDAY <q>`. **Seat X491 (kit B3114A): text lane T1**: one commit on a new branch `b3114a/x491-oxpd-t1-texts` off main that changes comments, summaries and one README only, closing BACKLOG items 508, 510, 511, 512, 513 (first half) and 514. ZERO behaviour change: no code line, no cell, no csproj, lock or solution file. OXPd 1.x and shared libraries; none is OXPd2-only. The drafter wrote no code and compiled nothing; every new text below was applied by the drafter to scratch copies of main's files only to measure anchors and blobs. A failure traced to this text is a STOP q.

## WHY (MEASURED by drafter B3114: `gh api -X GET` and a tarball of main 16066f1a parsed by `python3 -I` in the drafter's scratchpad; `<project>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2`)
- Sweep B3108 section T1 names this lane STARTABLE (commission B3114-B3117: Kam's standing "as many agents as you can" to 2026-12-25).
- **508** (`<project>/BACKLOG.md:4111`): `SEC:7` "(a client id and its secret, which HP takes on a register and never" / `SEC:8` "gives back)". HP's contract (`contracts/oxpd1/hp/http__www.hp.com_schemas_imaging_OXPd_service_security_2025_01_29/security.xsd:81`, under `clientSecret` at :76): "This is a write only property. ... a Get will not return a value."; `clientId` (:63-75) carries no such line.
- **510** (`BACKLOG.md:4127`): `IRM:31-32` "...because it needs the card key, which this / library never holds." The library's own maker reads the key: `IRM:42` and `src/Datasec.Suite.Identity/WorkpathCardBlobCodec.cs:35` "A maker that reads the card key from this source on every call."
- **511** (`BACKLOG.md:4135`): `CBC:4-5` "(the card key's holder, another component's: it needs the secret store's key and is not in / this library)"; `CBC:15` "(null when the user has none)" with no word of what a maker does then: the library's maker refuses null or empty mail (`WorkpathCardBlobCodec.cs:80-82`, `ArgumentException`), and the store turns any maker throw into `CodecFailed` (`src/Datasec.Suite.Identity/CsaStore.cs:311-313`).
- **512** (`BACKLOG.md:4143`): `IRM:63-73` (the paragraph "Every call returns its typed result ...") sits under `IRM:39` `## The card blob maker`. Before pull request 311 it sat right after the store's paragraph (README at that PR's base 87793291, lines 37-39, GET).
- **513 first half** (`BACKLOG.md:4151`): `OAR:11` "Every serial, address, user name and password is SYNTHETIC, defined once here"; the device address is loopback at `OAR:91` (`https://127.0.0.1:7627/x`) and `OAR:167` (`"127.0.0.1"`). The second half (`tests/Datasec.Suite.Server.Tests/Oxpd1RegisterOwnedReaderVerbTests.cs:16`) is X490's file: OUT (lane T2).
- **514** (`BACKLOG.md:4159`): `PBT:5` "its three names"; `src/Datasec.Suite.SignIn/PhoneBadge/PhoneBadgePolicy.cs:17` names four. This file's cells cover off, nfc, nfc-or-phone (`PBT:11`, `:18-19`); the fourth name's cells are in `tests/Datasec.Suite.SignIn.Tests/PhoneProximityLevelTests.cs` (`:11`, `:26`).
- **PRIOR WORK** (drafter, GET 02:27-02:33): main `16066f1a7907f116d255acfae6a6fecd4f98d05f`; open PRs: 319 only (X489's UP-A, 12 Universal Print paths). **Re-measured 02:35:52: PR 319 MERGED, main = merge_commit_sha `fc48e96ccb54ed68b75d74865a403fe4208135c8`** (compare: ahead 1, 12 paths, overlap with OWNED 0, control `CloudIppClient.cs` found; the 5 BASE blobs unchanged by GET at fc48e96c; its push run ci 48814560579 in_progress, T UNMEASURED: PREDICTED 6614, rules 1315 from PR 319's head run 48809382015); `matching-refs/heads/b3114a` 0 (control `heads/b3050a` 1); branch `b3105a/x487-oxpd-flow1-serverhost-wiring` is ahead 1 of main and touches 13 paths, none of this lane's.

## SPEC (CLOSED; anything else is a STOP q)
Apply exactly these anchored replacements to the five files at BASE (each OLD found exactly once, else STOP q). Then each file's `git hash-object` must equal its FINAL blob in PLACES (the drafter's measure of the same edit on main's bytes); a mismatch: STOP q.
1. **`SEC` (508)** OLD `/// an id, a name, the OXPdHMAC endpoint authorization (a client id and its secret, which HP takes on a register and never` NEW `/// an id, a name, the OXPdHMAC endpoint authorization (a client id, and a secret that HP takes on a register and never`
2. **`CBC` (511)** OLD (lines 4-5):
```
/// The card blob maker (the card key's holder, another component's: it needs the secret store's key and is not in
/// this library). For a card it gives the search prefix, the part of the stored blob that depends on the card only,
```
NEW:
```
/// The card blob maker. It needs the card key: the library's own maker, <see cref="WorkpathCardBlobCodec"/>, reads it
/// from an <see cref="ICardKeySource"/> the host hands in, once per call, and the store takes any maker it is handed.
/// For a card it gives the search prefix, the part of the stored blob that depends on the card only,
```
OLD (line 15): `    /// <summary>The whole stored blob of the card for a user with this mail (null when the user has none).</summary>` NEW:
```
    /// <summary>
    /// The whole stored blob of the card for a user with this mail (null when the user has none). The library's own
    /// maker refuses a null or empty mail with an <see cref="ArgumentException"/>; the store reads any throw of a
    /// maker as <c>CodecFailed</c>.
    /// </summary>
```
3. **`IRM` (510)** OLD (lines 31-32):
```
The card blob itself is made by an `ICardBlobCodec` the caller hands in, because it needs the card key, which this
library never holds. The store checks its answers: a prefix of exactly 62 characters and a blob of exactly 64
```
NEW:
```
The card blob itself is made by an `ICardBlobCodec` the caller hands in. It needs the card key: the library's own
maker, `WorkpathCardBlobCodec` (below), reads the key from an `ICardKeySource` the host hands in, once per call, and
keeps no key. The store checks its answers: a prefix of exactly 62 characters and a blob of exactly 64
```
4. **`IRM` (512)**, after 3: the 11 lines from `Every call returns its typed result, or throws` to `card, blob, user, mail, name or token.` and the ONE blank line after them are cut, and put back, with one blank line before them, right after the line `must be an identifier and is sent in its lower-case form.` (no word changed: the moved lines are byte-equal).
5. **`OAR` (513, first half)** OLD `/// UNMEASURED. Every serial, address, user name and password is SYNTHETIC, defined once here, and no cell prints one.` NEW:
```
/// UNMEASURED. Every serial, user name and password is SYNTHETIC, defined once here, and no cell prints one. The device
/// address is the loopback address 127.0.0.1; the callback address is a synthetic name under example.test.
```
6. **`PBT` (514)** OLD `/// <summary>The phone badge proximity setting: its three names, its refusal and what each rule takes as proximity.</summary>` NEW:
```
/// <summary>
/// The phone badge proximity setting: three of its four names (the fourth, <c>nfc-or-phone-or-ble</c>, has its cells in
/// <see cref="PhoneProximityLevelTests"/>), its refusal and what each rule takes as proximity.
/// </summary>
```
Every OLD and NEW line ends in a line feed; no carriage return; ASCII only; every NEW comment line is 122 characters or fewer (the longest existing comment line of these files).

## LIMITS (into the PR body)
L1 text only: no test can see these lines, so the proof is the blob match, the comment-only check and the censuses, not a red cell. L2 513's second half, 507, 509 and `src/Datasec.Suite.Adapters.Oxpd1.Agents/Action/README.md:11-12` stay open (lane T2, after X490). L3 other test summaries that call a loopback address SYNTHETIC (e.g. `tests/Datasec.Suite.Adapters.Oxpd1.Tests/ScanTests.cs:14`) are not in BACKLOG and not in this lane (UNMEASURED whether each is loopback).

## PLACES
**BASE** = main as S2 names it. `<lane>` = `<project>/.tools/b3114a-x491`; `<clone>` = `<lane>/clone`; `<src>` = S6's tool folder (READ-ONLY); `<briefs>` = `<project>/1_Project_Definition/Briefs`. Aliases: `SEC` = `src/Datasec.Suite.Adapters.Oxpd1/Oxpd1Security.cs`, `CBC` = `src/Datasec.Suite.Identity/ICardBlobCodec.cs`, `IRM` = `src/Datasec.Suite.Identity/README.md`, `OAR` = `tests/Datasec.Suite.Adapters.Oxpd1.Tests/OwnedAccessoryRegistrationTests.cs`, `PBT` = `tests/Datasec.Suite.SignIn.Tests/PhoneBadgePolicyTests.cs`. Never `cd`; no port. dotnet `<project>/.tools/dotnet/dotnet` (10.0.404). Heavy owner word `x491`; labels start `x491-`.
**OWNED PATHS** (`<lane>/gate/owned_x491.txt`, `LC_ALL=C sort`, 5 lines, sha256 `0abe88fb0ab6ab1dcb911e75d457ab1f818fae46de5605da7c0be81ed99c12f5` as the drafter MEASURED; `git diff --name-status --no-renames BASE`): `M` `SEC`, `CBC`, `IRM`, `OAR`, `PBT`. **Any other: STOP.**
**BLOBS** (path: BASE blob first 10 hex -> FINAL blob 40 hex, drafter MEASURED by `git hash-object --no-filters`; BASE also by GET contents): `SEC` 867889a4ec -> 85ce3e59a66be6b40193c1e231ca1959baf2df0b; `CBC` f306f56ca8 -> 7a5ec60fadbf8227a9db65cc95b28be14af605e5; `IRM` b084d797b5 -> 17044aa23970b83a3734b78dab3ae3a96b051068; `OAR` 58cd450d96 -> 68b5594f5cca03939506145c3ec29bdde9175715; `PBT` 8cbc1c2648 -> 65435737767734b5e828e8cc057d94beb3b6985e.
**PARTITION** (breach = STOP): live at drafting: X490 (kit B3111A, 13 paths in `<project>/.tools/b3105a-x487/gate/owned_x487.txt`, test project `Datasec.Suite.Server.Tests`) and PR 319 (12 paths, GET `pulls/319/files`, test project `Datasec.Suite.UniversalPrint.Tests`; merged 02:35, so now part of main, still 0 overlap). Drafter's program: 0 path hits, 0 test-project hits against both; planted `src/Datasec.Suite.Server/ServerHost.cs`, `src/Datasec.Suite.UniversalPrint.Cloud/CloudIppClient.cs` and `tests/Datasec.Suite.Server.Tests/PLANTED.cs` each fired 1. Sibling lane C1 (B3115, if launched) edits other files of `Datasec.Suite.SignIn.Tests` (no shared path; only the totals move: Main-moved rule).
**TEST PROJECTS** (drafter's census of 60 csproj): edited Adapters.Oxpd1.Tests (`OAR`), SignIn.Tests (`PBT`); `SEC`'s project rebuilds Adapters.Oxpd1.Tests, Lab.Tests, Onboarding.Tests and Server.Tests (X490's: rebuilt only, never edited or run alone here, UP-A's stamped shape; Q3); `CBC`'s rebuilds Identity.Tests only; `IRM` is not compiled.

## REFUSE AT ONCE (Step 0)
A Stamp slot unfilled or last line not `READ-WHOLE-BY-TUESDAY: DONE`; `<lane>` exists; `matching-refs/heads/b3114a` not 0 (control `heads/b3050a` must read 1; a 0 there means the instrument failed: STOP q); main neither S2's BASE nor a main whose changed paths since BASE miss all 5 OWNED; dotnet not 10.0.404; an `x491` name in `<briefs>` but this seat's; a BASE blob of an OWNED path not as BLOBS names it (re-print every WHY pointer by `awk NR==`; a mismatch: STOP q).

## THE WORK
0. FIRST line of `<briefs>/2026-12-12_B3114A_X491_STATUS.md`: `PROGRESS B3114A-X491: PENDING`; REFUSE AT ONCE; `cp -n` kit to `<briefs>`, `cmp`. Each step appends `WORKING: Step <n> <what> <clock>`, the clock by `date` in the same command.
1. **Setup**: `<lane>/{logs,scratch,_quarantine,gate,keep}`; `python3 -I <src>/clone.py '<clone>' seat`; `git -C '<clone>' switch -c b3114a/x491-oxpd-t1-texts origin/main`; HEAD = BASE else STOP. Write `owned_x491.txt` by program, sha256 as PLACES. Every restore, build and test through `python3 -I '<src>/heavy.py' '<lane>' x491 <label> '<clone>' CI=true -- <dotnet ...>` (`-c Release -p:NuGetAudit=false`, restore `--locked-mode`; it queues for a slot, never a STOP). Print the totals at BASE of `Datasec.Suite.Adapters.Oxpd1.Tests`, `Datasec.Suite.Identity.Tests`, `Datasec.Suite.SignIn.Tests`: `S0a`, `S0i`, `S0s` (a 0: STOP).
2. **The texts**: SPEC 1-6 by ONE program in `<lane>/scratch/` (anchored replace, count asserted 1, the move of SPEC 4 by its two anchor lines, each asserted 1). Print each file's `git -C '<clone>' hash-object --no-filters <path>`: all five equal BLOBS FINAL, else STOP q.
3. **Proof**: (a) COMMENT-ONLY by program over `git diff -U0 BASE`: every `+`/`-` line of a `.cs` file starts, after blanks, with `///`; `IRM`'s removed and added lines differ, as multisets, by SPEC 3's 2 old and 3 new lines only (so SPEC 4 moved bytes only). Control: the same program over a scratch copy of `PBT` with `public sealed class` changed to `public class` fires. (b) Censuses with `/usr/bin/grep -c -i` at the head, each 0, each control (the same grep at BASE, `git show BASE:<path>`) 1: `its secret, which HP` in `SEC`; `another component` in `CBC`; `never holds` in `IRM`; `Every serial, address` in `OAR`; `its three names` in `PBT`. (c) `IRM` order: `grep -n` of `^Every call returns its typed result` is below `^## What the store does` and above `^## The card blob maker` (drafter: 9, 40, 52). (d) ONE build each and ONE run each of the three test projects: totals `S0a`, `S0i`, `S0s` unchanged, `failed: 0`, build `0 Warning(s)` `0 Error(s)`.
4. **No mutants**: no behaviour line changes, so no cell can go red; Step 3 (a)-(c) with their controls stand in. Record it in STATUS.
5. **Chain**: OWNED by program (plant `src/Datasec.Suite.Server/ServerHost.cs` in a scratch list: fires); lock files equal BASE; ONE whole run (`dotnet restore ... --locked-mode` label `x491-whole-restore`, then `dotnet test --solution '<clone>/Datasec.Suite.slnx' -c Release -p:NuGetAudit=false` label `x491-whole`, `TIMEOUT=2400`) `failed: 0`, total printed (PREDICTED = S2's T; X490's kit classes 247 and 204 are RECORDED, never a STOP); `python3 -I '<clone>/build/repo_rules.py' '<clone>'` clean at S2's rules count (no file added).
6. **CHECKS**: the commit message in `<lane>/scratch/commit_msg.txt`; over it and the added lines: `python3 -I '<src>/words.py'` exit 0 (drafter: the 30 added lines clean; `--control` 13 of 13); 0 hits of `(?i)(?<![A-Za-z0-9])X4[0-9]{2}(?![0-9])` and `(?i)(?<![A-Za-z0-9])B3[0-9]{3}(?![0-9])` (controls fire); non-ASCII 0; no person's name.
7. **Commit, push, hosted**: ONE commit `-F` (subject `Texts: six stale comments and one README paragraph, no behaviour change`; body: each SPEC item in one line with its BACKLOG item number, L1-L3); the repo's configured identity only (never `git -c user.*`); `git push origin HEAD`; `python3 -I '<src>/hosted3.py' <sha40> '<lane>/logs' --wait` with S2's values. A FAIL row that is only "a check run beside the four" or "a job name twice" with every count row OK is RECORDED, not a STOP (the drafter saw exactly those rows on main's push run and on PR 319's head, every count OK). **Main moved** (PR 319 or X490 may land first): rebase (a conflict on an owned path: STOP), Steps 1 (blobs, WHY pointers), 2 (blobs), 3, 5 again; T and rules from that main's own push run; push `--force-with-lease=<branch>:<last pushed sha>`. Any other hosted red: STOP, never re-run.
8. **CONTEXT**: ~70% no new step; ~75% `<briefs>/2026-12-12_B3114A_X491_HANDOVER.md`, last line `HANDOVER B3114A-X491: next <step> | done <steps>`.
9. STATUS: PRIOR WORK, blobs, comment-only and censuses with controls, the three runs, the whole run, hosted; NOT RUN (any device, tenant or service). **LAST LINE:** `READY B3114A-X491: <sha40>` | `STOPPED: NEEDS TUESDAY <q>` | `BLOCKED: <why>` | HANDOVER.

## READ LIST
Whole: `<project>/CLAUDE.md`. Ranged at BASE (by `git show BASE:<path>` piped to `sed -n`): `src/Datasec.Suite.Adapters.Oxpd1/Oxpd1Security.cs` 1-12; `src/Datasec.Suite.Identity/ICardBlobCodec.cs` 1-17; `src/Datasec.Suite.Identity/README.md` 1-80; `tests/Datasec.Suite.Adapters.Oxpd1.Tests/OwnedAccessoryRegistrationTests.cs` 1-30; `tests/Datasec.Suite.SignIn.Tests/PhoneBadgePolicyTests.cs` 1-25.

## HOLDS
`heavy.py` queues, never a STOP. No device, tenant, Azure or HP action; no human message; no Jira; no PR opened, edited or merged (Tuesday's); no BACKLOG or CLARIFICATIONS edit (records seats'); quarantine, never delete; no seat id or person name in the repo; no history.md entry: STATUS only.

## Questions with defaults
Q1 514's words: (a) "three of its four names (the fourth ... has its cells in PhoneProximityLevelTests)", as SPEC 6; (b) the reader's one-word fix "its four names". Default (a): this file's cells cover three names. Q2 512's shape: (a) the paragraph moves back after the store's paragraph, as before pull request 311; (b) a heading of its own. Default (a). Q3 508's transitive rebuild of `Datasec.Suite.Server.Tests` (X490's test project, rebuilt, never edited): (a) kept, as UP-A's stamp kept the same shape; (b) drop 508 to T2. Default (a). Q4 an OLD not found once or a FINAL blob mismatch: (a) STOP q. Default (a).

## Stamp
- (S1) STAMP: Tuesday s569 at 02:49 (pipeline: sweep B3108 lane T1 -> s569 commission B3114-B3117 -> drafter report last line 'DRAFT B3114: DONE' -> stamp by s569). Kit read whole by Tuesday s569 with the Read tool (106 lines). WHY claims printed at main fc48e96c by s569 (gh GET contents): WorkpathCardBlobCodec.cs:80-82 throws ArgumentException on null or empty mail; CsaStore.cs:311-313 turns any maker throw into CsaStoreException(CodecFailed); PhoneBadgePolicy.cs:17 names four values (off, nfc, nfc-or-phone, nfc-or-phone-or-ble). Main moved from the drafting base 16066f1a to fc48e96c (PR 319, 12 Universal Print paths, none of the 5 OWNED: drafter's GET compare, BLOBS unchanged). No stamp correction to the kit's text.
- (S2) BASE (main sha40; hosted `--total`, `--rules`, `--skipped-linux`, `--skipped-windows`, `--unit`, `--floor`, `--guard-linux`, `--guard-windows`, `--hardened-scan`; drafter MEASURED by hosted3.py without --wait: main 16066f1a push run ci 48794206242 total 6591 both legs, RULES clean 1308, skipped 4 and 21, unit and floor 168, guard 50 and 51, every count OK; PR 319 head e3cc1f80 run 48809382015 total 6614, RULES 1315; main moved to fc48e96c (PR 319 merged) at 02:35:52, its push run in progress at drafting: Tuesday reads its own values; a comment-only lane adds 0 to both): BASE = main fc48e96ccb54ed68b75d74865a403fe4208135c8 (PR 319's merge, by s569's merge receipt and gh pr view). Hosted values read by Tuesday s569 from that main's own push run 48814560579 (hosted3.py without --wait, job logs grepped): --total 6614 (linux and windows, two lines each) --rules 1315 --skipped-linux 4 --skipped-windows 21 --unit 168 --floor 168 --guard-linux 50 --guard-windows 51 --hardened-scan (NEUTRAL-EXPORT and NEUTRAL-SCAN-REACH lines present). This lane adds 0 to every value. If main moves again before your push: the Main-moved rule; T, rules, unit and floor from that main's own push run.
- (S3) PANES AND SLOT: Allowed beside you: %0 (Tuesday), %2333 Datasec/OXPd2-X490 (kit B3111A; owns 13 paths in <project>/.tools/b3105a-x487/gate/owned_x487.txt, test project Datasec.Suite.Server.Tests; overlap with your 5 = 0 by the drafter's program, planted control fired). X490 is re-running mutants on a rebase and holds a heavy slot; heavy.py queues you for the other. Other seats Tuesday may launch beside you (C1, ONB, PNL, LAB, RG, records R460/R461) each own disjoint paths; C1 edits other files of Datasec.Suite.SignIn.Tests (only totals move).
- (S4) Q-ANSWERS: Tuesday s569 rulings, the drafter's defaults: Q1 (a) 'three of its four names ...' as SPEC 6. Q2 (a) the paragraph moves back after the store's paragraph. Q3 (a) 508 kept: Server.Tests is rebuilt only, never edited or run alone, as UP-A's stamp kept the same shape. Q4 (a) STOP q.
- (S5) MODEL-AND-LEVEL: claude-opus-5-5 (models_latest.json levels.opus, read by Tuesday s569), BRIEF_SEAT_LEVEL=opus -- model-routing.md row C3 (OXPd lane, as every OXPd seat this week) -- P1 no -- gauge 7d 94% (launch with WED_USAGE_STOP=100 per the 2026-10-20 grant).
- (S6) TOOLS-SHA (drafter's sha256 first 16 hex: clone.py 6dc8394528ea9f94, heavy.py df9add82469efad0, hosted3.py 969fe376db2f8823, words.py 1863886bb7e2a421, folder `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s487/d2830/kit-tools-a`; dotnet 10.0.404): <src> = /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s487/d2830/kit-tools-a (READ-ONLY); sha256 first 16 hex by Tuesday s569 (shasum -a 256): clone.py 6dc8394528ea9f94, heavy.py df9add82469efad0, hosted3.py 969fe376db2f8823, words.py 1863886bb7e2a421 (= drafter). dotnet 10.0.404.
- (S7) HARD-STOP (start, push-by, READY-by, stop): PUSH-BY 05:30; READY-BY 06:30; HARD STOP 07:30 AEDT Sat 12 Dec 2026 (Tuesday s569's own estimates: no outside deadline binds this lane; right over quick, a slip is a STATUS line, not a skipped check).
- (S8) SHARED FILES: OWNED 5 paths as PLACES lists. No other lane owns any of them. Shared machine resources: the heavy slots (heavy.py) and the load waiter.

READ-WHOLE-BY-TUESDAY: DONE
