STARTABLE: yes — MPSCALC-439 is open and unbuilt at MPS main 604358bc (0 PRs, 0 branches, 0 Briefs that built it); kit M190 is ready to stamp; the merge is held for the tier names (Q-2), and nothing deploys

# B2620E drafter report: lane E, seat M190, MPS MPSCALC-439 (sweep B2619 line 208, ML2)

Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-05_B2620E_SEAT-M190_mps-439-two-tier-engine-and-importer.md`. It is **45577 bytes**, 150 lines, 0 non-ASCII bytes (control: an em dash planted in a copy counts 3 bytes), and holds 7 four-underscore runs (6 Stamp slots and READ-WHOLE). Sidecar `.measured` (8365 bytes): stamp_check found 66 claims and 66 measured, rc 0. **Reading total:** the kit plus the project CLAUDE.md is 53.7 KB (45.6 + 8.1). With the 13 owned files at base (289.1 KB, read as needed) it is about 343 KB. Scratch: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s401/d2620e/` holds the tarball of 604358bc, `MPSCALC-439.json`, `tier_src.txt`, `disjoint2620e.py`, `disjoint.txt`, `claims.txt` and `stamp_check.txt`.
**Project folder:** `/Volumes/Datasec_DEV/!CODING/Datasec/Datasec MPS Commercial Calculator` holds the project: its CLAUDE.md (8103 bytes, read whole), `.git`, and `2_Project_Files/.git`, whose origin is `datasecau/MPS-Commercial-Calculator`. The sibling `Datasec%20MPS%20Commercial%20Calculator` holds only an empty `.tools/`, with no CLAUDE.md and no .git. Neither folder was written.
**Model kit:** the newest MPS build kit is `2026-12-04_B2581F_SEAT-M189_...` (by `ls -t | grep -i mps`). Its dotnet toolchain, HEAVY and Step lines come from `2026-12-04_B2575_SEAT-M188_...`, because M189 was a web-only lane.

## BLUF
- **BASE is MPS main `604358bcadfd24e2c464ed835c6375a0afe9eb95`.** My GETs printed it twice, at 08:03:14 and 08:11:45, matching the sweep. There are 0 open PRs.
- **The card is ruled.** `decision_queue.sh show datasec-mps-scale-plus-pool-1202` (read verbs only) prints choice `a` at 2026-12-02T15:45:25: "Per tier pool (as tiers count today)". Its default reads "the engine change is built and comes back to you before the new book goes live".
- **The tier names are still open.** C-205 (`CLARIFICATIONS.md:3793`) says the ruling does NOT settle the names, citing C-198. B2604C (line 191) read the card title as answering them. The kit builds with `Scale`/`ScalePlus`, pushes a branch, and holds the merge for a names card. The seat writes `names.txt` for that card.
- **Scope: engine and importer only (Q-1).** Engine `Tier` flows into API DTOs and openapi `appliedTier` (`openapi.json:1165`, `:1214`), and the Api tests validate every response against the contract. A three-tier source never emits a new value, so the API and contract half can be a follow-up, the way C-198 split the contract halves 434-438. The kit's property (e) forbids any API, contract or web change. HOLD 72 stops the seat if compiling needs one.
- **Risks the kit closes:**
  - Every `PriceFor` and `CostFor` has a `_ =>` arm (`Records.cs:43`, `:62`; `PurchaseCatalogue.cs:87`), so a new enum member would silently price at Scale. The kit requires explicit arms, and mutant MU2 tests it.
  - The header `Scale Plus 40+` also matches the base Scale rule (`SynnexBook.cs:109`); cell I2 and mutant MU4 cover it.
  - The input hash serializes `SourceVersion` (`InputHash.cs:22`), and 7 pinned 64-hex hashes exist across 6 test files. The model is omitted from JSON when it is three-tier; MU5 is the control.
  - The `SYNNEX-TIERS` lineage note (`PriceBookImporter.cs:138`) is stored in every document, so its three-tier text must stay byte-identical.
- **Lane size L, dotnet only, on 2 heavy slots.** There is no web work, no listener and no port. A branch push starts no CI (`ci.yml:10-14`), and a merge deploys nothing (`ci.yml:1-3`: no deploy job, deploying is a laptop runbook step).
- **Disjointness:** `disjoint2620e.py` printed `pairs 315 overlapping 0`. Controls: the planted engine glob overlaps 7 (True), and the same path in another repo overlaps 0 (True). That covers lanes A, B, C, D, F and G, X260 (the whole OXPd repo glob), the OXPd records files and the live MPS root-records kit R410 (which names "NOT MPSCALC-439").

## Defaults (each a Q-n in the kit, with my recommendation)
- **Q-1 scope.** Default: engine, importer and docs only; the API and contract half becomes a follow-up ticket. Recommend the default: it halves the lane, and no two-tier book can reach a store until the separate import ticket.
- **Q-2 names and merge.** Default: build `Scale`/`ScalePlus` and hold the merge until a names card is answered. Recommend the default, because C-205 explicitly leaves the names open.
- **Q-3 Standalone under two tiers.** Default: Scale, the lowest tier, as Core is today; it goes on the names card for his eye. Recommend the default.
- **Q-4 an override naming a tier the source lacks.** Default: a Blocking issue that fails closed, and no ScalePlus override value (that belongs to MPSCALC-258). Recommend the default.
- **Q-5 where the model lives.** Default: a `SourceVersion` member omitted from JSON when it is three-tier, with engine version strings unchanged. Recommend the default: it is the only form that keeps the ticket's "hashes as before".
- **Q-6 unmeasured headers.** The Q1 27 model-sheet tier headers and the A3 one-tier block (`Core / Platinum` alone, ANALYSIS.md:89) are UNMEASURED. Default: synthetic headers only; an unknown header is refused and A3 stays outside. Recommend the alternative if it is cheap: Tuesday's analyst prints the header ROW TEXTS only, with no values, into S4 before the stamp. Otherwise the importer's model-sheet rule is a guess that the import ticket must re-check.
- **Q-7 level.** Default: Opus with builder C3 (`model-routing.md:93`, a money design surface) and gate G1 (`:108`). Recommend the default. The alternative is C2/G2, as M188 used.
- **Q-8 care packs and colour panels.** Default: they read the two-tier cells under a two-tier book, and the zero care-pack guard is not built here. Recommend the default.
- **Seat id M190:** 0 SEAT-M19x files in the briefs folder, 0 hits in NEXT-PICKUP; M189 is the highest. **Branch `b2620e/m190-mps-439-two-tier-engine-importer`:** `matching-refs/heads/b2620` printed 0 (control `b2581`: 1).

## Could not measure
- Base dotnet test counts: no dotnet was run (the seat's Step 2 records them).
- Whether the cells compile against the seat's chosen member names, and the mutants' compile: the drafter compiled nothing (a mutant compile error is a STOP question).
- The Q1 27 book's model-sheet headers, and whether its Price List A4 header normalises to exactly `Scale Plus 40+`. Both are RELAYED from B2453, never read, because the book is confidential and off-limits.
- Whether hosted CI would see anything new: a branch push runs nothing, and the PR's run is UNMEASURED until Tuesday opens it.

## Ledger rows applied (2026-12-04 and 2026-12-05; row headlines read, the four kit rows opened)
- s373 X234 and X230 (a landed cell pinning a list, w=3): I took a census of tests that pin `Tier` or `TierOverride` lists. It found 0 (control `GetNames<ItemClass>`: 1). The 7 pinned hashes are named as (d) controls.
- s373 X227 (prior-work counts go stale): the Briefs census is in Step 1, re-run over the folder as it stands then.
- s385 R402 (a slot filled after drafting and never scanned): S4 header texts, if Tuesday fills them, go through the seat's non-ASCII check. The kit names no merge sha.
- s382 X241 (sibling ANSWER files): none exist for B2620 yet (`ls briefs | grep B2620` printed only the commission). Tuesday should re-list at the stamp.

LAST READ: Sat  5 Dec 2026 08:16:03 AEDT
