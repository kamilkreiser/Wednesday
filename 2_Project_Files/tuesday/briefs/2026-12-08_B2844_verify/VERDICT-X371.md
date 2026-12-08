# VERDICT B2844 on X371 (G2 docs), measured 2026-12-08 23:47 to 23:49

HEAD d82bb0082aab288864de9f8538dda6bd80732803. Main re-read at 23:47:35 by GET: still 36cfa7e3cb2cbde91e35959dae5dc8c9e288d62f. Compare: ahead 1, behind 0, two files modified: Onboarding README +1 -1, Server README +44 -23. STATUS last line is `READY B2836A-X371: d82bb008...` (as commissioned). Output folder was absent (created).

## FOUND
1. Minor, `src/Datasec.Suite.Server/README.md` (new line ~697, the 310 sentence): the commission said re-flowed to the paragraph's width; the replaced text is one very long unwrapped line. Cosmetic, instrument: the diff.
2. Minor, same file ~line 275: after the 503/500 insertion the line "nothing started. At most 6 starts per device in 60" is left short, not re-flowed. Cosmetic.
3. Minor, SR scan-options bullet: "no query or one `group` and a `page`" reads as if `page` alone is allowed. Code: ShowAsync (`Panel/ScanOptionRoutes.cs:54`) gives 400 for a query that holds `page` without a valid `group` (ReadGroup(null) is null, `ScanOptionsPage.cs:109`). The sentence is right if "one group and a page" is read as group required; ambiguous.
4. Note (DERIVED, not Major): the `500` for a non-store-type failure rests on there being no catch around `ProvesDevice` (`Panel/PanelRoutes.cs:97-104`, only StoreFailed is mapped) so the exception goes to the host default. Not run.
5. Note (RELAYED): "the device table's names do by convention" hold a serial; no code states it. Marked by the kit as relayed.

## Q1 Docs only
Yes. Exactly two files, both M, no code, no BACKLOG edit in this commit.

## Q2 Sentence by sentence (code opened at d82bb008)
- SR 468 (408 and 416 not confirmed after retries, before "another 4xx"): `Panel/ScanRoutes.cs:164-165,176` (RequestTimeout or RequestedRangeNotSatisfiable, Kind HttpStatus, to NotConfirmed; line 177 other 4xx Refused). DOES.
- SR 271 "store cannot be read (its own failure to read or decrypt) ... 503 TryLater, nothing started, never falls back": `Oxpd1/SecretStorePanelKeyStore.cs:69-72` wraps SecretStoreException; `PanelSignIn.cs:298-300` StoreFailed; `PanelRoutes.cs:102-104` 503 TryLater, no start. DOES. Record of other length: `SecretStorePanelKeyStore.cs:80-83` same path. DOES.
- SR 271 "any other type (store disposed at shutdown) is 500, nothing started, no fall back": `PanelSignIn.cs:296-301` only PanelKeyStoreException caught; nothing started before the throw. DOES by derivation (finding 4).
- SR 719 "never printed or logged, never stored by the host (device holds it)": `Oxpd1EnrolPanelKeyVerb.cs:160-166` prints outcome words only; `:196-199` client opened with no record file; SecretStorePanelKeyRecords stores hashes only (comment ~:204-209). DOES.
- SR 724 empty UUID: `Oxpd1EnrolPanelKeyVerb.cs:79`. White-space-only title: `:85` (IsNullOrWhiteSpace). DOES. (Order of listed refusals matches code order.)
- SR 710 and OR K4 hand-placed sentence: `PanelSignIn.cs:304-313` with a record the table hash is not read (`:315` only when slots null); K4 plan (new key replaces any old record, rotation's current slot is the record's 32 bytes else configured hash) from README K4 and verb comment; so a non-rotation enrolment on a new id replaces the record and the old button's key proves nothing. DOES. "re-enrol a working button with a rotation over its own id": rotation over a listed button keeps the current slot (verb `:~150`, K4). DOES. Nuance: a dry run writes nothing; sentence says "once a record exists", precedes "Without --execute nothing is stored". Acceptable.
- SR 416 bullet, each clause vs `Panel/ScanOptionRoutes.cs` and `CommonPaths.cs:51-78`:
  - paths, three apps, GET scan-options, GET and POST scan-option, POST scan-options/reset: `ScanOptionRoutes.cs:34-37`, `CommonPaths.cs:51-78`. DOES.
  - 403 plain HTTP; 403 SignInAgain; 403 NotAllowed app off, in that order: `:235-253`. DOES.
  - 400 General for a query not taken, any query on a POST: `:54,82,212-215`. DOES.
  - POST reads form, 413 no body, form key 403 NotAllowed: `:218-229`. DOES.
  - draft by session's own id, 404 NotFound without one: `:143-147`. DOES.
  - one profile read and one defaults read until a pair succeeds; failed read or no row 503 TryLater, no page: `:149-158` and doc `:20-21` (read count taken from the doc comment, not from `PanelJobDraft.ReadAsync`: PARTIAL, not opened).
  - GET scan-option takes one `setting` and a `page`; draws values, one POST form each: `:82-94` and doc `:12-13` (one-form-each is the page's, not opened).
  - POST of setting and value changes it; reset puts starting values back; each POST 303 to the options: `:110-117,133-134,259-264`. DOES.
  - setting with no row, value not listed (draft unchanged), group or page unbuildable: 400 General: `:110-115,179-183`. DOES (draft unchanged rests on TryChange, not opened).
  - "No posted value is written into a link; nothing logged; nothing sent but the two reads": `ScanOptionRoutes.cs:22-23` doc only; no log or send call in the file body. DOES for this file.
- SR 680/684 (310 sentence "secret-put prints the name it stored"): README 700-701 states `secret-put: stored <name>`; the verb source for secret-put not opened (only `SecretPutEntraTests.cs` and a README line located). Name-printing is README-attested only: NOT TESTED against code.

## Q3 BACKLOG asks
Read via the kit's WHY lines (BACKLOG.md itself not opened whole). 404, 408 (README side), 412 (SR and OR), 414, 416 (one bullet, no routes-table row per Q2 (a)), 310 verb sentence: each obtained by one edit matching kit rules 1-6, nothing more found. 

## Q4 Lost meaning in the 23 removed lines
Checked removal by removal: old "503 ... record of any other length" kept; the 414 "never printed, logged or stored" narrowed to "never stored by the host" with a reason (intended); the old 724 refusals all kept with additions; the 680 sentence kept with the exception. Nothing lost.

## Q5 Secrets, addresses, B-numbers, names, non-ASCII
Whole diff read: none. Non-ASCII grep on the diff: 0 lines.

## Q6 Hosted proof
Run 48060956630 (`ci`) on d82bb008: success. Check runs: secret-scan success, rules success, linux success, windows success.
Totals (5858, rules 1169) NOT TESTED: job log GET returned a 99-byte refusal for all four jobs.

## NOT TESTED
Totals from logs; `PanelJobDraft.ReadAsync` read counts and `TryChange` unchanged-draft claim; the page's one-form-per-value; secret-put's printed name in code; 500 behaviour at runtime; BACKLOG.md read whole; STATUS body beyond its last line; gitleaks, words.py, rules count (seat's claims, not re-run).

## HOW
GET only with the project's GH_CONFIG_DIR: branches/main, compare (json and diff), check-runs, actions runs and job logs, contents at HEAD. No build, no test, no clone verb, nothing written but this file.

GATE B2844-X371: GO WITH FINDINGS
