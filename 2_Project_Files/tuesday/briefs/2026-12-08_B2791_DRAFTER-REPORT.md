STARTABLE: YES (after the Stamp; G2 expected)

# B2791 drafter report: OXPd lane OX2 (item 396), seat X342

**BLUF.** Kit `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-08_B2791_SEAT-X342_oxpd2-ox2-mask-mark-cells-396.md` is 10198 B. Its sidecar `.measured` has 15 of 15 claims, and `stamp_check.py` exits 0. The change is tests and the README only, in 3 files (all M):
- F-4: three new K17 rows.
- F-1: one README sentence.
- F-2: one new S15 row and a comment marking `pair-swapped` as a behaviour row.
- F-3: mutant `mChildCopy`.

There are three frozen mutants, and `--list` printed `LIST: 3 mutants, 1 suites, 2 cells`. BASE is main `5b4da814` (GET at 04:51:20, 04:59:45 and 05:02:54; 0 open PRs). Seat X342 is free: `ls Briefs | grep -i -c x342` printed 0 (control `x341` printed 2).

## Lock and slot
- One OXPd heavy slot, through `heavy.py` only (sha256 `df9add82...`, the same file as X339's and X340's gate). It is shared with X341.
- heavy.py takes the lowest free slot (header line 8). **X342 is the second build seat, so it normally holds slot 2, `<project>/.tools/wave1-heavy.lock.d.2`.** If X341 holds no slot, heavy.py may give X342 slot 1, which is still within `heavy-slots` = 2. `od -c` printed `2\n`.
- At 04:59:45 no slot was held: `ls -d wave1-heavy.lock.d*` matched nothing. X341 was in its hosted wait, `hosted3 ... --wait` (STATUS tail, 05:02).

## Disjointness with X341 (by program)
`s480/d2791/disjoint2791.py` compared X342 against X341. X341's set is `owned_x340.txt` (14 rows, sha256 `f72bc110...`, equal to kit B2785 S6) plus the 13 files of its pushed head `516c0e72` (diff against 5b4da814, read with `--no-optional-locks` in X341's clone). The union is 14 files.
- X342's side: 3 rows, every one present in the BASE tree. 33 files sit under the two owned prefixes, and 0 of them are Agents files.
- Overlap is 0 in both directions.
- Control 1: planting `src/Datasec.Suite.Adapters.Oxpd1/README.md` into X341's set gives 1 (FIRED).
- Control 2: planting a new file under the tests prefix gives 1 (FIRED).
- X341's own kit makes any `OX/` path a STOP (RELAYED from B2785 line 16 via B2786 line 33).

## X341's beside rule (ledger 12-05 row s428) and what Tuesday must write
B2786 line 65, S3, quoted: "ALLOWED beside you: `Datasec/OXPd2-X332` (from about 09:30; writes no repository, holds no slot), any `Datasec/OXPd2-R<n>` records seat (writes only `1_Project_Definition/` and `5_Project_History/`, no heavy slot), and one more `Datasec/OXPd2-X<n>` build seat whose own kit states 0 shared paths with `owned_x340.txt` (it may take the second heavy slot). Any other OXPd2 pane is a REFUSE."

X341 runs its pane check only in Step R0, which it has passed. X341's gate holds no pane-census program: a grep for `tmux|beside|pane` over its `gate/*` and `scratch/*.sh` found only `hosted3.py`'s "check runs beside the four", which is about CI.

Before launching X342, Tuesday must write:
1. **S3 of X342.** Allow `Datasec/OXPd2-X341` (P3, 0 shared paths, slot 1), `X332` and `R<n>`, and say the slot is "the second (whichever heavy.py grants)".
2. **The "one more" limit.** X342 uses up X341's only spare seat. No other OXPd build seat (for example UPSD-C) may launch while X341 is live, unless Tuesday first writes X341 an ANSWER.

X341 needs no ANSWER for X342 itself: its S3 already allows a seat whose kit states 0 shared paths, and this kit states that (PARTITION).

## Read list bytes
`s480/d2791/readbytes.py` sums the `wc -c` of each range at BASE (control: CLAUDE.md read whole gives 12166, equal to `wc -c`).
- Ranges: **60425 B**.
- The kit: 10198 B.
- **Total: 70623 B**, under 250 KB.
- Files over 20 KB (README 30751, ClientTests 32950, ScanTests 53769, BACKLOG 1.1 MB) are read only by named range.

## Gate tier
**G2**: tests and README only, and the kit makes any `src/` `.cs` change a STOP. The mutants touch `Oxpd1Soap.cs` and `Oxpd1Scan.cs` only while applied, and each is undone.

## Hosted numbers
The push run of 5b4da814 was read by GET: job logs `linux` 146834775255, `windows` 146834774499 and `rules` 146834775068.
- total 5699 (linux and windows)
- skipped 4 (linux) and 21 (windows)
- `RULES: clean (1161 files)`, `Ran 162 tests`
- guards 48 / 46 oxpd1 / 49 / 47 oxpd1

The kit's `--total 5703` is 5699 plus 4 new theory rows (DERIVED). `--rules 1161` is unchanged because no file is added.

## Items 410-414 (records seat R440, from gate VERDICT-X339)
| item | `Adapters.Oxpd1/` hits in its 8 lines | in this lane? |
|---|---|---|
| 410, 411, 412, 414 | 0 (control `src/` gives 1 each) | No. They are Onboarding and Server files. |
| 413 | **1**: `Oxpd1Client.cs` lines 390-402, the client's record | **No (Q-5).** The item's remedy is either (i) a cell showing the enrolment verb's port keeps no record, which lives in Server tests (`Oxpd1EnrolPanelKeyVerb.cs:187`) outside the owned paths, or (ii) the record scrubbing the key, which is a `src/` `.cs` change (G1) and a design choice. |

## Questions (each with a default)
- **Q-1 F-1:** default: recorded as design in the README with one sentence, no card (Tuesday's default per the sweep). (b) a card.
- **Q-2 F-2:** no single mutant can own `pair-swapped`. It is refused three times over: by the names check `:305`, by the value read `:310` (its first child has elements) and by the empty types `:312` (DERIVED). Default: a note naming it a behaviour row, plus a new row `pair-names-swapped` that only the names check refuses, owned by `mPairNames`. (b) the note only.
- **Q-3 F-3:** default: run the mutant `mChildCopy`. It copies the children through `Mask`, the gate's own hypothesis. PREDICTED: it turns the 3 landed held rows red, but the first assertion to fail is `HasElements` (`:536`), not the leak assertion `:542`. No mutant that copies children can reach `:542` first. (b) also add a row whose secret child has a name the deny-list does not hold.
- **Q-4 F-4:** default: K17 rows `mark-part`, `mark-part-no-mark` (control) and `replacement-part`, so that "(cell K17)" becomes true. (b) drop the citation from the README.
- **Q-5:** default: 413 is not in this lane. Route it to a Server lane together with 410-412 and 414. (b) widen the lane to G1 with a record scrub.
- **Q-6:** item 204 reads `[x]` (BACKLOG.md:1564). By DRAFTER_RULES, class 204 should leave the list once a records pass has closed it. The kit keeps the class as kits B2780 and B2785 still do. This matters here because the 204 cells live in this lane's own suite (`OT`). Default: keep, with one re-run per mutant. (b) drop it, so that any red of N08 etc. is a STOP.
- **Q-7 MOVED-MAIN:** X341 (PR head `516c0e72`, 13 files, 0 owned by X342) is likely to land first. Its own hosted line asks for total 5750 and rules 1165, so after it lands X342 would need about 5754 and 1165 (PREDICTED). Default: the kit STOPs and asks. (b) Tuesday puts the post-landing sha and numbers in S2 at stamp time, if X341 has landed by then.

## Chain inputs (each produced earlier or present at BASE)
| Step | Needs | Comes from |
|---|---|---|
| 0 | the kit, the stamp | — |
| 1 | `<src>` (8 files), origin, S2 | — |
| 2 | the clone and BASE build | Step 1 |
| 2 | the frozen json | `<src>` |
| 3 | the clone | Step 1 |
| 4 | the green tree and T0 | Steps 1 and 3 |
| 4 | the json copy | Step 2 |
| 4 | `keep` | made in Step 4 |
| 5 | the AFTER hashes | Step 3 |
| 6 | the staged tree | Step 5 |
| 6 | the message | `<src>` |
| 7 | the commit and `hosted3.py` | Steps 5-6, `<src>` |

## Tools (`<src>` = `s480/d2791/kit-tools`; sha256 in `s480/d2791/tools_sha256.txt`)
- Byte copies of X340's gate (`cmp` equal): `clone.py`, `heavy.py`, `hosted3.py`, `mutants_c3.py`, `words.py`.
- New: `owned_x342.txt` (`0ab2e52a...`), `mutants_x342_frozen.json` (`dd065db3...`), `commit-message-x342.txt` (`61f59c16...`).
- `words.py` printed `WORDS: clean` on the message and on the drafted added lines; its control printed `CONTROL FIRED: 13 of 13`.
- Each mutant's OLD text occurs exactly once at BASE (count 1, 1, 1).

## UNMEASURED / never run
- **Nothing was built, compiled or tested.** The NEW texts of the mutants, the K17 and S15 rows, T0, "T0 + 4" and the row-level red sets are PREDICTED by reading the code.
- `hosted3.py` was not run. The numbers come from the job logs by GET.
- No local CodeQL and no gitleaks.
- How xUnit names a failing theory row in `mt-*.log` (the kit asks for the FAIL line per row, not an exact format).

## Outside the fences
- Writes: only this report, the kit, its `.measured` sidecar, and `fleet/state/s480/d2791/` (scratch, tarball, tools, programs, two earlier sidecars moved there by `mv`).
- No `cd`, no project write, no ref write, no Jira, no `decision_queue.sh`.
- GitHub reads by `gh api -X GET` only, under OXPd's `GH_CONFIG_DIR`.
- Git in X341's clone: `rev-parse` and `diff --name-only` with `--no-optional-locks`.
- The tarball's key-path filter matched 0 (control `packages.lock.json` > 0).
- No credentials file was opened.
