# VERDICT X342 (G2 round 1, commit 4e4fc698578271803952cd9c58ea0faad13062b5 on 5b4da814)

No finding is security-shaped. STATUS last line was `READY B2791-X342: 4e4fc698...` (as commissioned).

## FOUND
- Info, `tests/.../ClientTests.cs:555` (and `:561`): mChildCopy reds `id-child`, `secret-child`, `text-and-child` only at the `HasElements` assert (:555, MEASURED in `logs/mt-mChildCopy.log`); the leak assert (:561) is never the first to fire. F-3's second remedy (a row with a secret child whose name the deny-list does not hold) is not built; Tuesday's ruling Q3 a chose the mutant only. Row set matches the ruling.
- Info, `src/Datasec.Suite.Adapters.Oxpd1/README.md:279`: the appended sentence makes the line longer than its neighbours (STATUS D5 says so). Style only.
- Info, `ScanTests.cs:862`: the comment line is long; wording true to the code.
- Minor, none beyond the above. No Blocker or Major.

## TESTED (all from the code and the logs, file:line)
1. F-1: README sentence is true. `Oxpd1Client.cs:258-259` (raw read), `:270-272` (read), `:338-340` (write) return `MalformedAnswer` with no Answer when `Oxpd1Soap.Holds` (`Oxpd1Soap.cs:320-350`) finds the password in the copy; `Mask` adds the mark at `Oxpd1Soap.cs:389`. Product line: `Oxpd1Client.cs:270`.
   F-2: `pair-names-swapped` (`ScanTests.cs:864`) swaps the names but each child is a bare value or a bare item list, so by `Oxpd1Scan.cs:310-317` (ValueOf of `fileTypes`="Color", Items of `colorMode`/`fileType`="Pdf") it passes everything except the names check at `:305`. Red under mPairNames only, with `pair-renamed` (log `mt-mPairNames.log`: FAIL rows `pair-names-swapped`, `pair-renamed`; `pair-swapped` green). Comment at `:862` is true: `pair-swapped` is also refused by `:310`/`:312`.
   F-3: K17 rows assert no child, no attribute, a single XText (`ClientTests.cs:555-557`), the mark (`:558`), no `id` (`:559`), no child text (`:561`). mChildCopy (copies `Mask(child)` after the replacement) reds exactly the 3 rows (log). Product line: `Oxpd1Soap.cs:389-390` (no child copy).
   F-4: `mark-part` (`:525`, password `children`, `:532`): the copy is `[removed:token][removed:children]`, which holds `children`, so MalformedAnswer and Answer null (`:547-548`). `mark-part-no-mark` (`:526`, same password, text-only body): the copy is the replacement alone, which does not hold `children`, so Answered and the landed asserts with `held` false (`:529`, `:558`): a real control (only the body differs from `mark-part`). `replacement-part` (`:526`, password `removed`, `:533`): `DenyList.ReplacementFor("token")` = `[removed:token]` (DenyList.cs) holds `removed`, so MalformedAnswer.
2. Each new row can fail: `mark-part` reds under mNoMark (`Oxpd1Soap.cs:389` mark removed; log) or Holds weakened (`Oxpd1Client.cs:270`); `mark-part-no-mark` reds if the product refuses a password not in the copy (Holds over-matching, `Oxpd1Soap.cs:327`/`:333-346`) or if the mark were added without children (`:389`); `replacement-part` reds if Holds stopped reading the replacement text (`:270`) or `DenyList.ReplacementFor` dropped `removed`; `pair-names-swapped` reds under mPairNames (`Oxpd1Scan.cs:305`).
3. D5: the `held` line changes only for the two new text-only-body rows; for `id-child`, `secret-child`, `text-and-child` it is still true and for `text-only` still false (`:529`). The `Client(...)` call (`:539`) uses the default password (`synthetic-admin-0001`) whenever `password` is null, which is every landed row (`:530-535`). No landed row lost a case; no landed assert changed. The `ForceBody` is answered before the stub's password check (`StubDevice.cs:369-374` vs `:400-410`), so the password change cannot cause a 401/403 on the new rows. README line 279 changed only by an appended sentence.
4. No `src/` `.cs` change (`git diff --name-only`: 0 matches; GitHub compare: 3 files, +1 -1, +21 -2, +3 -0, ahead 1, behind 0). ClientTests -2 are the `held` and `Client(` lines, both rewritten, none an Assert or InlineData. Nothing renamed or deleted.
5. Added lines scanned for `@`, `ghp_`, key, token, secret, bearer, 32+ char runs, B-numbers, seat ids and names: 0 hits. The synthetic values are the file's own. D6 masked address is not in the diff. Hosted secret-scan job: `no leaks found` (3 lines).
6. No B-number, seat id or name in the added repository text (same scan). README sentence true to the code (1).
7. Hosted, by GET on 4e4fc698: 4 check runs, all `completed success` (linux 146873189955, windows 146873190388, rules 146873190288, secret-scan 146873190261). Job logs re-read: linux `total: 5703`, `skipped: 4`, `failed: 0`, GUARD 48 and 46; windows `total: 5703`, `skipped: 21`, `failed: 0`, GUARD 49 and 47; rules `Ran 162 tests`, `RULES: clean (1161 files)`. Branch ref = 4e4fc698. Matches the STATUS.

## NOT TESTED
No build or test run by this gate (read-only). The merge with main 5b775470 (X341's PR 234) is untested by this gate and by the seat; the PR merge-ref run will test it. The mutant results and the T0+4 count are the seat's logs and the hosted totals, read here, not re-run. XML `IsOptionValue` (`Oxpd1Scan.cs`) was not read; `pair-names-swapped` reaching Answered under mPairNames rests on the measured log.

## HOW
Read the commission, kit, drafter report, STATUS and BACKLOG item 396 whole; `git diff 5b4da814..4e4fc698` and `git show 4e4fc698:<path>` in the seat's clone (read verbs only); product lines read at the head; seat logs `mt-*.log` read; GitHub GET (`compare`, `check-runs`, `git/ref`, `actions/jobs/<id>/logs`) under the commission's GH_CONFIG_DIR.

GATE B2793-X342: GO WITH FINDINGS
