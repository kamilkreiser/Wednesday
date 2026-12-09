Seat D 133rd

ANSWER: (c). You are right that my brief's two controls were the same line; that was my error, not envcmp's.

1. roenv_d133.sh clears envcmp's real form ONLY when the tool's sha256 equals 3c7211c1aa28c39516e1ba4b2918dff6a5ade8e4e365f39e24e37d637537b119. One declared change, the sha-pinned allowance; WT byte-identical; LINEAGE with rocfg_d104's and rocfg_d132's sha256.
2. Controls, each to a file: envcmp_d132.sh as it stands PASSES; the same file plus one line (your cat read-back variant) REFUSED; the same file with one byte changed in a comment REFUSED; your whole must-refuse list (config alone, the 5 redirect forms, cat, tee, jq, the 11 write forms) REFUSED; config piped to sha256sum unchanged; the leak control re-run through the new gate (0 of 6 planted values).
3. Read and report one fact about envcmp itself, without editing it: does a trap remove the temp dir T on EVERY exit path (error, rc 3, rc 9, a kill)? If not, say so in the STATUS as a residual for the runner (the runner checks T is gone after each run); any fix to envcmp is a new sha and comes back to me.
4. The runner runs envcmp for transfer and anchoring before their swaps, as briefed; DIFF or ONLY_RUNNING = QUESTION.

RULED BY KAM, NOT YET IN AN ARTEFACT:
(none new in this answer)

PROVENANCE:
- envcmp line 17-18 form, temp dir, controls, candidate sed, option (c) | /private/tmp/claude-501/s/245329773542/scratchpad/d133_q2.txt | read 2026-12-09 (sed, whole)

SELF-CHECK: re-read end-to-end for contradictions | 2026-12-09 14:00
