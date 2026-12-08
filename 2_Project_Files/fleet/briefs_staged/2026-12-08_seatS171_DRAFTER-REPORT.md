# Drafter report, Seat S 171st brief (KS-843 grace log count)

Card: secuura-ks843-erasure-flip-trigger-1105 reads status ruled, choice a, ruled_ts 2026-11-05T16:10:04+11:00 (quoted verbatim in the draft). The card has no detail text beyond the option title.

READ (code, shared checkout Dev folder, develop ref 0e6479d7b6c0; Dev dir dated 10 Nov, may be stale):
- scopes.ts line 169: logger.warn "[KS-843] erasure allowed by ROLE without the required scope - grace is ON"; logged by api-gateway only when scope missing AND role is connector AND flag not exactly "true" (read per request). Scoped caller: no line. No scope/no role: 403, no line.
- proxy.ts lines 834 (POST/GET /api/gdpr/erasures) and 887 (/api/platform/organizations/erase-connector): both log the same text; the route field separates them.
- logger.ts 22-34: Console always; in production also logs/combined.log, error.log, 10 MB x 5 files (inside container, [H]). No log driver or logging key found in the two compose files (one grep).
- audit.ts line 313: audit_logs INSERT for every mutating /api call, refused ones too. Best positive control that survives container recreate. Does NOT record scopes [H]; exact action string not read.
- Runner rodb_s170.sh: WT regex refuses redirects, docker run/rm/cp/compose etc, INTO, SET, COPY, COMMENT, CREATE. docker logs/inspect should pass [H].
- S 170th HANDOVER: zsh empty-equals-empty hash loop fault, quoted in the draft; tool list as named.

COULD NOT FIND / NOT READ: Wednesday's tracking issue (quoted by you), 2026-10-12 read, Kintsugi container names, deriveAction output strings, Platform S key code. kint_counts_s170.sh only sized, not read. Not a git command: HEAD read as files at 2_Project_Files/.git (the repo root is 2_Project_Files, not Dev).

CONTRADICTIONS/CAVEATS vs your background: (1) the grace line also fires for the erase-connector org-erasure door (line 887), not only GDPR erasures; (2) the log cannot count scoped calls, so zero un-scoped alone never proves S uses scoped keys: the draft uses audit_logs as control; (3) "7 and 8 December k49" not verified by me.

Draft: 10993 bytes; no at-sign, no web address; provenance paths all exist.

WEDNESDAY MUST CHECK: byte count under 11,000; whether to confirm demo-pk wording acceptable (STOP only); the SELFCHECKSTAMP placeholder; that the stale-checkout caveat is fine; that both erasure doors should be counted.
