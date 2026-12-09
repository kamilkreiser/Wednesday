# VERDICT B2948 on B2946 candidates (sha256 e96747ed..., 86a23f20... confirmed; live files untouched 00df367b..., edea5b02...)

## FOUND
- Minor, stamp_check.py.b2946-candidate:199-201 (_rl_size): a read-list DIRECTORY is sized with os.walk, which does not follow symlinked subdirs and counts nothing for them; a directory holding symlinks to big files undercounts (instrument: `big/dir` with a symlink loop gave 0 B). Pre-existing B2941 logic, edge case.
- Minor, :409/:419: STAMP_CHECK_REPO set to empty string means LAUNCH (advisory) mode, so a stamp script that exports an empty variable passes an over-cap kit silently (rc 0, with the "LAUNCH" mode line printed). Per Tuesday's ruling; fail-closed only for non-empty bad values. Recommend the stamp script assert non-empty.
- Minor, brief_seat.sh.b2946-candidate rc 4 message: prints "STAMP_CHECK_REPO was set to ''" if unset; cosmetic.
- No Blocker or Major.

## TESTED (HOW)
1. Launch replay, `env -u STAMP_CHECK_REPO`, 101 kits `2026-12-0[89]_*SEAT*.md` (not .measured), live rc vs candidate rc: `96 0 0` / `5 1 1`; zero differing. rc lists equal. PASS.
2. X407 kit with the given STAMP_CHECK_REPO: rc 4, total 161185 B > 153600, read only. PASS.
3. Bypass probes in stamp mode (scratch kits, 2x100000 B files): plain, symlink duplicate (deduped by realpath, counted once, still over), glob `*.bin` (refused: no file taken), "and" list, `./` and `//` forms, `#L1-5` suffix (refused as UNRESOLVED), `~` (refused): all rc 4. Only the directory-symlink undercount above got through. Documented ways out (ranges, HANDOVER+resume) are by design.
4. STAMP_CHECK_REPO: "/nonexistent", relative nonexistent, " ", "/etc/hosts": all rc 4. Empty: rc 0 (launch mode, by design). Relative EXISTING dir resolves against cwd (not tested beyond isdir logic).
5. brief_seat candidate: `/bin/bash` 3.2.57 `-n` OK; only `set -u`; SC_RC and `${STAMP_CHECK_REPO:-}` are set-u safe; every non-zero rc reaches `exit 2`; the call, /dev/null redirect and date gate unchanged (diff read whole). Message text is the only change.
6. `--selftest` on candidate copy: "selftest: OK" rc 0. Mutant (`if total <= RL_CAP:` -> `if True:`, planted in own scratchpad copy): "selftest: FAILED" rc 1. PASS.

## NOT TESTED
- Real cockpit launch via brief_seat candidate (stub/print-only not re-run by me; read diff only).
- Exception paths in launch mode (a traceback gives rc 1 and would refuse a launch); none occurred across 101 kits.
- Stamp mode on kits other than X407 and probes.

GATE B2948-B2946: GO WITH FINDINGS
