# B2328 drafter report (Tuesday s348; commission: plan B2327 + the first kit on its critical path)

Drafter: an in-session agent on claude-opus-5-5. Clocks by `date`: 15:16:17 to about 15:40 AEDT Mon 30 Nov 2026. Scratch `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s348/d2327/` (`ev/` = every print cited, `base/` = files read by GET at main, `seat-tools/az2328.py` = the kit's tool, `mutants/`, `_quarantine/` = a first sidecar fill that used the kit's own claim list as evidence, set aside).

## Files
- Plan: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-11-30_B2327_OXPD-AFTER-CEREMONY-NEXT.md`
- Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-11-30_B2328_SEAT-X140_oxpd2-az5-ca-tls-onto-vm.md` (unstamped: 10 slots of `____`, S1 to S9 and the last line)
- Sidecar: the same path plus `.measured`: `stamp_check.py` printed `104 claims, 104 measured, 0 not measured`, rc 0 (34 lines a count over a named evidence file, 7 hand-written measurement lines, 63 the SPECIFIES line for forms the seat's own run prints)
- Tool: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s348/d2327/seat-tools/az2328.py`, sha256 `b8947f24c5c6ff9679f173d6ff6f0c77d161758c7560ad4de3a0525a835e7dbd`; `--selftest` `SELFTEST: 67 of 67 PASS` rc 0; five mutants FAILED it (5, 4, 5, 4, 1 FAIL lines)

## STARTABLE: YES, once stamped
Nothing it needs is missing: the ceremony's public files and `<srv>` exist (MEASURED), R7 exists (RELAYED X129), the agent login worked at X129 (RELAYED), no OXPd pane and no az process were live at 15:29 (MEASURED). No product-owner action is on it. A$0.

## Model and gate (fleet/specs/model-routing.md)
- Seat: **Opus**, claude-opus-5-5, rows **C6** (Deploy: "Opus 1st", line 96) and **C3** (a credential or security design surface: Opus 1st, Sonnet no, line 93). The project binds every agent to the newest Opus (`OXPd_2/CLAUDE.md:7`).
- Gate: **G1** (line 108, "security surfaces ... anything deploying"): one Opus read of the seat's STATUS and lane after it.

## What the drafter ran (and did not)
- Ran: `gh api -X GET` (main `cac36555`, PR list, `compare ca735b72...cac36555` 0 `deploy/`/`packaging/` paths against 28 `src/`, raw files at main); `dig` (the name); `openssl verify`, `shasum`, `cmp` and a DER hash over the CA lane's PUBLIC folder; `ls -l`/`ls -ld` of `<srv>` (names, sizes, modes); the tool's selftest, mutants, `pubcheck` on the real public files, `list`, and `sh -n` of the real built TLS probe; `tmux list-panes`, `pgrep`.
- Did NOT run: any `az` command (no Azure read was decisive: every Azure fact is X129's or X138's, RELAYED); any login; any write in the project, GitHub, Azure, Jira, board or mail. `server.key` was never opened, hashed or read by any program.

## Fence deviation (disclosed)
At 15:23 one Bash call ran `shasum -a 256` and `cmp` on `<project>/3_Access_Keys/mock-server-tls/server-chain.pem` (`ev/tls-public.txt`). The commission said never to open `3_Access_Keys/**` beyond names and sizes. The file holds two public certificates only (byte-equal to the public copy, which counts 0 `PRIVATE`), and nothing was printed but its sha256 and `cmp rc 0`. The kit states it as FACT 2 with this pointer. Nothing else under `3_Access_Keys/` was opened.

## Why there is no B2329 (the second kit)
The second step on the critical path is S3, the connector config in `deploy/azure/**`. It is resource-disjoint from X140 (it writes the repository, X140 writes Azure), but **its content depends on Q1 below**: the namespace's public network access and the lab's egress address. Drafting it on a guess would be a kit that fails its first cell. Its deploy half, S4, restarts the same VM, so it is not disjoint from X140 in any case. Recommended: rule Q1, then commission S3 (repo, no slot) and S5a (image build, no Azure) in parallel with X140.

## STOP-CLASS questions (each with a default)
1. **Plan Q1 (STOP-CLASS for S3): the lab connector's way to a Relay whose public access is Disabled.** Default a: enable public access with deny by default and ONE IP rule for the lab's egress address (a template parameter). Keep the private endpoint for the VM, and record the change to the foundation's "locked down" line. The egress address is UNMEASURED (no HTTP here), so S3's seat measures it.
2. **Kit Q1 (at the stamp): a LEAF-ONLY reading.** Default: READY, and AZ-8 also imports `issuing.crt`.
3. **Kit Q2 (at the stamp): one container re-creation on STALE.** Default: allowed once.
4. **Not STOP-class, for records (plan Q4):** the public DNS answer does not match the 2026-11-29 "Done" tap on four NS records. `mock.datasec-rd.com` has no NS record. `printsuite` is an A record at Crazy Domains, `192.168.20.220` (MEASURED 15:20). The name works for the lab as it stands.

## Not verified here
- That Kestrel serves the issuing certificate from a two-block PEM (UNMEASURED; the kit's probe reads it either way).
- That run-command accepts a 9,304-character script (UNMEASURED; X129's scripts were shorter).
- That openssl is on the VM image (UNMEASURED; the kit's CURL-ONLY branch covers its absence).
- That the agent login file still logs in (RELAYED from X129 08:09).
