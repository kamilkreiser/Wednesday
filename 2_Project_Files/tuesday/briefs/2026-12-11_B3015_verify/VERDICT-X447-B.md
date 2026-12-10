# VERDICT X447 reader B (B3015B, adversarial), 2026-12-11 00:33:33

Subject: datasecau/OXPd_2 bce7adc347724d01ca58c9220738450101d2add4 on main 70711e0b. Read by git show/archive into scratchpad /private/tmp/claude-501/s/183735985223/scratchpad/b3015b (clone untouched). Full suite there: Ran 164, OK.

## 1. Frame reader attacks (probe.py / probe2.py in scratchpad, run)
- Bounds: size 65535 not found, 65536 found, 262144 found, 262145 not found. MIN/MAX inclusive as the text says.
- start+6 / start+5: heads at the last 2, 5 and 6 bytes of a file raise nothing (start+6<=len guards data[start+5]). A frame ending exactly at EOF is found; one byte short is not (end<=len).
- 30 83 inside 30 82: impossible as a certificate (a 30 82 frame holds at most 65535 bytes < MIN). 30 82 cert nested inside a 30 83 cert: both found. A 30 83 cert overlapping another frame: found (every head is tried, start+1).
- Paths: a listed 70000-byte 30 83 cert is G2 as raw bytes, JSON x5c, wrapped base64, PEM, PEM in UTF-16LE at even and odd offset, PEM UTF-16BE, bare base64 in UTF-16LE, and a deflated ZIP member. All go through embedded_der_fingerprints (release_guard.py judge_pem 278, judge_bare_base64 293, judge 317), so 30 83 reaches them exactly as 30 82 does.

## 2. Cost (this Mac, one measure each)
- Dense 30 82 FF FF, 256 KiB of heads: 1.39 s (Limits: "about 1 s").
- Dense 30 83 04 00 00 (max, 30 next = next head), 256 KiB of heads: 4.18 s (Limits: "about 3 s"); same text as base64: 4.28 s.
- Dense 30 83 01 00 00 (min): 1.09 s.
- Minor: the stated figures are low by about 40% on this machine; they are "about" and one Mac's, so not wrong in kind.
- Info: time is linear in file size and per head capped at 262144 bytes, as the Limits say; it is not capped per file. A ZIP member may be up to MAX_MEMBER_BYTES (1 GiB) and dense heads deflate about 1000:1, so a ~1 MB artefact can cost hours. Pre-existing at BASE for 30 82 (about a third of the cost); this change multiplies it by ~3. The input is the project's own build output and a CI timeout fails red, never passes. Candidate later backlog note, not this lane's.

## 3. Regression / false findings
- The 30 82 loop is byte-identical to BASE (diff shows only additions after it); 200 random+frame cases: BASE set subset of new set. No certificate found at BASE is missed.
- A new finding needs a SHA-256 equal to a deny-list row, and the loop runs only with a non-empty list (judge 315), so no new false finding on ordinary release files; only the cost above.

## 4. CI
- ci.yml:253 FLOOR=164 (diff 162 -> 164).
- check-runs on bce7adc3 by gh api GET: total 4, windows/rules/secret-scan/linux all completed success.
- logs/hosted3.out: rules "Ran 164", "UNIT-TEST FLOOR: ran 164, floor 164", RULES clean (1217 files); linux total 6256 skipped 4 GUARD clean (48 files); windows total 6256 skipped 21 GUARD clean (49 files); last line "HOSTED bce7adc3...: PASS". Matches the kit's S2 numbers.

Findings: Blocker 0, Major 0, Minor 1 (cost figures low), Info 2.

VERDICT B3015B: GO
