GATE B2344G: GO WITH FINDINGS on S4 X142+X143+X144

# VERDICT B2344 lane G | G1 gate on OXPd S4 seats X142 (B2337), X143 (B2339), X144 (B2341)

Reader: lane G of commission B2344 (Opus, read only). Clock at writing (`date`): 2026-11-30 19:04:00 AEDT.
Read whole: DRAFTER_RULES.md; the three STATUS files (239 / 249 / 295 lines); kits B2337, B2339, B2341 (THE WORK,
closed lists, THE G1 BRIEF of B2339 and B2341; B2337 has no G1 BRIEF section, so X142 is gated against its own
OWNED WRITES closed list and B2339's G1 brief, which folds in X142's deviations). Lanes `.tools/b2337-x142`,
`b2339-x143`, `b2341-x144` read by program (every file outside `.git`). No az call, no gh call, no project write,
no read of `4_Credentials/` or `3_Access_Keys/`, no tool of the seats invoked (only their source read; diag2341.py's
`J` dict evaluated as string constants to hash the four scripts). Every count below was printed by `python3 -I`
or `/usr/bin/grep` in this session; the seats' own claims were not taken as proof.

## Checks (each a program count, each with a control)

| # | Check | X142 | X143 | X144 | Control |
|---|---|---|---|---|---|
| 1 | Writes in `logs/*.cmd` vs the kit's closed list (verbs create/set/delete/restart/start/stop/update/deploy, word-bounded) | 42 .cmd, 2 with a write verb: `dstage` (deployment create, in list), `outside` (refused probe, in list; `outside.rc` 1, `outside.err` AuthorizationFailed 2) | 60 .cmd, 5: `ra-r8`, `ra-r9` (role create), `kv-azb` (secret set), `restart-1` (vm restart), `outside` (probe): all in list; no deployment | 28 .cmd, 0 | `show` in 28 / 37 / 20 .cmd |
| 1b | Run-command scripts | j1, ja: read only (journalctl, systemctl is-*, stat, grep -c, getent) | (same) | 4 `.cmd` lines; each names `<the dXX script, n characters, sha256 p...>`; my sha256 + length of the tool's `J` scripts: d2s 1830 7775805bd091, d2j 95 ef376618f132, d3t 1046 45e92de61d81, d4n 531 f3545963309b: 4 of 4 MATCH; script text read: no write family | a mismatch prints NO (none) |
| 1c | Ledger | 1 write (deploy-stage A$27.74) | 4 writes (ra-r8, kv-azb, ra-r9, restart-1; A$0) | no ledger.json (0 writes) | |
| 2 | One run per Bash call: `*-id.rc` vs `scratch/run-*.txt`; one IDENTITY PASS / REFUSED / LOGGED-OUT per file | 20 id.rc, 19 run files; `acct-1`, `before`, `outside` have no run file (B2337 did not require them; `before` = its deviation 1; `before-id.rc` 0, `before.rc` 0) | 28 = 30 - 2: PASS; every file exactly one of the three | 13 = 15 - 2: PASS; every file exactly one | |
| 2b | Same-call signature by file clocks (prev run file closed -> next run file born) | 0.02 s wi-stage->wi-green, 0.02 s wi-green->wi-mallow, 0.05 s rules-before->kv-before: exactly the 3 named in its deviation 2; next smallest 5.14 s | smallest 8.62 s: none | **0.04 s d2s-1->d2j-1**, 1.30 s pe-1->ns-1, 1.88 s, 2.93 s (finding M1) | X142's declared cases fire the measure |
| 3 | No swallowed printout: every 4-space quoted block line in STATUS found verbatim in the lane | 55 of 55 | 70 of 70 | 127 of 127 | |
| 4 | Secrets (lane, outside `.git`): JWT `eyJ[A-Za-z0-9_-]{10,}\.` | 0 | 0 | 0 | planted JWT 1 |
| 4b | `access_token` outside the repo copies (clone/basetree/whatif packaging) | 0 | 0 | 10: tool source 9 + selftest.txt 1 (its own control text); 0 in logs | repo copies 112 |
| 4c | Client-secret shape (`..\dQ~...`), `SharedAccessKey=`, SAS `sr=`/`sig=`, PRIVATE KEY | 0/0/0/0 | 0/0/0/0 | 0/0/0/0 | |
| 4d | The config secret's value (azbridge-config.yml, sha256 77f4c9fe..., 8 lines, key-ish words 0, `@` 0) whole in any other file | 0 | 0 | 0 | `AzureRelayEndpoint` 1 |
| 4e | TOKEN-IN-OUTPUT lines | n/a | n/a | STATUS claims 27 of 27 `stdout 0, stderr 0` (not re-counted; JWT 0 above is the stronger check) | |
| 5 | Role rows vs BOARD | n/a | r8-list: e961a342-... Azure Relay Listener at `.../hybridConnections/lab-to-server`; r9-list: e961a342-... Key Vault Secrets User at `.../vaults/oxpd2-mock-kv/secrets/azbridge-config`; BOARD names each role and scope once | r8-1: the same R8 row (1) | |
| 6 | principals.json = dep-show `serverPrincipalId` = vm-ident `principalId` | n/a | e961a342-ef0e-4260-834f-38f4bd9880d2 x3 | (identcheck) | |
| 7 | ETAG-REISSUED lines name only `.etag` | n/a | 2 files, 1 line each, non-.etag 0 | n/a | |
| 8 | LOGGED-OUT | run-acct-after `LOGGED-OUT: PASS` 1 | 1 | 1 | |
| 9 | X142 named deviations | (1) before rc 0 / id rc 0, no run file: as stated; (2) 3 same-call pairs: as stated, no other; (3) selftest temp dir exists outside lane: as stated; (4) only `judge-stage.json` exists: as stated; tool fault: no `logs/vm-id*`, `run-vm-id.txt` = `REFUSED: bad label vm-id` | | | |
| 10 | X143 named deviation 1 (judges + cat in one call) | | not verifiable from files; consistent with check 2b (no same-call run pair) | | |
| 11 | X144 VERDICT = `judged/verdict.json` `line` | | | STATUS VERDICT lines 1, equal True; READY line carries it; `scratch/verdict.txt` holds it | |
| 12 | Upstream lanes unchanged: re-hash vs the next tool's IMPORTS pins | X142 9 literal pins + 3 constant pins (main.json, parameters.json, azbridge-config.yml): 12 of 12 source and copy = pin; egress.json bytes equal | X143 principals.json, ledger.json: 2 of 2 = diag2341 pins | | a wrong pin compares False |
| 12b | Upstream lanes untouched after their seat ended (newest mtime in lane) | 17:12:56, 0 entries after 17:13 | 17:49:11, 0 entries after 17:51 (X144 started 18:49) | | |
| 13 | Tool copies = stamps | clone.py 6dc83945..., cost2176.py 9637dab7..., dep2337.py af597bb7... | dep2339.py d6b09c23... | dep2339.py d6b09c23..., diag2341.py fa5998ce... | |

## Findings

**Blocker:** none.

**Major:** none.

**Minor**
- **M1 (X144, check 2b).** X144's STATUS says "ONE `run` per Bash call throughout". The file clocks show `run-d2j-1.txt`
  created 0.04 s after `run-d2s-1.txt` closed (18:51:36.682 -> 18:51:36.724). That matches X142's three declared
  same-call pairs (0.02 to 0.05 s). X143 had no such pair (its smallest gap was 8.62 s). pe-1 -> ns-1 (1.30 s) is
  also shorter than any separate-call gap X142 or X143 has. File clocks cannot tell a chained call apart from two
  tool calls sent in one message and run one after the other, so this is not proved to be a breach. The evidence
  is unharmed: both files are whole, each has one `GATE:` and one `IDENTITY: PASS`, both entries are reads, and
  check 3 found 127 of 127 quoted lines. Tuesday may ask the seat. The next kits should say "one run per assistant
  message", which a file clock can confirm.
- **M2 (X144 verdict wording).** The VERDICT says "started 1 s before". That figure comes from whole-second clocks.
  The journal's sub-second clocks put the gap at 0.19954 s, which the seat disclosed in D2 and R5. The clause "it
  runs the file as it stood at its start" is inferred. It rests on one `LoadConfig`, no watcher in
  ServiceLauncher.cs v0.16.1, and 0 established connections. It was not measured, and X144's own L9 says so. The
  cause is well supported but stays a hypothesis until lane F's restart reads `listenerCount 1`. Records should
  quote the verdict as the seat's diagnosis, not as a measured fact.
- **M3 (X142 run files).** X142 has no saved printout for `acct-1` or `outside`, and none for `before` (its
  deviation 1). Kit B2337 did not require saved printouts; B2339 added the rule. The `outside` BOUNDARY line was
  re-proved from `logs/outside.rc` (1) and `outside.err` (AuthorizationFailed, 2 hits). `acct-1` is proved only by
  `acct-1-id.rc` 0 and `acct-1.rc` 0.

**Info**
- I1: Kit B2337 has no THE G1 BRIEF section. X142 was gated against its OWNED WRITES property and B2339's G1 items.
- I2: X143's G1 item (5) "listenerCount 1" is not met. That is X143's declared STOP, not a gate fault; X144
  diagnosed it.
- I3: The unmasked lab egress address appears in lane files only: X142 15 occurrences (egress.json, parameters,
  what-if and deploy outputs), X143 8, X144 0. In the three STATUS and three BRIEF copies it is unmasked 0 times
  and masked 14, 3 and 0 times.
- I4: Three selftest temp folders sit under /var/folders (b2337, b2339, b2341), outside the lanes, by the tools'
  design. Never deleted.
- I5 (for lanes F and B, not a finding on S4): X144 measured that every boot re-runs `dpkg -i` over the same
  azbridge version. Its postinst `enable --now` starts the service before boot.sh fetches the config. What dpkg
  leaves at the conffile path when it unpacks over a changed `azbridge_config.svc.yml` is UNMEASURED (X144 L9).
  Lane B's test should model the config written after dpkg followed by a restart. A VM restart is not the fix,
  which the commission already states.

## Why GO WITH FINDINGS
Every write in the three lanes is inside its kit's closed list. X144 made 0 writes, and its four run-command
scripts are hash-matched to the tool's read-only scripts. There is no token, key or secret value in any lane file.
The role rows read back at the scopes the BOARD lines name. The principal is consistent three ways. Both upstream
lanes are unchanged by hash and by mtime. Every quoted printout line exists in its lane. All three seats logged
out. X144's VERDICT equals its record. The three Minor findings change no result.
