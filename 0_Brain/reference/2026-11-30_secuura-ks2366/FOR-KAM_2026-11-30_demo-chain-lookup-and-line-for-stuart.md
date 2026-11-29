---
date: 2026-11-30
type: reference
source: Seat D 92nd's results mail (fleet/briefs_staged/2026-11-30_D92_results.txt), read whole by Wednesday; two of its files checked by her by program
status: for Kam; nothing sent to anyone
---

# KS-2366 on demo: what the chain lookup found, and a line for Stuart

**For you:** card secuura-ks2366-demo-chain-lookup-before-stuart-1129, option a. Nothing was written on demo.

## The numbers (the seat's measures; the two I checked are marked)

- Demo has **37** certifications stuck at "not anchored", the same 37 as on 29 Nov (checked by me in its read file).
- The repair would write **36** and refuses **1** (a failed test placeholder): last night's dry run, not re-run.
- **31 of the 36** were found on the public Cardano preview chain, each at **exactly** the block and slot demo recorded.
- **5** did not come back on a single lookup. The public service answered unevenly all morning (empty, then found, request by request), so this does not show they are missing.
- The repair script's own rule: a row may be written only if it is shown on chain, OR shown made while demo's anchoring was NOT in demo mode. By the strict, per-row reading, **35 of the 36 meet it**. 31 meet it on chain. The 4 newer rows not found meet it by the demo-mode check of 29 Nov. **One row (made before 16 Nov, not found) meets neither.**
- Demo's two tables read **unchanged since 29 Nov** by their own counters (the seat's read; three read-only logins, about 12 seconds).

## Whose nod

The card and Stuart's KS-2196 rule name **Stuart**. The project's rules file names **Peter** for demo updates. That is yours to settle.

## DRAFT line for Stuart (the seat's wording; not sent; yours to send or change)

> Stuart, on demo there are 37 certifications that show 'not anchored' (KS-2366), made between 31 July and 26 November. We have a repair, already run on Kintsugi for 10 rows: it writes the proof of the anchor (the transaction, block and slot demo already holds in its own anchor table) into each certification record, so it shows as anchored. The repair itself refuses one of the 37, whose anchor was a failed test placeholder. Before asking you, we checked the other 36 on the public Cardano preview chain from outside demo: 31 are there, at exactly the block and slot demo recorded. 5 did not come back on a single lookup, but the lookup service answered unevenly, so that does not show they are missing. Nothing on demo has been changed. May we run the repair on demo for the rows that pass its checks, with a backup of those records taken first?

## What an apply would still need

Your ruling on these numbers; the nod; my separate go naming the script and the row set; a ruling on the one refused row; a backup taken just before; and demo is 52 commits behind the fix, so new rows can still stick until demo is next updated.
