# VERDICT B2925-X401: QA gate round 1 of 2, CODE-ONLY, seat X401 (kit B2909A), Wed 2026-12-09

Head `18b6350897ade05e6c1099289b907a2d0343ec6f` on branch `b2909a/x401-oxpd1-repin-1-9`; main `898bfb32fb0c1826d6925f38e12840791fc4ccec`.
I used read-only git verbs in the seat's clone (`--no-optional-locks`: show, diff, grep, ls-tree, check-attr, status, rev-parse, log) and GitHub GETs with the project's GH_CONFIG_DIR. I did not open that folder. Scratch went to my own scratchpad.
I ran no fetch, checkout, build, test, push or comment, sent no message, and opened nothing under 4_Credentials or 3_Access_Keys.

## Summary

The 35 contract files change only their line endings: CR LF becomes LF.
- With CR at end of line and whitespace ignored, the real content change is 0 lines in every one of the 35 files.
- The new bytes are, byte for byte, the entries of HP's `OXPdLib-1.9.0.jar`, taken from the pinned SDK 1.9.0 zip.
- `inputs.sha256` matches the new bytes for all 35 files.
- The README edits are the kit's verbatim text, and every version claim in them is true at head.
- No code or test depends on the old bytes. The hosted run on this head shows 5981 tests, 0 failed, and RULES clean (1174 files).

There are no Blocker or Major findings. There are four Minor or Info findings, all in records or outside the diff.

## FOUND

- **F1 Minor (records, not repository text).** The B2916 stamp prep, at `2026-12-09_B2916_X401-STAMP-PREP.md:137` (F13), says "`openssl cms -verify` ... CMS Verification successful". The kit Stamp S1 (`B2909A...md:61`) and STATUS :52 both relay that line.
  - Instrument: OpenSSL 4.1.0, `openssl cms -verify -inform DER -in JARSIGNK.RSA -content JARSIGNK.SF -binary`.
  - With the default purpose, the command prints **"CMS Verification failure ... unsuitable certificate purpose"**.
  - With `-purpose codesign` or `-purpose any`, it prints **"CMS Verification successful"**.
  - The signer is `O=HP Inc., OU=HP Cybersecurity, CN=HP Inc.`, under the DigiCert Trusted G4 Code Signing RSA4096 SHA384 2021 CA1 chain.
  - So the signature claim holds only with the purpose flag. The record should name the flag.
  - The seat did not claim to have run the check: STATUS :52 and :71 say NOT RUN and attribute the claim to the stamp. That is honest.
  - No repository README claims a signature check. CR:10-11 claims only "each file's SHA-256 is its entry's digest in the jar's manifest", which is true (MEASURED below).
- **F2 Info.** CR at BASE, lines 10-11, carried the parenthetical "(plan 03, row WP0.4: the 1.8.4 package's jar has the same name and another hash)". Head drops it.
  - This is exactly Rule 3's replacement (the block is present verbatim, MEASURED by a python substring check), so it is not a deviation.
  - The plan-03 note about the 1.8.4 package is no longer in the contracts README. It remains true and lives in plan 03.
- **F3 Info, outside the diff and not owned.** `src/Datasec.Suite.Server/README.md:232` still cites "HP's 1.8.4.1 SDK documentation (`OXPdLib-1.8.4.XML`".
  - This is true as written: it is another file, about the documentation XML. The kit and STATUS :76 already record it FOR RECORDS.
  - `git grep -E '1\.8\.4|OXPdLib-1\.8'` at head finds only this line plus the four intended "1.8.4.1" mentions (CR:9, CR:11, AR:216, LR:316).
- **F4 Info.** Check runs on head: 4 (linux, windows, rules, secret-scan), all success, run 48244453724 attempt 1. Main's push carried 7, including 3 CodeQL Analyze runs.
  - No CodeQL result exists on this head, because no PR is open. It is NOT TESTED here and is Tuesday's to read at PR time.

## TESTED (question by question)

**(1) Real content change: none. Line endings only.**
- Whole diff, `git diff --numstat -w` and `--ignore-cr-at-eol` between main and head: only the 4 non-contract files print (CR 7/4, list 35/35, AR 3/3, LR 2/2). **All 35 `contracts/oxpd1/hp/**` files print nothing: 0 real changed lines each.**
- Plain `--stat` gives 39 files, 27496 insertions and 27493 deletions. That equals 27449 + 35 + 12 and 27449 + 35 + 9, matching STATUS :34.
- Sample, with plain numstat and `-w --ignore-cr-at-eol` numstat for each:

  | File | Plain numstat | `-w --ignore-cr-at-eol` | List hash | Head hash |
  |---|---|---|---|---|
  | `scan.xsd` (service_scan_2010_04_14) | 7481/7481 | none | `c4f2bf666e2a` | equal |
  | `authentication.wsdl` (service_authentication_2013_03_01) | 268/268 | none | `f1da9b096d73` | equal |
  | `securitydomain.xsd` (domain_security_2013_03_01) | 926/926 | none | `e5eb037cbcb7` | equal |
  | `deviceinfo.xsd` | 167/167 | none | `89d13553f8ac` | equal |
  | `uiconfiguration.xsd` | 1762/1762 | none | `7e4e14a34d5f` | equal |
  | `common.xsd` | 1243/1243 | none | `3c410c2a157d` | equal |

- Example (scan.xsd line 1): `-<?xml version="1.0" encoding="utf-8"?>^M` / `+<?xml version="1.0" encoding="utf-8"?>`.
  - Byte sizes are 310723 at BASE and 303242 at head. The difference, 7481, equals the line count (7481 at both).
  - The first 32 bytes are identical: no BOM is added or removed.
- All 35 files, by a bash loop (`git show <rev>:<path>`):
  - `git show HEAD:<p> | shasum -a 256` equals its list line in **35 of 35**.
  - BASE with `tr -d '\r'` is cmp-equal to head in **35 of 35**.
  - CRs total 27449 at BASE and 0 at head.
  - BOM (`efbbbf`) files: 7 at BASE and 7 at head.
- `inputs.sha256` at head:
  - sha256 `2a4d97ff84bf011a5d8b2a3d6069eb62ae8f287c94b60731859f623e97f81359`, which is Rule 2's required value.
  - 35 lines, 0 CR, final byte `0a`.
  - Paths in the same order as BASE (`cmp` of the path columns is equal).
  - Old 12-character hash prefixes at head: 0 files (`git grep -c -F -f`). Control at BASE: 35 in `inputs.sha256`.
- The kit says this is the intended re-pin: the kit header reads "bytes differ only CR LF -> LF", and the MEASURED block and Rule 2 say the same.

**(2) Provenance: yes.**
- The zip `/Volumes/DEV-Working/Datasec/WIP/OXpd1.9/hp-ext-XX-oxpd-1.9.0.x07.zip` has sha256 `03a2e397...5b95`, matching the kit.
- `unzip -p` of `OXPdLib/Java/lib/OXPdLib-1.9.0.jar` gives `c900d787...2966`, matching the kit, and equal to the seat's `scratch/jar19/OXPdLib-1.9.0.jar`.
- A python `zipfile` read of the jar inside the zip, independent of the seat's extract:
  - The `META-INF/wsdls/<p>` entry equals head's blob for **35 of 35**.
  - The manifest `SHA-256-Digest` equals sha256(head blob) for **35 of 35**.
  - The seat's extract under `scratch/jar19/x` is also cmp-equal to head for 35 of 35.
- Folder completeness, needed for CR:19-21's "every file of the jar's authenticationagent / scan folder, the accessories callback files": all present.
  - The 1.9 jar's authenticationagent folder holds 3 files and its scan folder 5. Every one is in the list.
  - The accessories folder's two callback files are in the list.
- README provenance (CR:8-14) states the jar, its sha256, and the manifest-digest identity, all true. It makes no signature claim.
- STATUS :50-52 records the signature as NOT checked by the seat. Its limits ("timestamp and revocation not checked") come from the stamp. See F1 for the purpose-flag nuance.

**(3) Dependence on the old bytes: none.**
- `git grep` at head over `src tests build .github` for `contracts/oxpd1`, `"oxpd1", "hp"` and `inputs.sha256`:
  - `src/` hits are doc comments only: Oxpd1Context.cs:10, Oxpd1Read.cs:5 and :68, Oxpd1Scan.cs:10, Oxpd1Session.cs:10, Oxpd1Writer.cs:12, Oxpd1Command.cs:1043.
  - Test readers locate files by name and parse them as XML: AccessoriesCallbackTests.cs:417, AuthenticationAgentTests.cs:588, SignInFakes.cs:300, StubDevice.cs:32/160.
  - The one byte-level reader is ContractTests.cs:17/:43/:66, which hashes against the list and is updated with it.
  - `build/repo_rules.py:111` R5 is the oxpd2 list. `Contracts.Tests` `Repo.Contracts` is oxpd2 (TestSupport.cs:26).
  - The `\r` literals in CaStoreTests.cs:226, FrameAndCutTests.cs:84 and TopLevelButtonTests.cs:234 are in synthetic SOAP answers, not in contract reads.
- Hosted logs on this head, by GET with `--allow-escape-sequences`, run 48244453724; each job checked out `18b6350897ade05e6c1099289b907a2d0343ec6f`:
  - linux: `total: 5981` x2, `failed: 0`, `0 Warning(s)`, GUARD clean (48 files) and (46 files; edition oxpd1).
  - windows: `total: 5981` x2, `failed: 0`, `0 Warning(s)`, GUARD clean (49 files) and (47 files; edition oxpd1).
  - rules: `Ran 162 tests`, `UNIT-TEST FLOOR: ran 162, floor 162`, `RULES: clean (1174 files)`.
- Before, main run 48234066465 (checkout 898bfb32): linux `total: 5981` x2, `failed: 0`; rules `RULES: clean (1174 files)`.
- **5981 -> 5981 and 1174 -> 1174 confirmed.**

**(4) README version words, every version number at head (`git show` plus grep):**
- **CR**
  - :8 `OXPdLib-1.9.0.jar`, "SDK 1.9.0": true (jar sha above).
  - :9 "unchanged from 1.8.4.1 apart from line endings": true (35/35 CR-stripped equal).
  - :11 "1.8.4.1 package (jar SHA-256 f2bb325f...)": true as relayed. B2916 section 2 measured the Source_Documents 1.8.4.1 jar raw-equal to BASE 35/35. I did not re-hash that jar.
  - :41 "Minor Revision 1.1" is HP's quote, unchanged.
- **AR**
  - :216 "SDK 1.9.0 ... unchanged from 1.8.4.1 apart from line endings": true.
  - :222 "SDK 1.9.0": true.
  - :268 "taken from the SDK 1.9.0 jar's `META-INF/wsdls/` by fingerprint": true.
  - Other numbers (SOAP 1.2, WS-Addressing 1.0, HTTP/1.1, "MinorRevision 1.1" :208) are protocol or HP-quote versions, unchanged and not SDK claims.
- **LR**
  - :316 and :325 "SDK 1.9.0": true.
  - :51, :243, :247 are protocol versions only.
- Counts: `SDK 1.8.4.1` is 0/0/0. `apart from line endings` is 1/1/1. `1.8.4.1` is 2/1/1, as Rule 5 requires.
- The AR and LR replacement texts appear exactly once each. Max columns are 197 and 200: no re-wrap, as the kit requires.
- No stale "1.8" claim remains in the three READMEs.

**(5) Scope and hygiene.**
- `git diff --name-status --no-renames main HEAD` gives exactly 39 `M` lines. They equal `gate/owned_x401.txt` (diff empty) and the derived list: 35 list paths, the list itself, CR, AR, LR. Nothing is changed outside the OWNED list.
- The clone's `status --porcelain` shows 0 lines.
- Added lines in the README and list diff (47): non-ASCII 0 (`LC_ALL=C grep -c '[^ -~]'`; control: common.xsd's BOM line gives 1). Secret shapes 0.
- B-number, seat id, Tuesday or Wednesday, and personal names in the added lines and commit message: 0, apart from the standard `Co-Authored-By: Claude Opus 5.5` trailer. Main's last 5 commits carry the same trailer twice. Control on a planted line: the regex fired.
- Author and committer are the repository's configured identity.

**(6) `.gitattributes`.**
- `contracts/oxpd1/.gitattributes` holds `* -text\n` (od), unchanged.
- `git check-attr -a` on scan.xsd and inputs.sha256 gives `text: unset`. There is no root `.gitattributes`. The other attribute files are `contracts/oxpd2` and `Adapters.Oxpd2/Generated`.
- With `text` unset, git applies no eol conversion on any machine, whatever `core.autocrlf` is. The LF bytes are stored and checked out as committed.
- The hosted windows job ran green on them, including ContractTests hashing the checked-out bytes.

## NOT TESTED
- CodeQL on this head (F4).
- Timestamp countersignature and revocation of the jar signature.
- The 1.8.4.1 jar hash `f2bb325f...` in CR:12. That is relayed from B2916, not re-hashed by me.
- Any local build or test, which the commission forbids.
- The seat's `logs/` beyond the listing. I took totals from the hosted logs instead.

## HOW
- Clone: `git -C <clone> --no-optional-locks` show, diff (`--numstat`, `-w`, `--ignore-cr-at-eol`, `--name-status --no-renames`), grep, ls-tree, check-attr, status, log.
- Bash loops with `shasum -a 256`, `tr -d '\r'`, `cmp`, `xxd`.
- Python `zipfile` (jar read from the zip itself; manifest digest compare; Rule 3 verbatim substring check; README counts).
- `openssl cms -verify` with the default purpose, `codesign` and `any`.
- GitHub GETs: `compare` (ahead 1, behind 0, 39 files), `commits/main`, `matching-refs/heads/b2909a` (1 ref at head), open pulls (0), `actions/runs?head_sha`, `jobs`, `jobs/<id>/logs`, `check-runs`.

GATE B2925-X401: GO WITH FINDINGS
