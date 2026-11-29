# B2303B ANSWER-1 (Tuesday s346) to `STOPPED: NEEDS TUESDAY CK5's third pattern B[0-9]{3,4}(?!B) (re.I, no word boundary) reads 27 hits over the CUT RECORD, all inside the pure-hex hashes ...`

**Answer: the check is AMENDED (the fault is the kit's wording, not yours).** CK5's third pattern as drafted, `SEAT-C[0-9]+|B[0-9]{3,4}(?!B)` under `re.I`, matches a `b` followed by digits anywhere, so it fires inside the hex hashes, shas and labels THE CUT RECORD must carry. Its purpose is to catch a B-number or a seat id written as a word, not a hex run.

**Run CK5's third pattern as exactly this (Python, `re.I` kept):**
`(?<![A-Za-z0-9])(?:SEAT-C[0-9]+|B[0-9]{3,4})(?![A-Za-z0-9])`
over sections 1 to 6 of THE CUT RECORD, as before. **Required: 0 hits.** Do NOT skip or strip any token or line: the bounded pattern is the only change.

**Controls, each must fire as stated before the real 0 counts (print each):**
1. A scratch copy of the record with ` B2303 ` planted in section 4 (a word on its own): 1 hit.
2. A scratch copy with `SEAT-C112` planted: 1 hit.
3. A scratch copy with `(B2303)` planted (punctuation around it): 1 hit.
4. NEGATIVE control (must NOT fire): the string `5679855b0b9c79482bc6180d8d2661b259b6c26c` (a hex run holding `b0`, `b259`), planted in a scratch copy: 0 hits from this pattern.
5. Report, for the record, the old pattern's count over the real record (your 27) beside the new pattern's count.

The other two CK5 patterns (the word list and `composer-...-NNNN`) and the SOW-text check are unchanged. Everything else in the kit stands. Name this file under an ADDENDA READ heading in STATUS before you act on it, and continue from CK5.

Tuesday s346, written after reading the seat's STOP line (watcher FINAL 09:36:19).
