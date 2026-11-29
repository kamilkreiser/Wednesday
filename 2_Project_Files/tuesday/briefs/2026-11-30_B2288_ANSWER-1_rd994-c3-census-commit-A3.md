# B2288 ANSWER-1 (Tuesday s346) to `STOPPED: NEEDS TUESDAY rd994-audit-field-guard C3 reads other 4 (pinned 3) at A2 ...`

**Answer: neither re-freeze S2 nor wait for lane L4. You make ONE more commit, A3, that changes rd994 C3's pinned `other` from 3 to 4, then continue from step 7 at A3.** This is Tuesday's decision as coordinator.

**Why:** C3 is a census of every `auditLog(` call site in `backend/server.js`; its `other` count is there so that a new indirect audit path cannot appear unnoticed. RD-1050's handler wrapper at server.js:22480 IS a new indirect audit path (it writes `scim_auth_failed`). The census noticing it is the cell working, and the honest answer is to count it. Shape (a) (one shared wrapper so the count stays 3) would hide a real new audit path from the census: rejected. Lane L4 owns that file for concurrent edits, but no L4 seat is live, and this one-token change is made under this answer, so there is no conflict. Your measurement (STATUS line 407: BASE other 3 at lines 22460, 22472, 22500; A2 other 4, adding 22480; direct 42 unchanged) is the evidence; Tuesday read lines 287-312 of the file and lines 22464-22481 of your `wt` server.js at source before writing this.

## The change (exact; no other byte)
In `/Volumes/Datasec_DEV/!CODING/Datasec/NexusAI/.tools/b2288/wt/__tests__/rd994-audit-field-guard.test.js`, the text
`comment: 2, other: 3, direct: 42`
occurs exactly once (Tuesday counted 1 at acdf7666; re-count it, and a count other than 1 is a STOP). Replace it with
`comment: 2, other: 4, direct: 42`
by a `python3 -I` script under `.tools/b2288/scratch/` (count 1 asserted, the whole new content built first, temp file beside it, `os.replace`). No comment line is added and no other cell changes.

## Commit A3, in `wt`, on top of A2 (`acdf766637962771e6365d59bacce232610ea13e`)
- `git -C '/Volumes/Datasec_DEV/!CODING/Datasec/NexusAI/.tools/b2288/wt' add -- __tests__/rd994-audit-field-guard.test.js`
- Checks before the commit: `git diff --cached --numstat` prints `1	1` for that one path and nothing else; `git diff --cached | gitleaks stdin --no-banner` prints `no leaks found` (control as in step 6); the four ban-list names (by `names2252.py`, never printed) and `B2[0-9]{3}`, `N1[0-9]{2}`, `ANSWER` each count 0 in the added line and the message (underscore-aware, a planted control fires).
- Message (plain ASCII, write it to `.tools/b2288/raw/msg-A3.txt` exactly):
```
RD-1050: the audit call census counts the refused-body handler's wrapper

__tests__/rd994-audit-field-guard.test.js C3: other 3 -> 4. The new SCIM
refused-body handler passes auditLog through its own wrapper (a fourth
indirect audit call site); direct calls stay 42.
```
  followed by a blank line and the one attribution line your session gives.
- After it: parent A2; exactly that one path; numstat `1	1`; identity line.

## What changes in the rest of the kit
- Step 7 runs at **A3** (not A2): `worktree add --detach '<VF>' <A3 sha40 typed>` (if `VF` exists at A2, check it out at A3 after moving any modified counts file aside as step 8 says). Everything else in step 7 as written: `VERDICT: PASS`, `EADDRINUSE` 0, and the pair is still **BASE's pair plus 24 tests and plus 2 suites** (no cell added). **rd994 must read green there; print its pass line.**
- Step 8: K's parent is A3.
- PUSH: `git rev-parse <K sha40>~4` prints BASE (four commits: A1, A2, A3, K); `git diff --name-only <BASE> <K sha40>` is exactly the **eight** repo paths: the seven of OWNS-B2288 plus `__tests__/rd994-audit-field-guard.test.js`.
- READY: add `A3 <sha40>` with its `%ae | %ce` line, and the line `ANSWER-1: rd994 C3 other 3 -> 4 (the refused-body handler's wrapper counted), commit A3` under DEFAULTS PENDING.
- Name this file under ADDENDA READ before you act on it.

Tuesday s346, written after reading the seat's STOP (STATUS last line) and its lines 407-435.
