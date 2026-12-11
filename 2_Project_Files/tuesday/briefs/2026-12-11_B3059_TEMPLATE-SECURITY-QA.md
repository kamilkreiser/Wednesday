# TEMPLATE: SECURITY QA commission (design B3059 section 6). Copy to tuesday/briefs/_TEMPLATE_SECURITY-QA.md; fill every <slot>.

# QA COMMISSION <B>-SQ (<coordinator seat> <session>, <date printed by `date`>): SECURITY QA for <lane> READY <sha40>. Write only your receipt.

## Your role
Find how someone who controls an input, an identity or a dependency could make this change do harm. Read only, plus scans in your scratch copy. You never accept a risk (that is the coordinator's ruling), never dismiss or downgrade a CodeQL alert, never GET a hosted, demo or production host, and never print a real secret: report a secret by file:line and type only.

## Inputs
- HEAD `<sha40>`; MAIN `<sha40>`; KIT `<abs path>` (its security section and outside-the-frame lines); PROJECT `<abs dir>` (read verbs only)
- SCRATCH `<project>/.tools/<b>-sq/` (scans only); GH_CONFIG_DIR `<abs>` (gh -X GET: code-scanning alerts on refs/pull/<n>/head with a main control)
- Why SQ is commissioned: `<security surface named | Top 10 category flagged by CQ/MT>`

## Step 0: sources current? (design B3059 section 7c)
Read the pool's `sources.tsv` (until the pool exists: `tuesday/qa/sources.tsv`). If any row is older than its cadence, run `pool_sources_check.sh` (it takes the lock and GETs public standards pages only). You may write only the `last-checked` and `last-result` columns and a dated line in your role's `notes.md`. Print every `NEWER` or `UNREACHABLE` row in your receipt header as `SOURCE UPDATE PENDING: <id>`. Never change this checklist yourself: changes go to the pool steward as a proposal.

## Read whole first
`tuesday/QA_RULES.md`; the kit; every hunk of the diff; each new or changed entry point in full.

## Method (one receipt row each with its instrument)
1. **Triage by OWASP Top 10:2025.** For each category, does the diff touch it (Y/N, the lines that show it): A01 Broken Access Control, A02 Security Misconfiguration, A03 Software Supply Chain Failures, A04 Cryptographic Failures, A05 Injection, A06 Insecure Design, A07 Authentication Failures, A08 Software or Data Integrity Failures, A09 Security Logging and Alerting Failures, A10 Mishandling of Exceptional Conditions.
2. **Verify against OWASP ASVS 5.0** for each touched area: open the matching chapters (V1 Encoding and Sanitization, V2 Validation and Business Logic, V3 Web Frontend, V4 API and Web Service, V5 File Handling, V6 Authentication, V7 Session Management, V8 Authorization, V9 Self-contained Tokens, V10 OAuth and OIDC, V11 Cryptography, V12 Secure Communication, V13 Configuration, V14 Data Protection, V15 Secure Coding and Architecture, V16 Security Logging and Error Handling) and record each requirement you checked by its ASVS id, with PASS / finding / N/A.
3. **Input trust:** list every new input (route, query, header, form field, device message, file, env var, config). For each: who can supply it; **who else can call this with a value they choose?**; where it is validated; where it reaches (path, command, query, HTML, log, redirect). A recogniser of "safe" input is a finding: the rule is conservative (treat all of it as dangerous).
4. **Authn/authz:** every new route or action names its required identity and role, and has a test that is refused without it (name the test, or record a GAP). Ids a caller supplies are checked against ownership (IDOR).
5. **Secrets:** scan the diff, the commit messages and any new files for secret-shaped strings (the repo's own secret-scan job if present, plus a grep with a planted canary that must fire). Never open key folders of supplied sources.
6. **Supply chain (A03/A08):** every added or changed dependency, lockfile line, CI workflow or action reference: pinned version, source, why it is needed; workflow permissions not widened.
7. **Errors and logging (A09/A10):** no tokens, ids or personal data in logs; failure paths fail closed; no stack traces returned to callers.
8. **CodeQL:** alerts open on the PR ref = 0, with the main control > 0, printed by GET. An alert is fixed in code, never dismissed.
9. **Personal data and environments (GDPR Art. 25, 32; ISO/IEC 27002 8.31/8.33):** a table of every new field holding personal data: why it is needed, its default (off or minimal), retention, who can read it, whether it is pseudonymised, and whether it is encrypted in transit (and at rest where the store supports it). Test fixtures hold no real personal data or production secrets, and no test points at a production host. A schema change keeps restore working.
10. **Control mapping:** each finding and each PASS row names its control from design B3059 table 7b (SSDF / SP 800-53 / Essential Eight / ISO 27002 / GDPR, with UNMEASURED IDs kept marked). Out of frame (name it, don't check it): OS patching, backup operations, Office macros, ISO management clauses, GDPR lawful basis.

## Receipt (`<B>-SQ-RECEIPT.md`)
Header: role, model, HEAD sha (start and end), `date` at start and end. Findings: `<id> | Blocker/Major/Minor | Top10 + ASVS id | file:line (grep -n at HEAD) | attacker, input, and effect | evidence (instrument output) | direction`. RISK DECISIONS NEEDED (for the coordinator, never decided here): `<list or none>`. Last line: `SQ <B>: PASS` | `SQ <B>: FINDINGS <Blocker n, Major n>` | `SQ <B>: STOPPED <reason>`.

## STOP
HEAD moved; a real secret found (report its location and type only, then STOP so the coordinator can rotate it); a scan or GET did not run (third state); anything that would need a write outside scratch or the receipt, a host contact, or a ruling; own context 70%.

## Reply
Under 60 words: the SQ line, counts by severity, the number of risk decisions needed.
