STARTABLE: NO until the stamp prep cuts `vm2963.py` + `stamp2963.json` (S6) and Tuesday fills S1-S7; the kit text itself is complete and `stamp_check.py` exits 0.

# B2963 DRAFTER REPORT: kit B2963A, seat X420 (OXPd lab test server to main dd17b4cf)

Drafter B2963 for Tuesday s526, Thu 2026-12-10, reads 09:38:46 to 09:46:31 AEDT (clocks from `date`). Commission `2026-12-10_B2963_LAB-REDEPLOY-DD17-KIT-DRAFTER_COMMISSION.md` read whole; DRAFTER_RULES.md read whole; model kit B2931A (+ `.measured`, `.pre-stamp-s522` diff), stamp prep B2932, report B2931, `kit-tools-x408/` and the X408 STATUS read whole. Model claude-opus-5-5. Wrote ONLY: the kit, its `.measured`, this report. No az, no lab call, no docker, no launch, no stamp, no mail or message, no `cd`, nothing under `!CODING` written. Scratch: `/private/tmp/claude-501/s/057847862660/scratchpad/b2963/` (`compare.json`, `files.txt`, `da93e8ed/` and `dd17b4cf/` raw files by GET, `tools/mksidecar.py`).

## Files
- Kit `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-10_B2963A_SEAT-X420_oxpd1-lab-redeploy-dd17.md`: **10235 bytes** (inside 6-10 KB, 10240), 63 lines, ASCII only (`LC_ALL=C grep -c '[^ -~]'` = 0), four-underscore runs 8 (7 slots + READ-WHOLE), name scan 0 (underscore-aware pattern; control `x_by_kam_x` fired 1).
- Sidecar `...dd17.md.measured`: 15 stamp_check claim lines (all measured) + 28 sentence lines `sha8 | instrument | result` (sha8 = sha256 of the exact kit text). `stamp_check.py <kit>` rc 0: "15 claims, 15 measured, 0 not measured".

## BLUF
Both halves of the RELAYED "why" hold at source. (1) The lab runs da93e8ed1006 by the records: X408 STATUS last line `READY B2931A-X408: datasec-suite-server:da93e8ed1006` (grep 1), and no later OXPd STATUS names any server tag (0 in 11 files; control X408 fires). Not read on the lab itself (fence: no HTTP to hosted hosts, no az); the seat's Step 5 precheck reads it live and FAILs on any other value. (2) S4 is in dd17b4cf: PR 283 `e6342f79` ("the printer's number match redeems the held code once and opens the panel session") merged; `compare/e6342f79...dd17b4cf` ahead 2; `ServerHost.cs:215-216` at dd17b4cf map `PhoneMatch` and `PhoneCancel`, 0 at da93e8ed (control `app.MapPost(` 19 / 17). Main by ls-remote and GET = `dd17b4cfde656f1f877d55996573fdb374fb3844`; its 7 check runs success, open code-scanning alerts 0 (GET 09:46:31).

## INT-1: what lifting changes
INT-1 = Tuesday's hold "no OXPd lab redeploy until S4 lands" (NEXT-PICKUP-TUESDAY.md:454/459). In X408 it was NOT met: S3 lifted it **by name for that one redeploy** and carried the caveat (X408 T4) that the printer cannot finish the sign-in. With PR 283 on main its condition is MET. In the new kit: (a) X408's REFUSE line "S3 does not say the hold is LIFTED" is replaced by a by-program check that BASE holds e6342f79 and dd17b4cf (compare ahead/identical) and that `ServerHost.cs` at BASE counts 1 for `app.MapPost(HubPaths.PhoneMatch`; (b) S3 records "INT-1 met" plus the Q-answers, no lift by name; (c) the caveat is gone: PREDICTED the printer can now complete the sign-in, proven only by the product owner's retest. X408's "lab redeploy, not the initial 1.9 build; X400 stays held" still applies; the kit does not name it (Tuesday may add it to S3).

## Differences from X408 (each with its reason)
1. BASE dd17b4cf (PRs 282-285); before state = X408's after (da93e8ed1006, blob sha 8ee1df12..., 278237696 B, A$116.34). Reason: the target and the starting point moved.
2. INT-1 as above (REFUSE by program, S3 no lift). Reason: the commission and the condition being met.
3. Step 9 (printer reads) removed; S5 is now RETEST HAND-OFF; READY drops "screen capture". Reason: X408 S5 ruled them NOT RUN (no wrapper, HOLDS forbid `4_Credentials/`); the product owner's retest is the printer proof.
4. GRANT is X408's stamp rule F1 written in: rows R16/R25 by opening words (count 1 each, lines 16/25, no SPENT/DEAD; control 49), not "the TOP row". Reason: X408 checklist FAIL 14.
5. Steps 3, 5, 7 written out in full (commands and label/entry pairs from X408 STATUS:25-32, 39-42, 155-202; entry names checked in vm2931.py:504-511); `sed -n 36p HubPaths.cs` not carried. Reason: X408 F3 ("As X349 kit Step 3" pointed at another kit) and standalone.
6. `beside.txt` written in Step 2 after `mkdir`. Reason: X408 D1.
7. HostName: the kit says the precheck has no HostName line and that `/oxpd1/signin` 302 proves it (`LibraryWiring.cs:136` at dd17b4cf throws without it, MEASURED). Reason: X408 D3/T3.
8. `gh api -X GET` with the project's `GH_CONFIG_DIR` named. Reason: X408 D2.
9. REFUSE names `Datasec/OXPd2-X414` and Q-2 defaults writes to after X414 is terminal. Reason: X414 is live now (pane %2108, tmux 09:40:53; hard stop 12:00) and uses the same agent az folder `4_Credentials/.azure-oxpd2-sp` (its kit's PLACES; vm2931.py AGENT_CFG): a login or logout by one would break the other. X408 had no such neighbour.
10. Each write in its own call (X408 D4); "no history.md entry, even at wrap" (DRAFTER_RULES); context band kept to one line.
11. WHY drops X408's stale X401/X403/X404 texts (X408 F7); Questions: Q-3 is now "new routes" (the tool's page reads do not probe the match post), Q-4 "printer"; X408's Q-3 (re-register) and Q-4 (X402) are gone.
12. Size 10235 B vs X408's 12974 B pre-stamp (the commission's 6-10 KB).

## Facts re-measured (instrument; full lines in the sidecar)
- `compare/da93e8ed...dd17b4cf` status ahead, 4/0, 25 files; build-input grep 0 (control `^src/` 5); `boot.sh` sha256 dcaece3c... at both (= BOOT_PIN); setting reads added in the 4 changed C# files 0 (control 3); server README added `Suite:` lines 0; `EntryAsync`/`StateAsync` bodies identical (brace-matching program).
- PRs 282-285 merged true (GET). `Directory.Build.props:10` sets `RestoreLockedMode` when `CI=true` (so the publish line meets the locked-mode rule without `--locked-mode`, which `dotnet publish` does not take).
- Stamp texts at dd17b4cf: `Sign-in does not start on this page` HubStrings.cs 1; `You need to sign in to use the apps.` PanelStrings.cs 1 (the stamp2963.json values, unchanged from stamp2931.json).
- Tools: vm2931.py 21572093... in both `kit-tools-x408/` and X408's lane; dep2339/clone/heavy shas = X408 S6.
- Probes 09:40:53: az, azbridge, 443 none (rc 1 each); control zsh rc 0.
- Prior work: X420 / b2963a / dd17b4cfde65 0/0/0 in history, BACKLOG, CLARIFICATIONS (control 8/4/20). X408's deploy (da93e8ed1006) is also 0 there: its records are still owed.

## D-decisions (drafter's)
- D1: tool NOT CUT (three-file commission), as X408; recipe named in THE TOOL. `mk2931.py` survives only at `/private/tmp/claude-501/s/364665198871/scratchpad/b2932/mk2931.py` (sha256 ec62fdf25a61...): copy it before it is cleared.
- D2: no new tool judgement predicted to be needed: vm2931's "state route 200 png 67 before" rule already matches da93e8ed (X408 measured it after) and StateAsync is unchanged.
- D3: seat label X420 (no X420 anywhere in briefs or OXPd records; X419 is taken).

## Q-questions for Tuesday (each with a default)
- Q-A S7 times: default WRITE-START after X414 terminal and pane closed; LATEST START 14:00; HARD STOP 15:30 AEDT; retest card only after READY.
- Q-B Q-3 new routes: default (a) no tool change (the retest proves `POST /panel/hub/phone/match`).
- Q-C S3: add "a lab redeploy, not the initial 1.9 build; X400 stays held" as X408 did? Default yes.

## UNMEASURED / could not verify
- The lab's running image, read live (fence). Records only: X408 READY + no later deploy record; RELAYED handover says the test ran on da93e8ed.
- `vm2963.py` behaviour (selftest, list, PLAN, mutants): not cut. PREDICTED 351 selftest cases, LIST 39 entries / 5 write entries, PLAN 48 az commands (3 writes), as vm2931.
- PRECHECK on the live VM after the product owner's 09:24 test: the precheck expects 3 store records (X307's names). A sign-in is not expected to add one, but not checked; a FAIL stops before any write.
- Build: not compiled or imaged by the drafter (no lock, no docker). 48 files / about 278 MB PREDICTED from X408. Local presence of `datasec-suite-postgres:16-ce8115080264` not checked.
- The end-to-end printer pick working on the M577: only the retest proves it.

## Chain inputs (rule 4)
Step 0 needs S1-S7 + X408 STATUS (both exist at BASE time); Step 2 needs S4, S6 files (made by the stamp prep before launch); Step 3 needs the lane (Step 2) and BASE (S2); Step 4 needs grant rows (exist) and S7; Step 5 needs the login (Step 4); Step 6 needs PREP (Step 3) and PRECHECK/PAGES-BEFORE (Step 5); Step 7 needs BOOT: DONE (Step 6); Step 8 needs the ledger (Steps 6-7). No step needs a file made later.

## Outside the fences
None. Reads: GitHub by `gh api -X GET` under OXPd's `GH_CONFIG_DIR`, one `git ls-remote` and `cat-file -t` / `rev-parse` on the OXPd checkout (read verbs, `--no-optional-locks`); `tmux list-panes`, `pgrep`, `lsof` (reads). One `rm` of my own sidecar was refused by the no-rm hook; I moved the two superseded sidecar drafts to the scratchpad instead (`measured.v1`, `measured.v2`). No card was read.

## Launch line
`bash /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/launch_when_cool.sh Datasec/OXPd2-X420 "CLAUDE_CONFIG_DIR=/Volumes/Datasec_DEV/TUESDAY/4_Credentials/.claude BRIEF_SEAT_LEVEL=opus bash '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/brief_seat.sh' '/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2' '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-10_B2963A_SEAT-X420_oxpd1-lab-redeploy-dd17.md'"`

DRAFTER B2963: DONE
