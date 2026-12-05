STARTABLE: B2659A (X238) YES at the stamp | B2659B (X237 VM half) NO until a tool `vm2659.py` is built (Q-B1, STOP-class) and X238 is READY; Part A may run at the stamp

# B2659A DRAFTER REPORT (lane A = PC, the printer chain; read-only drafter, Opus, for Tuesday s423)

Drafter's first `date`: `Sat  5 Dec 2026 21:06:54 AEDT`. Scratch: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s423/d2659a/`.

**Kits:**
- `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-05_B2659A_SEAT-X238_oxpd2-entra-wiring.md`: 31316 bytes, plus a `.measured` sidecar. `stamp_check.py` rc 0: 52 claims, 52 measured.
- `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-05_B2659B_SEAT-X237_oxpd2-vm-server-to-main-entra.md`: 31094 bytes, plus a `.measured` sidecar. `stamp_check.py` rc 0: 67 claims, 67 measured.
- Reading total: about 61 KB for the two kits. Neither old kit nor either ADDENDUM was edited.

## DIFFERENCES FROM THE COMMISSION AND THE SWEEP
These come first, as the commission asks.

1. **Base of the old kits.** The commission says both old kits name base `a1c8eadc`. They do not: both kits cite `1f21ed82` (MEASURED by `grep -o`; `a1c8eadc` appears 0 times in either kit or sidecar). `a1c8eadc` is the base of the TOOL `vm2570.py` (`:1568` and its comments). Nothing rests on the difference: `compare 1f21ed82...2e356dc0` reads `ahead 31 behind 0`, and both are ancestors.

2. **The X237 VM half cannot import the secret with the tool that exists.**
   - `vm2570.py` writes only the three image keys. It has no write for `SUITE_SECRET_NAMES`, no compose edit and no `sput`. Its `pagecheck` wants `/oxpd1/signin` 200 titled, which is false once the sign-in settings are present (`SignInRoutes.cs:141`-`:142` answer 302).
   - So "the VM brought to main with the secret imported" needs a re-cut tool. Kit B2659B specifies it as `vm2659.py`, carrying the B2573 drafter's VM-step text (`2026-12-04_B2573_DRAFTER-REPORT.md:50`-`:89`), re-checked at 2e356dc0.
   - **I did NOT build the tool.** The commission names no tool lane.

3. **Seat ids.** X238 and X237 are "used": 3 names each in `tuesday/briefs`, the old kits. The commission's lane A keeps them, and both tools PIN them:
   - lane `b2572-x238` and pane `Datasec/OXPd2-X238` (`az2572.py:78`, `:79`);
   - lane `b2570b-x237` and pane `Datasec/OXPd2-X237` (`vm2570.py:78`, `:79`).
   Neither seat ever ran: the project's `Briefs/` holds 0 names with `X238` or `X237` (control `X236` 5), and `.tools` 0 (control `b2570a-x236` 1). So I kept the ids rather than take X281. Changing them would need both tools rebuilt.

4. **The press is out of B2659B,** as the commission says. The old kit's Step 11 (AZ1/azbridge, K3, the Mac self-check) is removed. B2659B's READY line ends `NEXT: Tuesday asks the product owner for the printer hour ...`.

5. **The pickup records his 17:36:24 answer** to the 17:35 printer offer: "Not yet ... I will ask for your own hands-on test when there is a build you can use end to end at the panel" (`NEXT-PICKUP-TUESDAY.md:79`, RELAYED). The sweep (B2657 NEED KAM 1) says it was unanswered. Q-B3 quotes the pickup's text.

## BLUF
1. **X238 is startable at the stamp.**
   - The tool `az2572.py` is unchanged at sha256 `0d7f8670...`. Its selftest on my byte copy prints `SELFTEST: 81 of 81 PASS`, and `list` prints 40 entries, 6 writes, 24 refused.
   - The tool reads no repository file, so the base move touches none of its pins.
   - What held X238 is released: the token-custody card was ruled c (store `ruled_ts=2026-12-05T07:31:37`), and PR 186 merged as `d515a971`.
   - At 2e356dc0 the 13 consented scopes still equal main's list (program, `equal True`). Change 3 stays a read.
2. **X237 is not startable** until `vm2659.py` exists and X238 is READY. If Q-B1 is answered b, `vm2570.py` as built runs the image only:
   - its selftest prints `SELFTEST: 202 of 202 PASS`, and `list` reads as ADDENDUM-1 says;
   - BOOT_PIN still equals `boot.sh` at 2e356dc0 (`dcaece3c...`).
   In that case a second VM kit, with a second restart, imports the secret later.
3. **The VM is as X226, X232 and X233 left it.** None of the 51 STATUS files of 12-04 and 12-05 names a run-command, a restart or the VM. The control (X233's STATUS) reads 1.
4. **Disjointness.** `disjoint2659a.py` re-runs d2657's program with PC's final list of 12 items (AZ objects, the two `.tools` lanes and the two kits' Briefs globs). It printed `pairs 136 overlapping 0`, `empty lanes 0` and `named files missing 0`. Every control printed `True`, including two new PC controls.

## FACTS RE-MEASURED (instrument)
**GitHub (output in `gh.txt`):**
- `gh api -X GET commits/main` → `2e356dc0c4570c70170fd4663e94a055497db1f0`, read at 21:07 and again at 21:15.
- check-runs: 7, all `success`.
- open PRs: 0.
- PR 186: merged 2026-12-04T23:22:12Z, merge sha `d515a971`.

**Source at 2e356dc0** (my own tarball; certificates, `*.key` and `*.pem` excluded; 1128 files):

| Fact | Where |
|---|---|
| The prompt page's title chain (vm2570's old pointers have moved) | `HubStrings.cs:103`, `HubFrame.cs:33`, `PanelRoutes.cs:53` and `:801`, `ServerHost.cs:193` and `:196` |
| The sign-in routes | `SignInRoutes.cs:33` StartPath, `:36` CallbackPath, `:137` the prompt without settings, `:141`-`:142` the 302 |
| The authorize address | `EntraOptions.cs:15` (scopes), `:43` (the address), `:93` (the authority host) |
| The redirect address and the secret's reader | `LibraryWiring.cs:54`, `:162` |
| The import verb | `Oxpd1OnboardAgentVerb.cs:28`, `:37`, `:43`, `:191`, `:381` |
| README lines cited | `:380`, `:383`, `:384`, `:390`-`:397`, `:402`-`:422`, `:487`-`:493` |
| The boot script | `boot.sh:70`, `:196`-`:198` |
| The compose file | `compose.json:19`; `Suite__Entra` count 0 |
| CI | `ci.yml:79`, `:81` |

**Grants:** `EXPIRING-GRANTS.md` `:9`, `:16`, `:18`, `:25` and `:26`, printed with `awk NR` (`grants.txt`). The kits quote `:9`, `:16` and `:26`.

**Cards** (`decision_queue.sh show`, the only verb run):
- token custody: `choice='c'`. The show prints no note: the note text is RELAYED from the commission.
- entra-signin-live: `choice='a'`.

**Local tools:**
- `dotnet --version` prints `10.0.404`.
- heavy-slots reads `2`.
- X226's tarball is present at `277890560` bytes.
- The hashes of clone.py, heavy.py, dep2339.py, az2572.py and vm2570.py equal their pins.

## D-DECISIONS
- **D-A1:** fold each ADDENDUM-1 into its new kit, so that no separate addendum must be read.
- **D-A2:** in B2659A, replace the old token-custody HOLD POINT with Q4 (default: run the secret).
- **D-B1:** B2659B adds `cmp` and `sput-entra` and a four-key `upd`, following the B2573 spec.
- **D-B2:** drop azbridge entirely. The `jh` and `jp` reads run on the VM.
- **D-B3:** `pagecheck` expects a 302 to `login.microsoftonline.com/<tenant>/oauth2/v2.0/authorize`, with the query never printed.
- **D-B4:** the publish carries `CI=true` and `-p:NuGetAudit=false`, as kit X226 did. `--locked-mode` is a restore flag in today's kits (B2636F).

## Q-QUESTIONS FOR TUESDAY (defaults)
**B2659A** (X238). Q1 to Q4 are STOP-class.
- **Q1 (STOP):** sign-in. Default: use the stored owner sign-in first.
- **Q2 (STOP):** default: the VM read row is made in this kit.
- **Q3 (STOP):** default: consent is a read only.
- **Q4 (STOP, new):** default: run the secret now, under ruling c.
- **Q5:** default: the secret's end date 2027-03-04 (pinned in the tool).
- **Q6:** default: the names as pinned in the tool.
- **Q7:** default: gate G1, seat C4.

**B2659B** (X237). Q-B1 to Q-B3 are STOP-class.
- **Q-B1 (STOP):** the tool. Default a: commission tool drafter B2659T for `vm2659.py`. Option b: use `vm2570.py` as built, image only.
- **Q-B2 (STOP):** default: Part A may run at the stamp, taking one heavy slot.
- **Q-B3 (STOP):** default: no press in this kit.
- **Q-B4:** default: the names.
- **Q-B5:** default: gate G1, seat C6.
- **Q-B6:** default: the full edition.

**Total: 13 questions, 7 STOP-class.**

## UNMEASURED
- Every Azure, Entra and VM step. They are NEVER RUN, and `vm2659.py` does not exist yet.
- The VM's live `SUITE_SECRET_NAMES` and `compose.json`. Both are RELAYED; `jf` reads the first live.
- Whether the VM reaches `login.microsoftonline.com` outbound. Kit B2659B's `jp` only reads the 302 on the VM.
- Whether the vault value carries no line feed. The tool's pipe is DERIVED to write the exact bytes; a line feed would make `sput-entra` refuse with `value shape`.
- The note text of the token-custody ruling, as stored.

## OUTSIDE THE FENCES (disclosure)
**Reads:**
- the commission; DRAFTER_RULES; commissions B2631, B2620 and B2572T-B2573; the sweep B2657;
- the old kits and both ADDENDA, whole;
- the B2573 report, whole;
- grep reads of the pickup and the project's Briefs and STATUS files;
- `ls` of `.tools`, including `ca-ceremony-20261201/public/`. That folder holds public certificates; no file was opened or hashed.

**Instruments run:**
- GitHub `-X GET` only, under OXPd's `GH_CONFIG_DIR`.
- Two `decision_queue.sh show` calls.
- `--selftest` and `list` of az2572.py and vm2570.py, on byte copies in scratch with `TMPDIR` set to scratch (fake az only). Each left a selftest temp folder under `<d>/tmp/`.

**Writes:** the two kits, their `.measured` sidecars, this report, and scratch files.

**Not run:** az, docker, builds, HTTP to any host, and any Jira or board action.

LAST READ: Sat  5 Dec 2026 21:17:05 AEDT
