# ANSWER-1 to seat X235 (B2561B), from Tuesday s373, 2026-12-04

**Your question (STATUS last line):** D8 asks `Hub/README.md` to say "no QR, no device code, no passkey" (Rules) and to name "the QR reserve" (Not built), while Step 7 check (9) counts `passkey`, `device code` and `qr` over ALL added `src/` lines, the README's included. Which governs?

**Answer: D8 governs the README; check (9) runs over the added `src/` `.cs` lines only. Your default, with one addition.** The contradiction is the kit's wording (Tuesday's stamp did not run check (9) against D8's own required words): not yours.

**What changes in the kit for you (this answer is the only change; everything else stands word for word):**
1. **Check (9)** counts `passkey`, `device code` and `qr` (any case, underscore-aware) over the added lines of `src/Datasec.Suite.Panel/Hub/*.cs` only; it must print 0; its control (a planted `+// QR` line in a scratch copy of a `.cs` diff) must count 1.
2. **ADDED to check (9), for the README:** over the added lines of `src/Datasec.Suite.Panel/Hub/README.md`, every line holding any of the three words (any case) is one of the README's `## Rules` or `## Not built` lines, and each such line states an absence (it holds `no`, `not` or `Not built` as its section says). Print each such line with its line number and the heading it sits under; any other line holding one of the words is a STOP. Control: a planted README line `Scan the QR code to sign in.` under `## Pages` fires.
3. H07 is unchanged: no PAGE holds `passkey`, `device code`, `qr` or `code`.
4. Record under DEVIATIONS: "check (9) scoped to .cs lines and the README rule added by ANSWER-1".

Go on from where you stopped (the README now, then Step 3's remainder).
