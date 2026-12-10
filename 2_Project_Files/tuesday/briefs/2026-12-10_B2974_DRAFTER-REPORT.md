STARTABLE: NO until a stamp prep cuts `vm2974.py` + `stamp2974.json` into `kit-tools-x426/` (S6) and Tuesday fills S1-S7. The kit text is complete and `stamp_check.py <kit>` exits 0.

# B2974 DRAFTER REPORT: kit B2974A, seat X426 (OXPd lab test server to main 46522dcb)

Drafter B2974 for Tuesday s528, Thu 2026-12-10. Reads ran from 14:13:47 to 14:19:08 AEDT (clocks from `date`). Model claude-opus-5-5.

Read whole: the commission, `DRAFTER_RULES.md`, the X420 kit and its `.measured`, the B2963 report, the B2964 stamp prep, the X420 STATUS, the B2969 diagnosis and the X421 STATUS. From `kit-tools-x420/` I read headers and constants only.

I wrote ONLY the kit, its `.measured` and this report. I ran no az, made no lab call, ran no docker and made no launch. I sent no mail or message and wrote nothing under `!CODING`. Scratch: `/private/tmp/claude-501/s/719174067338/scratchpad/b2974/`.

## Files
- **Kit:** `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-10_B2974A_SEAT-X426_oxpd1-lab-redeploy-4652.md`
  - 12003 B, sha256 e5c34873...
  - ASCII only (`LC_ALL=C grep -c '[^ -~]'` = 0).
  - Four-underscore runs: 8 (7 slots + READ-WHOLE).
  - Name scan 0, underscore-aware (control `x_by_kam_x` fired 1). Card ids 0.
- **Sidecar:** `...4652.md.measured`, 9393 B, sha256 91d18a31...
  - 20 stamp_check claim lines and 26 sentence lines (`sha8 | instrument | result`).
- **stamp_check:** `python3 -I -B .../stamp_check.py <kit>` rc 0: `stamp_check: 20 claims, 20 measured, 0 not measured`. It found no read list: kit 12003 B (about 2976 tokens).
- **Size:** 12003 B is over the 6-10 KB aim. The excess comes from the B2964 corrections K1-K5 written into the steps, plus the new HEAVY SLOT section and Q-5. X420 was 10235 B before its stamp and 14676 B after it.

## BLUF
- **Main is 46522dcb (MEASURED).**
  - `git ls-remote` at 14:13:47 and again at 14:19:08, and `gh api -X GET commits/main`, both give `46522dcb28021c1a1ffbdf882fd57670449430db`. Its one parent is dd17b4cf.
  - PR 286 merged true at 03:03:43Z (base dd17b4cf, head 6c875114 = X425's READY).
  - The 7 check runs at main all succeeded.
- **The lab runs dd17b4cfde65, by the records (not read live: fence).**
  - The X420 last line is `READY B2963A-X420: datasec-suite-server:dd17b4cfde65 | ...`.
  - X420's lane tar sha256 is `052ab3d267f6...`, 278239744 B, equal to its STATUS.
  - A scan of the 12-10 files of `<B>` for `datasec-suite-server:<12 hex>` finds only X413's BRIEF (da93e8ed1006), X420's BRIEF and STATUS, and X421's BRIEF (dd17b4cfde65). So there was no later deploy. X422 is NOT ALLOWED; X424 and X425 are code seats.
  - X421's 11:50-12:03 retest ran on dd17b4cfde65.
  - The seat's Step 5 precheck reads the lab live and FAILs on any other value.
- **The change dd17b4cf to 46522dcb is Panel-only for the image.**
  - compare: ahead 1, behind 0, 10 files (6 `src/`, 4 `tests/`).
  - Build inputs changed: 0. `boot.sh` sha256 `dcaece3c...` at both. `ServerHost.cs` byte-equal.
  - Setting reads added: 0 (control 3). The Server diff is one doc-comment line.
  - `ps-pick`: 1 in `PhoneSignInPage.cs` and 2 in `PanelAssets.cs` at 46522dcb; 0 and 0 at dd17b4cf.
  - So the X420 recipe and tool judgements carry over (DERIVED).
- **The heavy slot is needed.** The Step 3 `dotnet publish` goes through `heavy.py`; X420's took 8 s.
  - MEASURED: `<project>/.tools/heavy-slots` holds **2**, not 1.
  - At 14:14:30 X419 held slot 1 (`chain2-pub-windows`, load1 6.58). At 14:17:47 no slot was held; X419's pane is still live.
  - `heavy.py` never moves a live holder and waits at most 30 min.
  - The kit asks Q-5 (below) instead of assuming "one slot".
  - X419 uses no az (its kit: 0 az/azbridge/AZURE_CONFIG_DIR hits; control `heavy` 8), so it may stand beside as a code seat via `beside.txt` (S4).

## X420 lessons folded (its STATUS has NO `DEVIATIONS` or `FOR TUESDAY` section: `/usr/bin/grep -n -i -E 'DEVIATION|FOR TUESDAY'` rc 1, control `Step` 19)
So the lessons are taken from B2964 section 5 (the K corrections Tuesday stamped as winning) and from X420's STATUS and logs:
1. **K1:** Step 5 says PAGES-BEFORE does not judge `/oxpd1/signin`. The seat checks the two printed lines itself; both are in X420's `pagecheck-jp-1.log` once each.
2. **K3/K4:** every write is spelled `T run agent '<lane>' <label> <entry>` and every judge carries its arguments.
3. **K5:** the way back is written out (`back`, `restart-back`, 240 s, `jf-b`/`j5-b`/`jh-b`, `backcheck`).
4. **K6:** the PLAN step numbers are cosmetic; this is now in Step 8.
5. **K2:** superseded by S6, as for X420.
6. **From the X420 STATUS:**
   - PREP prints detail lines before `PREP: OK`, so the kit says "last line begins".
   - release_guard prints `GUARD-WARN: development CA deny-list holds 0 fingerprints (owed)` before `GUARD: clean`: recorded, not a FAIL.
7. **Not folded:** none.

## Differences from X420 (each with its reason)
1. **BASE 46522dcb (PR 286); before state = X420's after.** That is dd17b4cfde65, blob sha `052ab3d2...`, 278239744 B, about A$116.35. Reason: the target moved.
2. **REFUSE drops X420's INT-1 / PhoneMatch checks.** In their place: `compare/46522dcb...<BASE>` ahead or identical, and `ps-pick` at BASE counts 1 or more. Reason: the PR this redeploy is for is PR 286, and INT-1 was met at X420.
3. **The X414 neighbour is gone.** X414 is terminal, so the REFUSE and Q-2 now forbid any forwarder or retest running (az, azbridge, 443) instead. Reason: a retest goes through a 443 forwarder on this Mac, as X421's did, and must not overlap the restart.
4. **Step 3 gains a source check:** `grep -c -F ps-pick` in the clone = 1 / 2. Reason: it proves the image is built from the fixed markup.
5. **New HEAVY SLOT section and Q-5.** Reason: the commission, and X419 being live.
6. **WHY names the 11:54/11:56 failure and the C1 cause** (RELAYED/DERIVED). Reason: the commission.
7. **HOLDS adds "no forwarder".** Q-4 says the retest goes through a forwarder seat that Tuesday raises after READY.
8. **The tool is vm2974.py / stamp2974.json in `kit-tools-x426/`** (NOT CUT). The recipe is in THE TOOL: as mk2963, one seat on, NEVER_BESIDE adds X420. PREDICTED selftest 353.

## D-decisions (drafter's)
- **D1:** seat label X426, B-number B2974A. There is no X426 in the TUESDAY briefs, and X426 / b2974a / 46522dcb2802 count 0/0/0 in OXPd history, BACKLOG and CLARIFICATIONS (control 8/4/20).
- **D2:** the tool is NOT CUT (the commission allows three files). The stamp prep cuts it from vm2963.py, sha256 f8f34f9f... (measured).
- **D3:** the Stamp slots are left as `(Sn) <name>: ____`. Tuesday writes them, as B2964 S1-S7 did for X420.
- **D4:** Q-5 (b) first carried `ls -d '...lock.d'*`. That form errors in zsh with "no matches found" when no slot is held (measured 14:17:41), so it became `find ... -name 'wave1-heavy.lock.d*'` with a control that fires (`-name heavy-slots`, 1 line).

## Q-questions for Tuesday (each with a default; Q-5 is the one that needs a ruling before the stamp)
- **Q-5 heavy slot.** Default (a): heavy.py's own two-slot rule. Slot 2 may sit beside X419 after two load1 reads under 24; otherwise it waits up to 30 min and never forces.
  - Alternative (b): wait until no `wave1-heavy.lock.d*` is held, polling every 300 s up to the latest start, then `BLOCKED: heavy slot`.
  - **This needs Tuesday's ruling:** the commission speaks of "the one OXPd heavy slot", but `heavy-slots` measures 2.
- **Q-A S7 times.** The X420 window (latest start 14:00) has passed. Tuesday sets the new LATEST START and HARD STOP. X419's own hard stop is 17:05 (its kit).
- **Q-B S5.** The retest needs a forwarder seat after READY (X421 form). Default: Tuesday raises it after READY, never during this seat.
- **Q-1 to Q-4:** as in the kit, with X420's approved defaults kept.

## UNMEASURED / could not verify
- The lab's running image, read live (fence). Records only.
- The store after the 11:54 retest. PRECHECK expects X420's after values: RECORDS 3, X307's names. Whether the retest's sign-in tries changed the store is not checked; a FAIL stops before any write.
- vm2974.py: not cut. The selftest of 353, and LIST/PLAN/DRY-RUN equal to X420's S6, are PREDICTED.
- The build and image: not compiled or imaged by the drafter. The local presence of `datasec-suite-postgres:16-ce8115080264` is not checked (X420 saved it at 10:00).
- `merge-base --is-ancestor`: not run, because the local OXPd checkout is stale (`cat-file -t 46522dcb` rc 128). The seat runs it in its fresh clone.
- Whether the M577 now posts the pick: only the retest proves it (B2969 C2/C3 remain possible).

## Chain inputs (rule 4)
| Step | Needs |
|---|---|
| 0 | S1-S7 and X420 STATUS (exists) |
| 2 | S4 and S6 files (made by the stamp prep before launch) |
| 3 | the lane (Step 2), BASE (S2), and a heavy slot (Q-5) |
| 4 | the grant rows (exist) and S7 |
| 5 | the login (Step 4) |
| 6 | PREP (Step 3), PRECHECK and PAGES-BEFORE (Step 5) |
| 7 | BOOT: DONE (Step 6) |
| 8 | the ledger (Steps 6-7) |

No step needs a file made later.

## Outside the fences
None.
- GitHub reads: `gh api -X GET` under OXPd's GH_CONFIG_DIR.
- Git on the OXPd checkout: `ls-remote`, `remote -v`, `remote get-url`, `cat-file -t` (read verbs, `--no-optional-locks`).
- Local reads: `shasum` of X420's lane tar, `tmux list-panes`, `pgrep`, `lsof`, `uptime`, `find`, `ls`.
- One Bash call containing `cd` was refused by the hook before it ran, then re-issued without it.
- No card was read.

## Launch line
`bash /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/launch_when_cool.sh Datasec/OXPd2-X426 "CLAUDE_CONFIG_DIR=/Volumes/Datasec_DEV/TUESDAY/4_Credentials/.claude BRIEF_SEAT_LEVEL=opus bash '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/brief_seat.sh' '/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2' '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-10_B2974A_SEAT-X426_oxpd1-lab-redeploy-4652.md'"`

DRAFTER B2974: DONE
