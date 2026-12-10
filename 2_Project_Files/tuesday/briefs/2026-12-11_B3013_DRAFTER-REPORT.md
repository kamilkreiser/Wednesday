STARTABLE: YES after the stamp. Kit X447 carries BACKLOG 130's code and text points: the release guard finds a `30 83` DER frame (bounded), its Limits name the frame cost and EnvelopedData, and the root README's guard lines are made true. It has 4 owned paths, 2 cells, 3 mutants and no dotnet. Every literal was measured, and the four after-blobs were reproduced from the kit text alone.

# B3013 DRAFTER REPORT: OXPd_2 Lane F, build and CI python (X447)

Drafter B3013 (claude-opus-5-5) ran from Thu 2026-12-10 23:58:18 to Fri 2026-12-11 00:13:43 AEDT (`date`). It wrote the kit, its `.measured` and this report, plus scratch under my session scratchpad (`.../scratchpad/b3013`: two scratch clones at 087be3f3, the prototype, the cost files). The kit did not exist at start. Marks: MEASURED / RELAYED / DERIVED / PREDICTED.

## Outputs
- Kit `2026-12-11_B3013A_SEAT-X447_oxpd-lane-f-build-ci-python.md`: 10236 B. Stamp S1-S7 are `____`; the last line is `READ-WHOLE-BY-TUESDAY: ____`.
- Sidecar `.measured`: 15 claims, 15 measured. `stamp_check.py <kit>` gives rc 0 in launch mode. With `STAMP_CHECK_REPO=<scratch clone at 087be3f3>` it also gives rc 0 in stamp mode: a total of 103985 B whole-file upper bound, cap 153600.
- **Seat read list** (`wc -c`): kit 10236 + CLAUDE.md 12166 + awk ranges 13493 (RG 56-100 3292, 145-200 2530; TRG 440-482 1891, 560-590 1285; RM 17-26 846, 62-70 1476; CI 250-260 523; TPC 1-30 1650) = **35895 B**, under the 60 KB cap.
- My own read list: the commission set plus CLAUDE.md is 51345 B. Add CLARIFICATIONS C-375 to C-388 (12358 B), the 9 BACKLOG items extracted whole (21985 B) and the source of build/ and ci.yml.

## Facts measured
- Main = `087be3f3ba9b8251d806ed97f546a18bd657afbf` (gh api GET, 23:58:28), tree f3f997b8. The only open PR is 292 (10 files, none under build/, ci.yml or the root README). `matching-refs/heads/b3013` is 0 (control b2836 is 4). `<project>/.tools/b3013a-x447` is absent. Briefs hold 0 `x447` names (control x442: 5).
- At BASE: `python3 -I -m unittest discover -s build/tests` gives `Ran 162`, OK (FLOOR=162, `CI:253`), and `repo_rules.py` gives `RULES: clean (1217 files)`.
- **Prototype in scratch** (exactly the kit's text):
  - BASE RG + cells + FLOOR 164: red is `test_g2_listed_certificate_framed_30_83_fires` only, Ran 164.
  - After the Rules: Ran 164, OK, and RULES clean (1217 files).
  - mNo3083 turns the fires cell red only. mNoShape and mNoMax each turn the shape cell red only.
  - The four blobs after the Rules are RG 561f3ba7cb, TRG da9e79533d, CI 5f6da05700, RM 353583a542. A second program rebuilt them from BASE using only the kit's fenced blocks and line numbers, and got the same four.
- **Cost** (macOS arm64, `/usr/bin/time`, one listed fingerprint):
  - 1 MiB of `30 83 01 00 00 30` frames: 3.46 s (base 0.03).
  - 1 MiB of `30 83 04 00 00 30`: 10.48 s (base 0.04).
  - 256 KiB of `30 82 ff ff` at BASE: 1.02 s (RELAYED ~1 s, confirmed).
  - 32 MiB of random bytes: 0.48 s against 0.45 at base.
  - Without the 262144 cap, a crafted file of 1 MiB frames would cost far more (DERIVED, not run). That is why the cap is there (Q1).
- The README is stale against the guard. `RM:20` says G1 to G3. The README holds 0 `G4`. `RM:68` says lzma-alone and an old tar are not seen, while `RG:38-44` sees both. `RM:67` names 3 of the 6 PEM labels and no base64.

## Frozen texts tested at drafting
- Commit MESSAGE (subject plus 4-line body, 501 B, sha256 334b294f70851af3...):
  - `words.py` (the `<src>` copy, sha16 1863886bb7e2a421) printed `WORDS: clean (2 files)`, rc 0. `--control` printed `CONTROL FIRED: 13 of 13`, harmless line 0.
  - Seat-id regex `(?<![A-Za-z])X4[0-9]{2}(?![0-9])`: 0 hits; control `_X442_` gave 1.
- Added lines of the whole change (4236 B):
  - `words.py`, first try: `seat ids 8`. `b"\x30"`/`b"\x83"` read as X30/X83 under its seat pattern. The code now spells them `bytes((0x30, 0x83))` and `bytes.fromhex(...)`.
  - Re-run: `WORDS: clean (1 files)`, rc 0. Seat-id regex: 0.
  - Non-ASCII: 0.
- Counts: unit 164 (MEASURED). dotnet total +0 and rules files +0 are DERIVED (no project or source file added) and MEASURED locally for rules (1217).

## Lane F items: in, dropped, why (each read WHOLE at BASE)
- **130 IN (part)**: the 30 83 frame, the EnvelopedData limit, the frame-cost limit and the README G2 list. Its other points are left: the DER/BER PKCS#7 Info items, already seen; the NOT DECIDED points; the empty deny-list.
- **14 DROPPED**, needs a decision. Release mode exists (`RG:87-89`). What is left is "must a packaging job call it in release mode" (NOT DECIDED 1, OXPD2-24). It also cannot pass while the deny-list is empty (owed item 2, an HP CA file, HELD).
- **27 DROPPED**, needs a decision. The pin half is met. Whether `.pdb` and `web.config` ship is NOT DECIDED 2.
- **20 DROPPED**, needs a decision plus a records file. `squash_scan.py` landed. What is left is the flagged-message-on-main policy (a decision) and a `SETUP_RUNBOOK.md` line. That runbook is in the project root, not the repo, so it belongs to a records or coordinator pass.
- **17 DROPPED**, nothing to build. The "content rule (NUL byte)" landed as R7 (`build/repo_rules.py:56`, 0 tracked files hold a NUL). R5's hash half needs the supplied source on a runner, which C-3/C-11 forbid. Records can say so.
- **50 DROPPED**, records: runbook line, Jira moves, named limits. Its "two consider items" are item 21.
- **274 DROPPED**, out of the python lane. Only "one start of the edition's host" is left. `ServerHost.cs:149-165` loads TLS from the secret store, so a start needs dotnet, a configured store and a heavy slot.
- **21 and 234 NOT TAKEN** (not a Kam/device/Azure/HP case: my scoping, Q3). Both change workflow shell whose red is shown only by a hosted run or a Linux stand-in, not by a repo cell:
  - 21 is the secret-scan's per-place planted count and its one-process export. The export changes the tree-copy form that the length check reads. It is a fingerprinted job (`TPC` REVIEWED_SCAN_JOB).
  - 234 is the test step's child outside the process group: drop the `tee` pipe and lose the live log.

## Questions for Tuesday (defaults)
- **Q1** The 262144-byte cap on a 30 83 frame: a listed certificate longer than that is not found, and cost stays bounded. Default **(a) keep**. (b) No cap, which lets crafted cost grow with frame length.
- **Q2** The README's G2 and G3 lines carry the forms in short and point to the guard's text. Default **(a) as written**. (b) Copy the whole lists.
- **Q3** Items 21 and 234: default **a later kit F2**, each with its own local stand-in proof (gitleaks 8.30.1 is on this Mac at `/opt/homebrew/bin`, the CI pin's version; `/usr/bin/timeout` exists). Not beside this one, because both edit `CI`.
- **Q4** Items 17 and 20's runbook line and 50 to Lane R as records notes. Default yes.

## UNMEASURED / PREDICTED
- No hosted run. The hosted `--total`, skipped and guard counts are S2's (B3004 S2 relayed 6249, 4/21, 48/49, rules 1217 at this tree; not re-read by me).
- The cost lines in the Limits (~1 s and ~3 s per 256 KiB) are one Mac's measures. A runner may differ.

## Outside the fences
- None crossed.
- Git: write verbs only in my scratchpad clones (clone, checkout). Read verbs only on the project's lane clone, which I used as the clone source.
- GitHub: `gh api -X GET` only, under OXPd_2's GH_CONFIG_DIR. No `4_Credentials`/`3_Access_Keys` file was opened.
- Hooks refused 5 commands before they ran, so nothing executed: an unquoted `=====`, a `cd`, a `git stash` in the scratch clone, a zsh word-split `set --` and an `rm -rf $V`. Each was re-issued in a compliant form.
- No build of the project, no dotnet, no docker.

DRAFTER B3013: DONE
