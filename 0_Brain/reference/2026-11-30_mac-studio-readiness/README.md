---
date: 2026-11-30
type: reference
source: "Kam, 2026-11-30: prepare the local-AI work so we can start testing our environment quickly when the 256 GB Mac Studio arrives (early next year). This is the index that ties every piece together; it duplicates none of them."
status: live
---

# 256 GB Mac Studio — local-AI readiness index

**Goal (Kam):** when the 256 GB Studio lands (ordered 2026-10-26, expected early 2027), be able to **start testing our own environment quickly** — authorised white-hat / code-security work driven by local open-weight models, so the work is not gated by a hosted model's refusals. This file is the single place a future session (or the Mac-day session) starts; each section points at the real document.

## 0. Status at a glance (2026-11-30)
- **Hardware:** 256 GB Mac Studio ordered; the 96 GB M3 Ultra was sold 2026-10-26 toward it. Decision + rationale: [[../2026-11-11_studio-256-decision/research.md]]. Day-to-day until it lands, Wednesday/Secuura runs on the laptop; the fleet routing is unchanged.
- **Models:** shortlist chosen and the download to the NAS is RUNNING. Nothing is built or run yet.
- **ARTEX (the pen-test agent):** reviewed CLEAN, quarantined on the NAS, not built. One dependency review and an isolated-VM build remain.
- **Nothing on the Studio is set up** (it is not here): this is all staging + a plan.

## 1. The model set (authoritative: the card + the plan, not this list)
- **Which models and why:** [[../2026-11-30_256mac-security-models/shortlist.md]] (the full analysis: MiMo-V2.6-Flash, GLM-5.3-Flash, DeepSeek-V4.1-Flash, Foundation-Sec-8B; fit on 256 GB; abliterated vs official; the cyber-bench caveats).
- **The exact download set:** card `general-256-mac-models-download-set-to-nas-1130`, ruled **a** by Kam ("All of them: the three official, both abliterated builds, and Foundation-Sec"), and the machine-readable plan `../2026-11-30_256mac-security-models/download_plan.json`. Treat those two as the source of truth, not memory.
- **Download in progress to the NAS** (`/Volumes/DEV-Working/AI-Models/`), log `_download_2026-11-30.log`: at 2026-11-30 ~15:16 AEDT, pid 61108 alive ~7h20m, **62 files OK, 0 failures**. Fetched / fetching so far: `huihui-ai/Huihui-GLM-5.3-Flash-abliterated-GGUF` (156.8 GB), `mradermacher/MiMo-V2.6-Flash-RL-heretic-GGUF` (186.7 GB), `dealignai/DeepSeek-V4.1-Flash-UNCENSORED-FP8` (510.3 GB, on its last file). The official builds and Foundation-Sec are queued per the plan. **Card `...download-set...` is marked delivered only at the log's DONE line with fail=0** — not before.
- **"Flash 4.1" = DeepSeek V4.1-Flash** (shortlist §1, ~85% confidence): still worth a one-word confirm from Kam.

## 2. ARTEX — the pen-test agent that drives the local models
- **Guide:** [[../2026-11-30_artex/ARTEX-implementation-guide.md]] — what it is, how it pairs with the local models, fit, isolation, the security gate, and the readiness checklist.
- **Malware review: CLEAN** on `jiwoochris/artex-global` pinned `06b36d7219244c5e2b6467394f60eca160c785cf`. Report: [[../2026-11-30_artex/VERDICT_artex-global_2026-11-30.md]]. Clone quarantined at `/Volumes/DEV-Working/AI-Models/_quarantine/UNREVIEWED/artex-global`, built/ran nothing.
- **Gates before a first build (both in the guide §4a):** (1) review `Autumn-27/norma` (the Go agent-core dependency, not in the reviewed tree) separately, same read-only discipline; (2) build and run only in a network-segmented disposable VM, pointed only at our authorised targets, safety/intercept rules kept on, re-reviewed on any version bump. **Kam's adoption decision is pending** — the review being clean does not itself adopt it.

## 3. How it fits together on the day (the plan)
1. **Serve a local model** behind an OpenAI-compatible endpoint: `llama.cpp`'s `llama-server` (Metal) over the GGUF files, or MLX for the mlx-community builds. One big model at a time; 256 GB holds a large Q4/Q5 model with room for context (shortlist §5). Foundation-Sec-8B can sit beside it for triage.
2. **Point ARTEX at it:** `ARTEX_LLM_BASE_URL` = the local endpoint, `ARTEX_LLM_MODEL` = the served name, `max_tokens` ≤ 16,384 (guide §3). The abliterated builds are the ones that do not refuse the offensive instructions the agent emits; try the official model with a defensive-context prompt first (shortlist §4).
3. **Cage it:** ARTEX runs attacker commands on its own host by design, so it lives in an isolated disposable VM, aimed only at a copy of our own environment — never our source, never production, never a client-facing box.

## 4. Readiness checklist for the day the Studio lands
1. The model set is fully on the NAS (card `...download-set...` delivered, log fail=0) and copied/served on the Studio.
2. `Autumn-27/norma` reviewed clean; ARTEX built from the pinned commit in the cage; `llama-server`/MLX serving one model on localhost.
3. The disposable VM stood up (segmented network, a copy of our env, no path to source or prod).
4. A written authorisation note for the self-test on file.
5. Earlier fit/speed measurements to re-confirm on real 256 GB hardware: [[../2026-10-09_studio-128-vs-256/]] and [[../2026-10-10_mac-ram-local-coding-models/]] (October figures, extrapolated from 96 GB; never measured on 256 GB).

## 5. Open decisions for Kam (none blocks the download or the staging)
- Whether, and when, to adopt ARTEX (the review is clean; the norma review and the VM build are the remaining gates).
- Confirm "Flash 4.1" = DeepSeek V4.1-Flash.
- Whether to keep the abliterated builds or try the official models with a defensive prompt first (shortlist §4 recommends official-first).
- Run the `norma` review now (usage 84% this week) or closer to the Mac.

## Related
[[../2026-11-30_256mac-security-models/shortlist.md]] · [[../2026-11-30_artex/ARTEX-implementation-guide.md]] · [[../2026-11-11_studio-256-decision/research.md]] · [[../2026-11-12_new-local-model-research/research.md]] · [[../../people/kam]]

## 6. Linking the 128 GB Studio (Kam's question, live board 2026-11-30 17:40:11; answered bf-3fc75035496caa79)
- **Possible:** macOS 26.2+ RDMA over Thunderbolt 5; MLX (>= 0.30.1, JACCL backend) or exo split one model across Macs (pipeline = layers per Mac; tensor = within layers, needs RDMA). Enabled once per Mac from Recovery mode; on Mac Studio the TB5 port beside Ethernet is not usable for it (exo README, as reported by search, not read whole). Sources: https://machinelearning.apple.com/research/mlx-distributed-inference · https://jeffgeerling.com/blog/2025/15-tb-vram-on-mac-studio-rdma-over-thunderbolt-5 · https://raw.githubusercontent.com/exo-explore/exo/HEAD/README.md
- **TB5 on the 128:** Kam, live board 2026-11-30 17:42:12, verbatim: "its a Mac m5 so yes, thunderbolt 5" (his word, not read from System Information).
- **UNVERIFIED:** how MLX/exo split a model across Macs with UNEQUAL memory (searched, not found).
- **Numbers (arithmetic on section 1-5 figures):** 256 alone ~206 GB GPU budget (October extrapolation) + ~60-70 GB lent by the 128 = ~270 GB. Helps GLM-5.3-Flash 4-bit (204 GB) get context headroom. Still out of RAM: DeepSeek V4.1-Flash oQ3e 381 GB; MiMo+GLM together 371 GB. Download set unchanged.
- **Recommendation told to Kam:** run apart by default (MiMo on the 256, Foundation-Sec on the 128); link only when GLM needs long context. Measure the split on the day.
