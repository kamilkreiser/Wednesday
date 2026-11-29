# B2255 FOR RECORDS (for the records seat; Jira writes are that seat's, not the gate's)

The gate did not read Jira, because the credentials sit in `4_Credentials/`, which this gate may not open. The ticket states below are RELAYED from kit B2251 finding 9 (Jira GET by the drafter, 19:48 on 29 Nov):
- RD-1052 to RD-1056: To Do, labels `operations` and `tooling`. RD-1053 is Medium; RD-1054 to RD-1056 are Low.
- Each of RD-1053 to RD-1056 has one Relates link to RD-1052.
- Comments: 0 on each.

Re-read every ticket before writing.

**No pull-request text.** The lock lives outside every git repository. The kit's REFUSE 5 read `fatal: not a git repository` for `session-tools/` (N190's STATUS, BEFORE block). The gate found nothing that says otherwise: no repo code calls the lock (kit finding 4).

## Comments now (after this gate; every ticket stays open until the install is read back)
Plain text. No person, seat, card or build id.

- **RD-1053** (a tree from before RD-1051 runs alone):
  > A candidate lock (sha256 c219425e14cdc370349a98115d37930d3d5d1cf0ad15db928f4c804b19abc864) was reviewed against the live lock (52713e55...). When the tree's rd490 browser test still matches `PORT_BAND[[:space:]]*=`, the caller's worktree slot reads unknown and one stderr line names the file, so that caller runs only alone. Proved in scratch lock bases on planted trees and on two real trees from before the change, which now read unknown. It was red on a copy of the live lock and red under a mutant that removes the test. Not installed yet. Limit: a caller that declares a bare `NEXUSAI_WORKTREE_SLOT` and names no tree is still trusted, so a pre-change tree run that way from another folder is not caught.
- **RD-1054** (the caller names its tree):
  > The same candidate adds `NEXUSAI_TEST_TREE`. The lock computes the slot from that tree's own helper. A declared slot that disagrees with the tree, or a tree that is not a folder, reads unknown with one stderr line. The owner file records `tree=`. Proved in scratch bases. Limit found at the gate: a relative path is accepted and recorded as given. A bare relative name (no `./`) cannot be resolved, so the caller silently runs alone. Wrappers must pass an absolute path.
- **RD-1055** (holder start time):
  > The same candidate records `pstart=` in the owner file and compares it in both stale tests. A holder whose pid answers but whose start time differs is moved aside as stale and is never signalled: the gate proved this with a process that logs every catchable signal, and it received none. An owner without `pstart=` (written by an older copy) is tested by the pid alone, as before. Finding at the gate: the start-time text depends on the caller's `TZ`. A waiter whose `TZ` differs from the holder's reads a LIVE holder as reused and takes its slot. Nothing on the machine sets `TZ` today. The fix is to pin the time zone when the start time is read (see the ticket candidate below).
- **RD-1056** (the waiting line names every slot):
  > With more than one slot, the same candidate's waiting line lists every slot from 1 to the slot count as `slot <k>: <owner>` or `slot <k>: free`, then any held slot above the count. With one slot the line is byte for byte as before (compared against the live copy after normalising the numbers).
- **RD-1052**: no comment from this gate. The install, the measurement and the `slots-jest` write are kit B2251 Steps 6 to 10.

## After N190's READY (Steps 6 to 11 green)
On each of RD-1052 to RD-1056, name:
- the install time (UTC from `install-real.txt`);
- the pre-copy name `nexusai-lock.sh.pre-b2251-<UTC>`;
- the sha256 before (`52713e55...`) and after (`c219425e...`);
- for RD-1052 only: the `slots-jest` write time and value 3, and the three measured Times.

Moves follow the project's transitions (read them first). RD-1053 to RD-1056 go to Done after the read-back. RD-1052 goes to Done after `slots-jest` is read back as 3 and Step 10 is green. These choices are the coordinator's.

## Ticket candidates (create only on Tuesday's word; search first for a duplicate)
1. **Lock: pin the time zone when reading a process start time** (VERDICT M-1).
   - The problem: `proc_start` runs `LC_ALL=C ps -o lstart=`, and that text follows the caller's `TZ` (gate read: default `Sun Nov 29 20:38:26 2026`, `TZ=UTC` `Sun Nov 29 09:38:26 2026`). The holder's `pstart=` is written in the holder's zone and compared in the head's. When they differ, a live holder looks reused and its slot is taken: two holders at once (gate arm G3). The same mismatch makes live queue tickets look dead to `ticket_alive`; that part predates this change.
   - The fix: `TZ=UTC0` inside `proc_start`. That changes the ticket text too, so install it only at an idle base. It needs its own gate.
2. **Lock: refuse or resolve a relative `NEXUSAI_TEST_TREE`** (VERDICT m-1).
   - The problem: the kit specifies an absolute folder. The candidate accepts any folder. A bare relative name silently reads unknown, and `tree=` records the relative text.
   - The fix: a stderr line and unknown for a non-absolute value, or resolve it with `pwd -P`.
3. Info, no ticket unless Tuesday wants one:
   - RD-1053's rd490 test and the `NEXUSAI_TEST_TREE` lines also run for docker callers. A docker caller in an old tree gets a "runs only alone" line that means nothing for docker (VERDICT I-3).
   - `install-b2251.sh` has four red-path messages that name `.new-b2175` (VERDICT m-2).
