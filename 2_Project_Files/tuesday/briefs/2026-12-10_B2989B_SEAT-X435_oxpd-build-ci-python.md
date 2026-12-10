From Tuesday, Datasec / OXPd_2. **STATUS is the channel**; a question: last line `STOPPED: NEEDS TUESDAY <q>`. **Seat X435 (kit B2989B, Lane F of sweep B2988): BACKLOG 130, the release guard's open record points. G2 finds a DER certificate in a `30 83` frame (one over 65535 bytes); the guard's Limits name the EnvelopedData case; the root README's G2 and G3 lines name what the guard reads.** One commit, gate **G1**. Python and text only: no dotnet, no heavy slot. Nothing weakens a check, changes a required check or needs an org or repository setting; CodeQL is never bypassed.

## WHY (MEASURED by drafter B2989 19:44-19:53 at 748838db; `RG` = `build/release_guard.py`, `TG` = `build/tests/test_release_guard.py`, `CI` = `.github/workflows/ci.yml`, `PC` = `build/tests/test_pipeline_controls.py` (READ ONLY), `RM` = `README.md`)
- Who: BACKLOG 130 (RELAYED): "a DER certificate over 65 539 bytes (a `30 83` frame) is not found either"; "a certificate inside EnvelopedData's encrypted content is unreadable by any guard"; "the root README's G2 form list is incomplete". Shape TUESDAY'S.
- `RG:180-188` `embedded_der_fingerprints` searches `b"\x30\x82"` only; `RG:61-62` "A DER certificate is found by its 30 82 frame only (one shorter than 256 bytes is not)."
- `RM:67` G2 names only `CERTIFICATE`, `TRUSTED CERTIFICATE`, `X509 CERTIFICATE` and DER, while `RG:12-26` also reads `PKCS7`, `PKCS #7 SIGNED DATA`, `CMS` and base64 without markers. `RM:68` ends "Formats with no magic bytes are not seen: brotli, lzma-alone, an old tar without `ustar`." while `RG:31-44` sees those and more (stale).
- `CI:253` `FLOOR=162`; `PC:95` requires FLOOR = the count of test cases under `build/tests` (162: indented `def test_` 4+12+7+29+43+54+13, column-1 0). `PC` fingerprints read FLOOR as N (`PC:25`, `PC:28`): no fingerprint moves.

## RULES (CLOSED; else a STOP question)
1. **`RG:180-188`** become exactly:
```
def embedded_der_fingerprints(data):
    """SHA-256 of every byte run framed like a DER certificate: 30 82 <2 length bytes> or 30 83 <3 length bytes>."""
    for frame, size in ((b"\x30\x82", 2), (b"\x30\x83", 3)):
        start = data.find(frame)
        while start != -1:
            if start + 2 + size <= len(data):
                end = start + 2 + size + int.from_bytes(data[start + 2:start + 2 + size], "big")
                if end <= len(data):
                    yield hashlib.sha256(data[start:end]).hexdigest()
            start = data.find(frame, start + 1)
```
2. **`RG:61-62`**'s sentence becomes "A DER certificate is found by its 30 82 or 30 83 frame only (one shorter than 256 bytes, or of 16 MiB or more, is not), and one inside the encrypted content of a PKCS#7 or CMS EnvelopedData is not readable." Re-wrap `RG:59-67` only. Nothing else in `RG`.
3. **`TG`**: after `der_run` (`TG:476-479`) add `der_run83(size)` (the same body, `[:size - 5]`, prefix `bytes.fromhex("3083") + (size - 5).to_bytes(3, "big")`); as the first cell of `CertificateFormsBeyondThePemCertificate` (`TG:482`) add `test_g2_der_run_in_a_30_83_frame_fires`: `run = der_run83(70005)`; deny-list its sha256; `big.der` = run, `wrapped.bin` = `b"prefix bytes:" + run + b":tail"`; code 1 with `GUARD: G2 big.der` and `GUARD: G2 wrapped.bin`; then deny-list `OTHER_SHA256`: code 0 and `GUARD: clean (2 files)`.
4. **`CI:253`** `FLOOR=162` becomes `FLOOR=163`. No other byte under `.github/`.
5. **`RM:67`** becomes: "- G2: no certificate of a release artefact is on the deny-list, and no path, with every folder and ZIP member name in it, holds the development CA's file name. A certificate is read as PEM labelled `CERTIFICATE`, `TRUSTED CERTIFICATE`, `X509 CERTIFICATE`, `PKCS7`, `PKCS #7 SIGNED DATA` or `CMS` (the last three a PKCS#7 bundle), also in UTF-16 text that starts at an even byte of the file; as DER framed `30 82` or `30 83`, alone or inside any file; and, while the list holds a fingerprint, as base64 without PEM markers (a JSON `x5c` value, or bare, wrapped or indented base64). A certificate inside an EnvelopedData's encrypted content is not readable." **`RM:68`**: the magic list adds "lzip, xar, squashfs, WIM, an OLE compound file"; its last sentence becomes "It also sees lzma-alone, an old tar without `ustar` (by its header checksum), zlib in a file that is not plain text, an ISO 9660 image and a .NET single-file bundle; brotli has no magic bytes and is not seen." Nothing else in `RM`.

## CELLS AND PREDICTION
Drafter's prototype (scratch copies at 748838db, Python 3.14.10, 19:51): Rule 3 on BASE's `RG`: the new cell the only red of `TG`; with Rule 1 `TG` Ran 44, OK; Rule 4 with 163 cases: `PC` Ran 7, OK (at `FLOOR=162` its floor cell fails). NOT run: Rules 2, 5, `repo_rules.py`, `build/tests` in a full clone. Mutants (applied, run, undone; `git diff --quiet`): **mFrame** `RG:180-188` back to BASE: the new cell red only; **mFloor** `FLOOR=162`: `test_unit_test_floor_equals_the_number_of_planted_controls` red only. Else STOP. PREDICTED hosted: total **6213** (no .NET change), RULES **1213** (no file added), unit and floor **163**, guards 48 and 49 (BASE: run 48481715177, job logs by GET).

## PLACES
**BASE** = S2's main. `<project>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2`; `<lane>` = `<project>/.tools/b2989b-x435`; `<clone>` = `<lane>/clone`; `<src>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s487/d2830/kit-tools-a` (READ-ONLY; copy `clone.py`, `hosted3.py`, `words.py`); `<briefs>` = `<project>/1_Project_Definition/Briefs`. Branch `b2989b/x435-release-guard-30-83-frame` (push only it); launch name `Datasec/OXPd2-X435`; never `cd`.
**OWNED PATHS** (`<lane>/gate/owned_x435.txt`; `diff --name-status --no-renames <BASE>`) exactly `M RG`, `M TG`, `M CI`, `M RM`. **Any other path (`PC`, `build/repo_rules.py`, `src/**`, `tests/**`, BACKLOG.md, Jira): STOP.** A change that weakens a check, moves a fingerprint or needs a setting: STOP.
**PARTITION** (a breach = STOP): beside, if launched, **X434** (8 files under `src/Datasec.Suite.Adapters.Oxpd1.Agents/` and its tests), **R450** (`1_Project_Definition/**`, `BACKLOG.md`), **X433** (`.tools/b2979a-x428` and its `gate/owned_x428.txt`); 0 shared. Nobody writes BACKLOG.md, CLARIFICATIONS, an `owned_x428.txt` README or another seat's clone. No heavy slot.

## REFUSE AT ONCE (Step 0, before `<lane>` exists)
A Stamp slot unfilled or the last line not `READ-WHOLE-BY-TUESDAY: DONE`; a `<src>` sha256 not S6's; `<lane>` exists; `matching-refs/heads/b2989b` not 0 (control `heads/b2836` 4); an `x435` name in `<briefs>` but this seat's STATUS and kit copy; a pane S3 refuses; BASE blobs not RG `1b1959abdc`, TG `b37f691a44`, CI `c64011698d`, RM `b1854aa63b`, unless S2 names the move.

## THE WORK
0. FIRST line of `<briefs>/2026-12-10_B2989B_X435_STATUS.md`: `PROGRESS B2989B-X435: PENDING` within 5 min; REFUSE AT ONCE; `cp -n` kit to `<briefs>`, `cmp`. Each step appends `WORKING: Step <n> <what> <clock>` (`date` in that command; temp + `os.replace`).
1. **Setup.** `<lane>/{logs,scratch,_quarantine,gate,keep}`; tools; owned list; `<lane>/gate/commit-message-x435.txt` (subject `Release guard: a DER certificate in a 30 83 frame is found; the README names every form the guard reads`), sha256 in STATUS; `python3 -I <lane>/clone.py '<clone>' seat`; `switch -c` at S2. **PRIOR WORK** by `gh api -X GET`: an open PR or unlanded branch on an owned path: STOP. Re-print WHY lines by `grep -n` (mismatch: STOP question). BASE: `python3 -I -m unittest discover -s '<clone>/build/tests'` Ran 162, OK (PREDICTED from hosted; else STOP question); `python3 -I '<clone>/build/repo_rules.py' '<clone>'` = `RULES: clean (1213 files)`.
2. **Tests first** (Rule 3): red = the new cell only, else STOP.
3. **Rules 1, 2, 4, 5.** `build/tests` Ran 163, OK; mutants as CELLS.
4. **Chain:** `git add` the 4 by name; OWNED PATHS by program (plant `PC`: fires; quarantine it); `repo_rules.py` = `RULES: clean (1213 files)`; `CI` bytes printable ASCII and LF only.
5. **CHECKS:** `words.py` on the message and added lines, exit 0; `(?<![A-Za-z])X4[0-9]{2}(?![0-9])` over both, 0 (words.py stops at X399; control `_X435_` fires); non-ASCII ADDED 0.
6. **Commit, push, hosted.** ONE commit `-F` the message, configured identity only (no `git -c user.*`, no `GIT_AUTHOR_*`/`GIT_COMMITTER_*`; print `git log --format='%h %ae | %ce'`); push; `python3 -I <lane>/hosted3.py <sha40> <lane>/logs --wait --total 6213 --rules 1213 --skipped-linux 4 --skipped-windows 21 --unit 163 --floor 163 --hardened-scan --guard-linux 48 --guard-windows 49`. **Main moved** (X434 may land first): rebase (owned-path conflict: STOP), Steps 1 and 3 again; `--unit`/`--floor` = moved main's + 1, others moved main's (job logs by GET). Hosted red: STOP, never re-run.
7. **CONTEXT:** ~70% no new step; ~75% `<briefs>/2026-12-10_B2989B_X435_HANDOVER.md`, last line `HANDOVER B2989B-X435: next <step> | done <steps>`.
8. STATUS: PRIOR WORK, red-first, mutants, NOT RUN; FOR RECORDS: 130's `30 83`, EnvelopedData and G2-list points met at `<sha40>`; the deny-list still holds 0 fingerprints (owed item 2). **LAST LINE:** `READY B2989B-X435: <sha40>` | `STOPPED: NEEDS TUESDAY <q>` | `BLOCKED: <why>` | HANDOVER.

## READ LIST, HOLDS
Whole at BASE: `<project>/CLAUDE.md`, `RG`, `RM`; by `awk` range: `TG` 1-100 and 470-520, `CI` 239-262, `PC` 1-60 and 85-100. The known classes 247 (a Server.Tests cell at its 120 s bound, CELL-WATCH `step start`) and 204 (`ContextTests.N08`/`N14`, `ScanTests.S08`/`S11`, `WriteTests.W05`, Lab `Oxpd1WriteTests.V04`) are local-run classes; this seat runs no .NET: every hosted red is a STOP. No printer, Azure, deploy or human message; quarantine; no B-number or seat id in the repo. **No history.md entry, even at wrap: STATUS only.**

## Questions with defaults
Q1 `RM:68`: (a) fix its stale last sentence and list with G2's line; (b) G2's line only. Q2 Rule 2: (a) also name the EnvelopedData limit; (b) the frame sentence only.

## Stamp
- (S1) STAMP: ____
- (S2) BASE (main sha40; hosted Total; rules count; unit and floor): ____
- (S3) PANES: ____
- (S4) Q-ANSWERS: ____
- (S5) MODEL-AND-LEVEL: ____
- (S6) TOOLS-SHA (`<src>` files): ____
- (S7) HARD-STOP (start, push-by, READY-by, stop): ____

READ-WHOLE-BY-TUESDAY: ____
