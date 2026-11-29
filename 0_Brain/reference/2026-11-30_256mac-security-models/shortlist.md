---
date: 2026-11-30
type: reference
source: research helper (Sonnet, row C8) for card general-256-mac-security-models-which-kind-1130 (Kam ruled c = both). Web facts read 2026-11-30; October facts are tagged "from <file>, October" and were NOT re-verified except where stated.
status: draft, nothing downloaded
---

# 256 GB Mac: complete (not neutered) models for code-security work, shortlist (2026-11-30)

## BLUF
1. The three contenders resolve to: **MiMo-V2.6-Flash** (Xiaomi, 309B/15B, MIT), **GLM-5.3-Flash** (Z.ai, 320B/18B, MIT), **DeepSeek-V4.1-Flash** (the 1017 checkpoint is current; 552B backbone, MIT). "Flash 4.1" = DeepSeek V4.1-Flash, confidence high (see below).
2. **No maker states that security data was removed from training** for any of the three (MiMo and V4.1 say nothing; GLM-5.3-Flash card says nothing). All three publish strong cyber scores on their own cards (CyberGym: V4.1 88.1, MiMo Flash 95.1; GLM-5.3 full 84.5). That is evidence the knowledge is present, but it is the makers' own numbers.
3. Recommended download set (official weights, MLX): **MiMo-V2.6-Flash-RL mxfp4-q8 167.3 GB + GLM-5.3-Flash 4-bit 204.0 GB = 371.3 GB**. Add **V4.1-Flash-1017 oQ3e 381.3 GB (752.6 GB total)** only if Kam wants it: it does not fit in RAM on 256 GB and streams from SSD (14-29 tok/s, October).
4. Fit on 256 GB: MiMo fits comfortably alone (167 GB under the ~206 GB default GPU budget, from 2026-10-09 REPORT, October). GLM 4-bit (204 GB) is at the ceiling: use a ~157 GB GGUF IQ4_XS or raise the wired limit. One big model at a time; never two.
5. Better for cyber defence? Nothing open that fits 256 GB beats these on published cyber benches. The full **GLM-5.3 (753B)** is the strongest open cyber model NIST CAISI has tested but is far too big. Cisco's **Foundation-Sec-8B-Reasoning** is the one real security specialist (small, can sit beside a big model) but is weak at agentic work.
6. Abliterated option (c, second half): reputable-ish builds exist for **GLM-5.3-Flash (huihui-ai)** and **V4.1-Flash (dealignai, huihui-ai)**; none found for MiMo. Recommend **do not download one yet**: try the official model with a defensive-context system prompt first; if refusals block, fetch huihui GLM IQ4_XS (157 GB) later. Reasons in section 4.
7. Download nothing until Kam picks; sizes above are file totals, and context/KV is extra.

## Table

| Model | Maker | Params (total/active) | Licence | Quant + size for 256 GB | Neutered? | Security strengths (maker's own numbers) | Source |
|---|---|---|---|---|---|---|---|
| MiMo-V2.6-Flash-RL (also -MOPD, 2026-09-27 upgrade, card not read) | Xiaomi | 309B / 15B | MIT | mlx-community mxfp4-q8: 167.28 GB (46 files); official fp8 repo 177.77 GB | (c) no statement on data filtering | CyberGym 95.1, MiMo Cyber Bench 77.2, SEC-Bench Pro 47.5, ExploitBench 25.3, ExploitGym 6.0 | https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Flash-RL ; https://huggingface.co/api/models/mlx-community/MiMo-V2.6-Flash-RL-mxfp4-q8?blobs=true |
| GLM-5.3-Flash | Z.ai (zai-org) | 320B / 18B | MIT | mlx-community 4-bit: 204.02 GB; GGUF UD-IQ4_XS 157 GB, UD-Q4_K_XL 200 GB (sizes as listed on the huihui page, from unsloth) | (c) no statement | No cyber benchmark on the Flash card (only DeepSWE 63.4, Terminal-Bench 2.1 84.3). Parent GLM-5.3: CyberGym 84.5 | https://huggingface.co/zai-org/GLM-5.3-Flash ; https://huggingface.co/zai-org/GLM-5.3 ; https://huggingface.co/api/models/mlx-community/GLM-5.3-Flash-4bit?blobs=true |
| DeepSeek-V4.1-Flash-1017 (current) | DeepSeek | 552B backbone (HF says 763B), 8B prefill / 16B decode active | MIT | Official repo 510.31 GB (fp8/int8). mlx-community oQ3e-mtp 381.27 GB, oQ4e-mtp 432.04 GB: neither fits in 256 GB RAM; runs by SSD streaming | (c) no statement | CyberGym 88.1, SEC-Bench Pro 62.8, ExploitGym 15.3 (V4.1-Flash card) | https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash ; https://huggingface.co/api/models/deepseek-ai/DeepSeek-V4.1-Flash-1017?blobs=true ; https://huggingface.co/api/models/mlx-community/DeepSeek-V4.1-Flash-1017-oQ3e-mtp?blobs=true |
| Foundation-Sec-8B-Reasoning (security specialist) | Cisco Foundation AI | 8B dense (Llama-3.1-8B base) | "other" (see NOTICE.md; terms not read) | size not found | Safety-aligned, "(b)": HarmBench 93% | CTI-MCQA 0.691, CTI-RCM 0.753 vs Llama-3.1-8B 0.607/0.531; knowledge/threat-intel, not agentic | https://huggingface.co/fdtn-ai/Foundation-Sec-8B-Reasoning |
| GLM-5.3 (full) | Z.ai | 753B (active not on HF; NVIDIA says ~40B, secondary) | custom glm-5.3 | does not fit 256 GB (size not fetched) | (c) | NIST CAISI: SEC-Bench Pro 40.4%, ExploitBench 61.1%, ExploitGym 9.4%, OSS-Fuzz 7.7%; "most cyber-capable open-weight model released to date" | https://www.nist.gov/news-events/news/2026/09/caisis-assessment-zais-glm-53-cyber-capabilities |
| OpenAegis (cyber fine-tune of Qwen3.5-397B) | academic (CyberFactory paper) | 397B / 17B | not stated | too big for 256 GB at useful quality; weights availability unconfirmed | n/a | CyberGym 52.4% Pass@1 (one-hour budget) vs GLM 5.2 43.3%, Kimi K2.7 51.7% | https://arxiv.org/html/2608.23181v1 |

## 1. Identification
- **MiMo** = Xiaomi MiMo. Newest relevant: MiMo-V2.6-Flash-RL (created 2026-09-21) and -MOPD (2026-09-27); Pro variants exist but are bigger. Org listing: https://huggingface.co/api/models?author=XiaomiMiMo. The repo was last modified 2026-11-27 (metadata touch, not a new model). The October file REPORT.md had tested "MiMo-V2.6-Flash-RL" (from 2026-10-09_studio-128-vs-256/REPORT.md, October).
- **GLM** = Z.ai GLM-5.3-Flash (created 2026-08-25, last modified 2026-10-15). The big GLM-5.3 (753B) is a different model; Kam's "GLM" most likely means the Flash one that the fleet has been testing (from the same October file). Confidence high for Flash; the full model is flagged because the cyber headlines are about it.
- **"Flash 4.1" = DeepSeek V4.1-Flash.** How decided: the fleet's own notes and the 2026-11-12 nemotron A/B use "V4.1" for DeepSeek's hosted arm (from 2026-11-12_nemotron-local-ab/report.md, November: V4.1 hosted 19/23, MiMo hosted 19, GLM-5.3 Flash hosted 20, V4 Flash local 16). The only other "Flash" with a 4.x number is Qwen3.8 Flash Next, which has no ".1". Confidence about 85 percent; ask Kam to confirm. Newest checkpoint: **V4.1-Flash-1017** (created 2026-10-17). Same repo family, MIT.

## 2. Complete or neutered? (what the sources say)
- **MiMo-V2.6-Flash-RL card:** no statement on filtering cyber data from pre-training or post-training. Closest text: RL guards "environment hardening, adversarial screening, and verifier cross-checks keep the loop honest against reward hacking" (reward hacking, not safety). Its Use Restrictions forbid "To engage in or facilitate malicious cyber activities". That is licence policy (b/policy), not removal of knowledge. Classification: (c) no statement; positive evidence of knowledge: CyberGym 95.1.
- **GLM-5.3-Flash card:** no statement about safety, cyber filtering or refusals (c). Parent GLM-5.3 card: "GLM-5.3 is state of the art on CyberGym for vulnerability discovery" and "cyber capability developed faster than we expected" during post-training (as extracted by the fetch tool; wording not verified verbatim). This suggests nothing was stripped. NIST CAISI says its safeguards allowed some agentic exploit help (via secondary CSA note; the NIST page itself does not describe GLM-5.3's safeguards).
- **DeepSeek-V4.1-Flash card:** no statement on safety or security data filtering (c). Positive evidence: CyberGym 88.1, SEC-Bench Pro 62.8, ExploitGym 15.3.
- **Distinction:** none of the three cards claims (a) data removed. All findings are (c). Absence of a statement is not proof; only our own tests (Section 6) show whether the model analyses code vulnerabilities well. Refusal behaviour (b) is separate and could not be assessed from the cards.
- Note: the fleet's earlier "tickets" benchmark is not a security test; the October file marks security work as an Opus-only class (from 2026-10-10_mac-ram-local-coding-models/REPORT.md, October).

## 3. Cyber-defence alternatives
- **Cisco Foundation-Sec-8B-Reasoning** (2026-01-28): small security specialist, CTI benchmarks beat Llama-3.1-8B and are on par with GPT-5-Nano (its own table). Useful as a cheap triage/knowledge model alongside a big one. Out-of-scope per the card: generating malware, phishing, attack plans against specific organisations. Not an agentic code-auditor. HarmBench 93% means it refuses more, not less. https://huggingface.co/fdtn-ai/Foundation-Sec-8B-Reasoning
- **GLM-5.3 full:** the best open cyber model CAISI measured, but 753B (does not fit 256 GB). Even so it trails the US frontier badly on exploit tasks (SEC-Bench Pro 40.4 vs 90.2). https://www.nist.gov/news-events/news/2026/09/caisis-assessment-zais-glm-53-cyber-capabilities
- **Kimi K3:** CAISI's previous best open model (per the same NIST page); size and fit not checked, so "not found".
- **OpenAegis** (Qwen3.5-397B SFT on CVE data): only CyberGym reported; comparisons are the authors' own; licence and weight location not confirmed. Too big. https://arxiv.org/html/2608.23181v1
- **Caveat on CyberGym:** one October review (secondary) calls it largely saturated, so scores of 84-95 are not very discriminating. The makers' cards use different benchmark mixes, so the MiMo/GLM/V4.1 numbers are not like-for-like. No independent head-to-head of the three Flash models on security exists in what I found ("not found").
- Search could not confirm other reputable open security-specialised coder models (searches for Foundation-Sec returned mostly third-party quants and LoRAs). Treat the field as thin.

## 4. Abliterated variants
- **GLM-5.3-Flash:** huihui-ai/Huihui-GLM-5.3-Flash-abliterated-GGUF. Method: abliteration of layers 15 to 35 only, experts untouched; page calls it "a crude, proof-of-concept implementation to remove refusals". Sizes: IQ1_S 93.1, IQ2_XXS 102, Q2_K_XL 109, IQ3_XXS 120, Q3_K_XL 148, IQ4_XS 157, Q4_K_XL 200, Q5_K_XL 240, Q6_K_XL 292 GB. 71,337 downloads last month. Skill loss: **none stated**. https://huggingface.co/huihui-ai/Huihui-GLM-5.3-Flash-abliterated-GGUF
- **V4.1-Flash:** (i) dealignai/DeepSeek-V4.1-Flash-UNCENSORED-FP8: "proprietary" weight-level abliteration; HarmBench attack success 100% vs base 42.81%/1.56%; **MMLU 86.96 to 82.74 (-4.22)**, moral scenarios 76.9 to 37.0; no coding benchmark; no MLX build; serving support incomplete. (ii) huihui-ai/Huihui-DeepSeek-V4.1-Flash-1017-abliterated-GGUF: layers 11-28, 18 tensors changed, 172,722 downloads, no skill-loss statement, some variants distributed as patches to apply yourself. https://huggingface.co/dealignai/DeepSeek-V4.1-Flash-UNCENSORED-FP8 ; https://huggingface.co/huihui-ai/Huihui-DeepSeek-V4.1-Flash-1017-abliterated-GGUF
- **MiMo:** no abliterated build found in my search (not exhaustive).
- **Risk:** all are anonymous third-party uploads, not official. Provenance risk (tampered weights, a poisoned model behaving oddly on your code, or exfil via tool use when run as an agent). GGUF/safetensors are not code-executing, but patch-based distributions and custom launch scripts are. Mitigation: pin the commit hash, verify file hashes against the repo listing, run offline, no network egress and no write access to real repos during first tests, and prefer huihui-ai (large download counts, long record) over unknown uploaders. The only skill-loss number found (dealignai, -4.2 MMLU) is the maker's own and is mostly in ethics subjects; no independent test found.
- **Recommendation:** rely on the complete official model first, with a system prompt stating the work is authorised defensive testing of Kam's own code. The official cards show no sign of refusing to analyse code, and CAISI notes GLM-5.3's safeguards allowed some exploit help. Only if real refusals appear in our own tests, download one abliterated GLM-5.3-Flash GGUF (IQ4_XS 157 GB) as the "testing our own systems" model.

## 5. Fit on a 256 GB Mac
All fit numbers come from the October file (2026-10-09_studio-128-vs-256/REPORT.md, October) unless marked: default GPU budget about 206.2 GB (0.81 x 256 GB, extrapolated from the 96 GB machine, not measured on a 256 GB machine); about 185 GB if shared with the fleet.
- MiMo 4-bit 167 GB: fits alone (October measured speed rows by others: 68.6-73.6 tok/s decode). KV is small: 3.0 GB at 128K (October arith).
- GLM-5.3-Flash 4-bit 204 GB: at the ceiling; no room for long context. Use the 157 GB GGUF IQ4_XS or accept a raised wired limit. October rows: 41 tok/s decode (MacStories) and a wide 56-128 spread.
- V4.1-Flash: October measured 14-29 tok/s with 81 s time-to-first-token at 32K for 2-3 bit builds that spill to SSD; ds4 says Q4 needs a 512 GB Mac. Treat as an overnight/batch tier only.
- Together: no two of the three in RAM at once. Foundation-Sec-8B (size not found, expected well under 20 GB) can sit beside one big model.
- Recommended set: **MiMo (primary scanner) + GLM-5.3-Flash (second opinion, and base for the abliterated option) + Foundation-Sec-8B-Reasoning (cheap triage)**. V4.1 optional.

## 6. Unverified / open questions
1. "Flash 4.1" = DeepSeek V4.1-Flash is inferred; ask Kam.
2. No card states what was or was not filtered; only our own test on known-vulnerable code will tell. Suggest a test plan before any download decision: hosted replay of 20 known-vulnerable snippets per model (not run here).
3. All cyber scores are the makers' own (MiMo CyberGym 95.1 vs V4.1 88.1 are not comparable across different harnesses). The GLM-5.3 CAISI figures cover the full model, not Flash.
4. MiMo-V2.6-Flash-MOPD (an upgrade of RL, per its card via secondary reading) was not opened; check which is better before downloading.
5. HF repo sizes are file totals; MLX 4-bit running footprint on a 256 GB machine is unmeasured (October).
6. Licence terms for Foundation-Sec ("other") not read; GLM-5.3 full has a custom licence with a revenue clause (secondary, NVIDIA page).
7. mlx-community GLM-5.3-Flash oQ6/oQ8 builds appeared 2026-11-22; sizes not fetched.
8. Not checked: Kimi K3 fit and size; any newer release than the 2026-11-27 listing; the 256 GB machine's actual GPU limit.
9. Quotes from the HF cards were read through a summarising fetch tool, not raw; verify wording before quoting externally.
10. Secondary sources (not primary): reptile.haus, redreamality.com, CSA labs, pasqualepillitteri.it, tech-insider.org on GLM-5.3 and abliterated builds; only used for pointers.

## Sources
HF cards and APIs linked in the table and sections. NIST: https://www.nist.gov/news-events/news/2026/09/caisis-assessment-zais-glm-53-cyber-capabilities . DeepSeek news: https://api-docs.deepseek.com/news/news260910 . Ours: 0_Brain/reference/2026-10-09_studio-128-vs-256/REPORT.md, 2026-10-10_mac-ram-local-coding-models/REPORT.md, 2026-11-12_nemotron-local-ab/report.md (all read today; all figures from them marked October/November).
