---
date: 2026-11-30
type: reference
source: "Kam, live board 2026-11-30 11:37:51 (add ARTEX + write an implementation guide for use with the locally-downloaded models when the 256 GB Mac Studio arrives) and 11:39:20 (full code review for malware on whichever version we pull, before it can expose or add problems to our source)"
status: live
---

# ARTEX + local models — implementation guide (prep for the 256 GB Mac Studio)

**Purpose (Kam's words, 11:37):** be ready to *"start testing our environment quickly"* once the 256 GB Mac Studio arrives — white-hat / authorised testing of our own systems, using open-weight models downloaded to the NAS so the work is not gated by a hosted model's refusals.

**The one rule that gates everything below (Kam, 11:39):** *"Whichever version of RTX you pull down, please do a full code review to make sure there's no malware in it, as we don't want to expose or inadvertently add problems to our source code."* Nothing in ARTEX is cloned-and-trusted, built, or run until it has passed the security review in §4. Treat every candidate repo as untrusted third-party code until then.

---

## 1. What ARTEX is (grounded 2026-11-30 from the Global-Edition README and one secondary source; see §7 for what is unverified)

An open-source, autonomous penetration-testing system driven by LLM multi-agents. A single **Go** binary ships the **Next.js** frontend embedded; all state is in **PostgreSQL**. Licence **AGPL-3.0** (a copyleft licence — see §6, it bears on anything we build around it).

**Architecture — a dual-graph, planner/worker design:**
- A globally shared **asset graph** (across tasks) and a per-task **exploration graph**, linked by `exploration_anchors(node_id, asset_id)`.
- A **planner** is "the only intent producer" and keeps a per-task shared todolist in dependency order.
- **Workers** (default 3 per task) are single-intent executors; they can search each other's traces (`search_all_worker_traces`) to avoid duplicate work.
- A **mainagent** handles human-in-the-loop chat. The agent core is the `norma` SDK.

ARTEX issues and **executes shell commands against targets**. That is the whole point and the whole danger: it must only ever be pointed at a caged copy of our own environment (§5).

## 2. Repository provenance — UNRESOLVED, decide before pulling (this is on the Kam card)

Three names appear and they disagree. This matters more than usual because Google's Threat Intelligence Group flagged ARTEX (with PentAGI and CAIRN) among open-source multi-agent pentest platforms that threat actors have been operating since late Aug 2026 — i.e. **weaponised forks exist**. Picking the wrong repo is exactly the malware risk Kam named.

| candidate | what it is | notes |
|---|---|---|
| `github.com/jiwoochris/artex-global` | "Global Edition", a localized fork; README is the one grounded above | UI/output/docs translated; **internal reasoning prompts left in Chinese on purpose**; says upstream is unreachable as of 2026-10 |
| `github.com/Autumn-27/ARTEX` | the Chinese upstream | README says it was "unreachable, checked 2026-10"; the `norma` agent SDK is `Autumn-27/norma` |
| `github.com/BaaRai/ARTEX` | the repo a secondary news source links for a "one-liner Docker install" | not corroborated by the README; treat with extra suspicion |

**Wednesday's recommendation (for the card):** pull **jiwoochris/artex-global** (the one whose README we have actually read and which self-identifies as canonical), **pinned to a specific commit sha**, into quarantine for the §4 review — and do NOT touch BaaRai/ARTEX's "one-liner" install at all. Final choice is Kam's.

## 3. How ARTEX pairs with our local models

ARTEX talks to a model over a provider setting; the local path is an **OpenAI-compatible endpoint**:
- Env vars (from the README): `ARTEX_LLM_PROVIDER`, `ARTEX_LLM_MODEL`, `ARTEX_LLM_BASE_URL`, `ARTEX_LLM_PROXY`. README: *"To use a domestic or open model, point `ARTEX_LLM_BASE_URL` at an OpenAI-compatible endpoint."* Default model is `claude-opus-4-8`.
- **Ollama is NOT named in the README** (a secondary source claims Ollama support; unverified — the review in §4 confirms the real provider names from the code).
- **Pitfall:** on the OpenAI-compatible path set that profile's `max_tokens` to **16,384 or lower** on the UI's LLM-settings page, or calls fail with HTTP 400.

**The bridge to our NAS models:** serve one of the downloaded GGUF models behind an OpenAI-compatible API, then point `ARTEX_LLM_BASE_URL` at it.
- Server: **`llama.cpp`'s `llama-server`** exposes `/v1/chat/completions` on localhost with Metal acceleration on the Studio; it serves our GGUF files directly. (An OpenAI-compatible shim in front of Ollama is the fallback if we prefer Ollama's model management.)
- `ARTEX_LLM_BASE_URL=http://127.0.0.1:<port>/v1`, `ARTEX_LLM_MODEL=<the served model name>`, provider set to the OpenAI-compatible value the §4 review confirms.
- **Why the abliterated models (Kam's 07:48 set):** the offensive instructions the planner emits are the class of task a hosted/aligned model refuses, which is why the set we are putting on the NAS is open-weight and "not neutered" — `Huihui-GLM-5.3-Flash-abliterated`, `MiMo-V2.6-Flash-RL-heretic`, a v4.1-flash abliterated build, the three official builds, and **Foundation-Sec** (for the defence/analysis side). Authoritative list: card `general-256-mac-models-download-set-to-nas-1130` and `/Volumes/DEV-Working/AI-Models/_download_2026-11-30.log`.
- **Fit on 256 GB:** unified memory easily holds a large Q4/Q5 GGUF of these with room for context; run ONE model at a time behind the server, pick the planner model for reasoning quality and keep Foundation-Sec for triage of findings.

## 4a. Review done — VERDICT: CLEAN (2026-11-30)

The §4 review ran on **jiwoochris/artex-global** pinned at **06b36d7219244c5e2b6467394f60eca160c785cf**, read-only (built and ran nothing). **CLEAN by read:** no malware, no call-home, no credential/SSH/key exfiltration, no obfuscation, no committed binaries, no malicious install hooks. The self-updater is hardcoded to the one repo with a GitHub-only host whitelist and SHA256SUMS verification; npm is 927 packages all from registry.npmjs.org with no pre/postinstall; Go deps are pinned and reputable; the only host-exec sites run commands on the attacker box by design; the LLM client sends prompts only; the Chinese prompts are a destructive-action classifier for the target, no backdoor/C2/exfil terms. Full report: `VERDICT_artex-global_2026-11-30.md` beside this file. Quarantine: `/Volumes/DEV-Working/AI-Models/_quarantine/UNREVIEWED/artex-global` (still marked do-not-run).

**Four LOW adoption notes (none malware):** (1) it runs attacker commands on its own host, so it MUST live in an isolated disposable VM; (2) the seeded safety/intercept rules are user-disablable — keep them on; (3) the self-updater trusts the GitHub release owner; (4) an optional `api-recon` helper pulls puppeteer-core from `registry.npmmirror.com` (a China mirror) — separate from the main app.

**ONE GATE REMAINS before a first build:** the agent-core dependency **`Autumn-27/norma`** is NOT in this tree and was NOT reviewed. Review it separately (same read-only discipline) before ARTEX is ever built. Re-review artex-global on any version bump.

## 4. The security review — the gate before first use (Kam, 11:39)

Do this on the exact pinned commit, in isolation, **before any build or run**. Building is itself execution: `npm ci`, `go build` and `docker compose` all run third-party install/generate scripts.

1. **Clone to quarantine only:** a NAS folder marked unreviewed, never on the DevMASTER source drive, never executed. Pin and record the commit sha. Nothing auto-runs from a clone, but nothing is built either.
2. **Review surface, all of it:** `install.sh`, `start.sh`, `dev.sh`; the `docker-compose` file and `Dockerfile`; `go.mod`/`go.sum` and every `//go:generate` and `init()`; the `web/` npm dependency tree and **every `postinstall`/lifecycle script**; any call-home / telemetry / "domestic endpoint" network code; the embedded (Chinese) reasoning prompts; the `norma` SDK. Look for: credential/key exfiltration, outbound connections to anything but the LLM endpoint and the declared target, shell-command construction that can escape the intended scope, and anything that reads our filesystem outside its own tree.
3. **Verdict to Kam before trust.** A dedicated adversarial review agent (Opus) does this; it is not urgent (Mac is early next year), so it can run when weekly usage has room. Only a clean verdict, on a named commit, unlocks §5.
4. **Re-review on every version bump.** The pin is the trust boundary.

## 5. Isolation & authorisation discipline (non-negotiable)

- ARTEX's own wording: *"only against targets you own or for which you have explicit written authorization"* and *"learning, research, and verification in locally isolated environments."* Our use is authorised testing of our own systems; keep the written-authorisation note with the engagement.
- **Target a caged COPY of our environment** — a disposable VM / isolated container network on the Studio — **never** the live Secuura or Datasec systems, never production, never a host that touches a client, and **never our source repositories** (Kam's explicit worry: ARTEX must not "expose or inadvertently add problems to our source code"). The dev source is not a target and shares no network with the cage.
- ARTEX binds to `127.0.0.1` by default; keep it there. No real-system credentials ever reach it. Pin setup with `ARTEX_SETUP_TOKEN` / `ARTEX_ADMIN_PASSWORD`.
- One model, one cage, one engagement at a time; tear the cage down after.

## 6. Licence note

AGPL-3.0 is strong copyleft. If we ever expose anything built *on* ARTEX over a network to others, the AGPL network clause reaches it. For purely internal, isolated testing this is not a problem, but anything that would become a product or a shared service gets a licence check with Kam first.

## 7. What is unverified (do not state these as fact until the review or a Kam decision settles them)

- Which repo is canonical (§2) — Kam's card.
- Whether Ollama works directly or only an OpenAI-compatible endpoint (README shows only the latter).
- The exact `ARTEX_LLM_PROVIDER` value for a local OpenAI-compatible server — from the code at review time.
- The GTIG "weaponised forks" report was seen only via a secondary source; the primary report is not read. The README's own claim that the upstream was used in breaches of Korean financial institutions is unverified.
- Exact Go/Node versions, and whether the browser-extension / ScopeSentry features a secondary source mentions exist in the repo we pull.

## 8. Readiness checklist for the day the Studio lands

1. Repo + commit chosen (Kam's card) and §4 review PASSED on that commit.
2. `llama.cpp` built with Metal; one NAS model served on `127.0.0.1:<port>/v1`, `max_tokens` ≤ 16,384.
3. The cage stood up (isolated VM/network, a copy of our env, no path to source or prod).
4. ARTEX built from the reviewed commit, bound to localhost, setup token pinned, `ARTEX_LLM_BASE_URL` at the local server, no real credentials present.
5. A written authorisation note for the self-test on file.
