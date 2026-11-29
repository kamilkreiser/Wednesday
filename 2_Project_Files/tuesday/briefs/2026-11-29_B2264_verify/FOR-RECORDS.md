# B2264 FOR-RECORDS (gate G1, round 2 of 2, kit B2251 candidate r2)

For the records seat (Jira, `CLARIFICATIONS.md`, `HISTORY.md`). Tuesday decides what is filed. The gate writes nothing outside its own folder.

## Ticket comments (RD-1055; the others unchanged since round 1)
- **RD-1055 (pstart= recorded and compared):** round 2 pins `proc_start` to UTC (`TZ=UTC0 LC_ALL=C ps -o lstart=`, candidate line 274, the only changed byte run against round 1's `c219425e`). Gate B2264 re-ran S17 (holder and head in different TZ, both directions): FAIL on `c219425e` (W took a LIVE holder over, a stale record, 1 `pid was reused` line, each direction), PASS on r2 (W waited, H kept, the reused-pid control still taken over in both zones). Mutant N7 (the token removed again) is byte-equal to `c219425e` and kills S17. Gate B2255's M-1 is DISCHARGED.
- The same pin also fixes the pre-existing ticket form of the bug (a live waiter's ticket read dead by a head in another zone; gate arm GT) and a laptop whose system time zone changes mid-hold (reasoned, not run: needs root).

## Named limits to record (accepted by Tuesday)
- **Install-moment limit (ANSWER-2):** a 52713e55 caller and an r2 caller live at the same moment read each other's live tickets as dead; FIFO order is lost while they overlap (arms8 ARM I mixed). No two holders with `slots-jest` absent. Closed by REFUSE 4 plus the install script's two idle reads; the residue measured by the gate is about 0.15 s per install (109 ms from idle read 2 to the `mv`, plus about 40-45 ms before a 52713e55 caller files its first ticket).
- **m-1 (round 1):** a relative `NEXUSAI_TEST_TREE` is accepted (never unsafe; silently lossy for a bare name).
- **m-2 (round 1):** four red-path messages of `install-b2251.sh` say `.new-b2175`.

## Candidates (new in round 2)
1. **Old test harnesses plant local-time tickets.** After the install, any harness that plants a "live" ticket or owner with plain `LC_ALL=C ps -o lstart=` text fails its control by construction (`session-tools/nexusai-lock-fifo-arms.sh`, `.tools/b2175` and earlier `fifo-arms.sh`). A note beside the lock (or in its header) that planted `pstart=` text is UTC.
2. **`session-tools/b702/idle.py`** compares ticket `pstart=` in local time and points at `/Volumes/Laptop-DEV` (absent on this machine). It is used by no current kit (0 briefs name it), so nothing breaks today; if revived it would read r2 waiters as dead. Retire it or pin `TZ=UTC0`.
3. **The census instrument.** `raw/census.py` reports LIVE and OTHER only; 1067 of the 2539 scanned files are in neither (an invocation shape it does not parse, e.g. direct exec through a variable), and its token needs the name `nexusai-lock.sh`, so a lock copy under another name (`current-lock.sh`, `cand.sh`) is invisible to it. The gate's open-file census (every bash/sh/zsh/dash process, any open file defining `ticket_alive()`) is the stronger instrument for "what is running now".
4. **The default base** (`/Volumes/Laptop-DEV/...`, line 86, unchanged since RD-847) does not exist on this machine: a caller without `NEXUSAI_LOCK_BASE` fails to write a ticket (exit 2), so it locks nothing but also runs nothing. Unchanged by this kit; noted because every live wrapper relies on exporting the base.
