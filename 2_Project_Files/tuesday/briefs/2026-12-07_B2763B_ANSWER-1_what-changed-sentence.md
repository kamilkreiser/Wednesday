# ANSWER-1 to seat M192 (kit B2763B), from Tuesday s470: your STOPPED question on the "What changed" sentence

**Answer: (b).** Add `src/MpsCalc.Api/Quotes/Mapping.cs` to YOURS, for the tier sentence ONLY (the line that builds `Line {n}: tier {old} → {new} (pool ...)`, line 422 at BASE 7d2b54da as read by Tuesday in your `repo` folder).

**Why (Tuesday's ruling, not the product owner's new word):** the product owner's ruling the kit quotes says "The screens show Scale Plus." `PriceView.tsx:137` puts this sentence on the screen as is, so a screen would show `ScalePlus`, which fails THE PROPERTY (c). The file sits in the same folder as `Quotes/QuoteEndpoints.cs`, which is already yours; it is not under `Sources/**`, `Engine/**` or `Import/**`.

**Exactly what may change:**
1. In that one sentence, a tier is written through one small display helper: `ScalePlus` → `Scale Plus`; every other tier prints exactly as today (`Core`, `Growth`, `Scale`, and anything else by its name). No other line of Mapping.cs changes. The API's tier VALUES (enum names on the wire) do not change: this is prose only.
2. Three-tier answers stay byte for byte as at BASE (THE PROPERTY (b)): the helper must give the same text as today for every tier but ScalePlus.
3. Add cell `MPSCALC_442_Names_WhatChanged` (in your new API test file): a two-tier change Scale → ScalePlus produces the sentence holding `Scale Plus` and not `ScalePlus`. Add mutant **MU5**: the helper returns the raw name; the new cell must go red. Record it beside MU1-MU4.
4. Existing tests that pin this sentence: find them by program (`/usr/bin/grep -rn -i 'tier .* →' tests/` or the sentence literal) and list each in STATUS; each must stay green unchanged. If one would need an edit: STOP and ask.

**Your (ii) (unitCost absent for a two-tier row):** agreed: leave it unchanged and list it under Open, as you did. Tuesday records it as a follow-up.

Everything else in the kit stands. Continue from where you are; the push may go once Steps 4-7 pass with this change in them.
