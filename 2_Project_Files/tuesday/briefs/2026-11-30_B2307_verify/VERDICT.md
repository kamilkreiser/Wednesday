GATE B2307: GO WITH FINDINGS @ 4f7e573 on main fc6910a

# Gate B2307 (G1, Opus, read-only): OXPd lane N4 onboarding v1, kit B2294, seat X135, round 1 of 2

Re-commissioned by Tuesday s347 (the s346 reader rotated at 09:51 without output; nothing of its scratch was used: this
gate's scratch is `fleet/state/s347/d2307/`). Reads from 09:55:46 to 10:26:29 AEDT 2026-11-30 (`date`). gh under the
OXPd GH_CONFIG_DIR, `gh auth status` logged in (account kamilDatasec), GET only. No PR, comment, merge, alert change,
Jira, Azure, device, tenant or host. The project folder was read with git read verbs only.

**The verdict is on the COMMIT (GO WITH FINDINGS). The LANDING is on HOLD by M1**: main fc6910ab's own push run is not
green at the gate's last read (linux cancelled at its 15-minute bound with Server.Tests hung; a main-side fact, not of
this commit). landing.txt makes a PASS of main's run the first condition.

## Inputs, as read

- main = `fc6910abf5d5acf02ebdc66158ee5bc3e5203f5b` (matching-refs/heads/main at 09:55:46 and again at 10:26:29), one
  parent b9f496d9, tree 9188f7f2 (= PR 91 head d558e07f's tree). PR 91 merged 22:49:48Z; open PRs 0.
- head = `4f7e573423809e641b0b901df5f8917eeecad628` (matching-refs/heads/b2294: one row, at both reads), one parent
  b9f496d9, tree 0505f24a (899 files). compare fc6910ab...4f7e5734: diverged, ahead 1, behind 1, merge base b9f496d9,
  11 files (10 added, 1 modified), all under the two Onboarding folders.
- Scratch clone: `git clone --no-hardlinks` of the seat's clone (a read of it), then d558e07f fetched from gate B2304's
  scratch clone; `git merge-tree --write-tree --merge-base b9f496d9 d558e07f 4f7e5734` rc 0 -> expected merge tree
  `67eab064d559cd1bcc0c0ee74186c3430bbe0003` (899 files); `read-tree -m -u` of it into the scratch clone for the probe.
- Read whole: the commission, the kit (273 lines, three pages), the STATUS (235 lines), B2304's landing folder, and the
  11 files at the head (all six source files, the README, the fake; the cell files in part: B01 to B07, U07, U08 whole).

## Findings by severity

**M1 (Major, LANDING-BLOCKING, not of this commit): main's push run is red.**
FOUND: fc6910ab's `ci` push run 46319942231 concluded `cancelled`: job linux 141525478359 cancelled, step `test`
cancelled, 22:49:54Z -> 23:05:09Z (ci.yml:27 `timeout-minutes: 15`). Its log (403 lines, GET jobs/141525478359/logs):
30 `Running tests from` lines, 29 `passed` lines; Datasec.Suite.Server.Tests started 22:52:24Z and never reported;
`##[error]The operation was canceled.` 23:05:06Z; orphan `Datasec.Suite.Server.Tests` terminated. windows, rules,
secret-scan success; CodeQL (dynamic run 46319942219) success. TESTED: by GET only (check-runs, run, jobs, the linux
job log). NOT TESTED: why Server.Tests hung (PR 91's own PR run passed Server.Tests: linux 46s 296ms, RELAYED from
B2304); hosted3.py on fc6910ab NOT RUN by this gate (the commission: Tuesday reads it). HOW: `gh api -X GET
repos/datasecau/OXPd_2/commits/fc6910ab.../check-runs`, `actions/runs?head_sha=fc6910ab...`, `actions/runs/46319942231/jobs`,
`/usr/bin/grep -i -c` over the saved log (control: `Running tests from` 30). This commit is NOT in fc6910ab, so the red
is main's. Consequence: MAIN MOVES (ii) is not met; landing.txt says HOLD until main reads PASS; whether to re-run
main's run is Tuesday's (the B2134 ANSWER-1 shape: a Server.Tests hang with no red cell).

**m1 (minor, landing text): the code-scanning count on a PR ref.**
FOUND: the commission expects csharp results 2 on the PR; pull request 91 (which also touched no Server file) reads
csharp results_count 0 and NO alert rows on refs/pull/91/head (B2304 had predicted 2). Main's analyses read 2 (the
two dismissed, #4 #5, SignInRoutes.cs:75 and :82). TESTED: `code-scanning/analyses?ref=refs/pull/91/head` (3 rows:
csharp 0, actions 0, python 0), `alerts?ref=refs/pull/91/head` length 0, `alerts?state=open` 0, analyses on main.
NOT TESTED: the PR of this lane (it does not exist). landing.txt accepts 0 (no rows) or exactly the two dismissed;
anything under the Onboarding folders, any open alert, any other count = STOP. Default setup: configured, query suite
`extended` (GET code-scanning/default-setup).

**m2 (minor, design, as frozen): a stopped undo does not name earlier rows whose remove was answered Yes but did not
take effect.**
FOUND: U3 sets StillOwed to "this row and every later row" on a stop, and U4's read back runs only when every remove
was Yes. So when an earlier remove was answered `Yes` but the device kept the key, and a later remove stops the undo,
the kept key is not in StillOwed. TESTED: the probe (ask 5) counted 54 such runs of 20000; every one of the 54 had its
remove answered `yes-unkept` (the device answering Yes without the effect); after classifying them, violations 0.
NOT TESTED: whether an OXPd 1.x device ever answers an unregister's empty response element without the effect
(UNMEASURED). This follows THE RULES exactly (not a seat defect). For round 2 / the binding lane: a read back on a
stopped undo (or naming the Yes rows as unproven) would close it. Same shape in the onboarding: a stopped run does not
read back its earlier `Written` rows (they stay owed, so the undo still removes them: no key is lost).

**n1 (note, coverage): three paths no cell drives.** The pre-write cancellation check in OnboardAsync
(Oxpd1Onboarder.cs:74) and in UndoAsync (:132), and a remove that throws a non-cancellation exception in the undo (the
shared catch at :285). B11 and U06 cancel DURING a call, which returns through :92 / :147; no undo cell scripts a throw.
mThrowEscapes's NEW also changes the undo's catch, and only B10 goes red. TESTED: by reading, and by the probe, whose
device cancels and still answers (`cancel-return`, `cancel-yes`) and throws on removes: 0 violations; with :74
neutralised the probe's "a write sent with the token cancelled" fired (control below). The kit names the cancellation
paths "not a mutant row", so this is within the kit; the binding lane's cells are the place to add them.

**n2 (note): what the listed UUID form takes.** D3/D4 use `Guid.TryParseExact(entry, "D")`. MEASURED on this machine
(.NET 10, the probe's G2): it takes an entry with spaces around it, a trailing line feed, a leading U+00A0 or U+2003
(`D parses True`); it refuses a trailing NUL, parentheses, the N form. Effect is in the safe direction both ways: a
padded foreign id refuses the run (`RefusedForeignAgent`); the request's own id padded is `PresentBefore` (never
written, never removed). As frozen; FOR-RECORDS tells the binding lane to pass ids through unchanged.

**n3 (note, the seat's disclosed deviations):** the ci.yml publish lines at :49/:80 (moved since the kit's BASE; the
commands copied from source), and one read-only call that began with `cd /`. Neither changes the commit.

## The asks

**Ask 1 (writes): NO in every case.** The only Add is at Oxpd1Onboarder.cs:79, reached only after
`ReadListingsAsync(true, ...)` (:47) returned non-null, which needs all three `ReadUsableAsync` calls (:226-235) usable:
answered, not null, every entry of its kind's form (:256-267); a throw or unanswered or malformed listing returns null
-> `RefusedUnreadable` (:48-51). Foreign agent: :53-57, before the loop, for dry runs too. A listed item (any case for
UUIDs via `Guid` equality, :75-78; a CA entry must be lower-case hex or the listing is unreadable): `PresentBefore`,
`continue` (:62-66). Dry run: :68-72 before any write. After `No`/`Unknown`/default (throw, cancellation): `return`
(:84-92); `WriteOnceAsync` catches every exception (:285-291). Probe: 20000 runs, 5453 with a write: 0 writes before
three usable listings, 0 in a dry run, 0 with another agent listed, 0 of a listed item, 0 after a non-Yes, 0 sent with
the token cancelled.

**Ask 2 (undo): NO in every case.** The removal set is built at :115-122: reverse index, only `Written` or
`MayBeWritten`; no rows -> `NothingToUndo` with no call (:124-127); one remove each, stop on any non-Yes with
`owed.GetRange(n, ...)` (:130-148). A result cannot be lost: after any write the only awaits are `WriteOnceAsync`
(catches all) and `ReadUsableAsync` with `cancellationLeaves` false (its filter at :249 then catches all); `Result`,
`IsListed` and the constructors do not throw on engine-made values (keys canonical by D2). `NothingToUndo` iff no
Written/MayBeWritten row, which is exactly `OwesUndo` false (OnboardingManifest.cs:59). Probe: 7047 removes, 0 out of
reverse owed order, 0 after a non-Yes, 0 throws from UndoAsync, 0 NothingToUndo with calls or with a row owed, 0 keys
that were there before removed; Undone/NothingToUndo always left the keys equal to before.

**Ask 3 (the 18 rows):** each read against its frozen property; all 18 break THAT property and hold their frozen red
cells. HOW: `rows.py` over the seat's frozen `gate/mutants_n4.json` (sha256 456588d5...ad7d5b, equal to STATUS) and
the head files: each OLD occurs exactly once (control: an absent text counts 0); per-mutant reds re-read from the
seat's `logs/mt-<name>.log` `[FAIL]` lines, each equal to STATUS's line and each a superset of the frozen cells
(`logs/rows.out`). Property by property: mUnreadableTaken drops `!IsAnswered` (an unreadable listing is its empty
Keys); mMalformedTaken and mForeignTaken and mPresentOverwritten add an always-false `&& x.Length < 0`;
mCaseSensitive turns the UUID match ordinal (CA branch already ordinal: no neighbour hit); mOrderGiven drops the
OrderBy; mDryRunWrites `&& Items.Count < 0`; mRefusedContinues / mUnknownContinues replace their own `return` with
`continue` (each OLD text unique: the Cancelled return is a third line); mThrowEscapes filters the write catch to
cancellation (also reaches the undo's catch: n1); mNoVerify returns Onboarded; mNineButtons `MaxButtons + 1`;
mDupKeyTaken `&& Length < 0`; mUndoForward forward loop; mUndoPresentBefore adds PresentBefore; mUndoMaySkipped keeps
only Written; mUndoNotWritten `!= PresentBefore` (removes WouldWrite, NotWritten, NotTried); mUndoNoVerify returns
Undone. The two reds beyond the drafter's model (mUnknownContinues, mNoVerify) follow from the property as STATUS
explains; I agree. NOT RUN by the gate: the mutant builds themselves (the seat's logs were read).

**Ask 4 (surface, files, reach):** checks_n4.py (the kit's, sha256 9b278d7d...) over the scratch clone: against
b9f496d9 `CHECKS: 12 of 12 PASS` (public types 15 of 15 once, none other; check 2 10 of 10 landed build and skeleton
files byte-equal; every control FIRED), and over the expected merge tree against d558e07f: `CHECKS: 12 of 12 PASS`.
`git diff --name-status b9f496d9 4f7e5734`: 11 rows, 10 A, 1 M; no project, lock, props, slnx, global.json,
NuGet.config, .github or build path. Usings in the two folders: `Datasec.Suite.Onboarding`, the test namespace's
static import, `System.Globalization`, `Xunit` only; `System.Net|Socket|HttpClient|Process|File.|Environment.|
DllImport|Reflection` over the module 0 (rc 1; control `HttpClient` in src/Datasec.Suite.Graph 8). The port is bound to
nothing; nothing reaches a client, socket or device. words.py (`--control` 13 of 13) over the 1464 added lines and the
commit message: `WORDS: clean (2 files)`. gitleaks 8.30.1 `git` over b9f496d9..4f7e5734: rc 0, no leaks (planted
control: rc 1, leaks found 1; moved to `_quarantine/`). The commit message equals the kit's commit-message.txt plus
git's final line feed (`head -c 402 | cmp` rc 0).

**Ask 5 (probe): RUN, 20000 randomised runs, both invariants hold (with m2's one class named).** In the scratch clone
on the expected merge tree, an untracked `tests/Datasec.Suite.Onboarding.Tests/GateProbe.cs` (never committed, never
pushed), through runner v3 (`gate/heavy.py`, sha256 df9add82...), one heavy job at a time: `probe-restore` (the
Onboarding test project only, CI=true, --locked-mode) rc 0 522s; `probe-build` rc 0, 0 Warning(s), 0 Error(s);
`probe-exe` / `probe-exe2` (seeds 2307..22306). The random device answers each listing whole (80%), unreadable, throw,
null, a null Task, cancel-and-throw, cancel-and-answer, or with a malformed entry; each write Yes, Yes-not-kept, No,
Unknown, throw, cancel-and-throw, cancel-and-Yes or an undefined value 9 (the last four applied or not at random);
seeded with the agent in either case, a foreign agent, other CAs, buttons in either case and sometimes a bad entry;
random requests, three quarters executed; the undo then runs on the same random device. Result (`logs/probe-g1b.txt`):
`runs with a write 5453 | undo removes 7047 | OCE left 1416 | violations 0 | extra keys left by a remove answered Yes
but not kept, on a stopped undo 54` (m2). Outcomes: Planned 1967, Onboarded 1194, RefusedUnreadable 8544,
RefusedForeignAgent 2048, StoppedRefused 916, StoppedUnknown 1759, Cancelled 763, Unverified 1241, VerifyFailed 152;
undo NothingToUndo 13622, Undone 1228, Unverified 1259, StoppedUnknown 1191, StoppedRefused 738, Cancelled 406,
VerifyFailed 140. Executable `Total: 49, Failed: 0` (the 47 landed cells green on the merge tree too).
CONTROL (the probe can fail): three planted faults in the scratch copy at once (mUnreadableTaken's NEW,
mUndoPresentBefore's NEW, and :74's check made always false), rebuilt and run on the same seeds: `violations 16016`,
`Failed: 7`, firing "a write before three usable listings", "a write sent with the token cancelled", "undo removed a
key that was there before", "NothingToUndo vs owed", "a remove out of the owed reverse order", "undo said Undone but
... differs". The source was then restored from its copy (sha256 db7ec36b... again; the two folders equal 67eab064's,
git diff --quiet rc 0). NOT RUN: the whole solution on the merge tree (the PR's own run is the check).

**Ask 6 (landing texts): written**, MAIN MOVES applied against the real new main: landing.txt, pr-title.txt (239
characters), pr-body.md, squash-subject.txt (`#PRNUM`), squash-body.txt, FOR-RECORDS.md. compare b9f496d9...fc6910ab
names only the six Identity.Entra files (nothing under the two Onboarding folders, the slnx, the props, global.json,
NuGet.config; `git diff --quiet` rc 0, control over Identity.Entra rc 1). Expected PR totals: 3480 + 46 = `total:
3526` both legs, succeeded 3522 / 3505, skipped 4 / 21, rules 889 + 10 = 899, guards 32 / 33 and floor 117 unchanged;
expected merge tree 67eab064. words.py over subject (#92), body, title and PR body less its attribution line:
`WORDS: clean (4 files)`; B-numbers, seat ids and lane names 0 in each (control 4). `build/squash_scan.py` (equal at
b9f496d9 and d558e07f) with #92: `SQUASH-SCAN: clean` (control rc 1 found 2; message rc 0 found 0).
The branch's push run re-read: `HOSTED 4f7e5734...: PASS` at 3520 / 899 / 32 / 33 (control 3521: FAIL 4, rc 1).

## Not run

The mutant builds (read from the seat's logs); the whole solution locally; local CodeQL (x86_64 extractor); hosted3.py
on fc6910ab (Tuesday's); anything against a device, tenant or host.
