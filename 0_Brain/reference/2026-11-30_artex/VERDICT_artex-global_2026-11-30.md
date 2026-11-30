# ARTEX Global Edition — Malware / Supply-Chain Review

**VERDICT: CLEAN (by read, at 06b36d7219244c5e2b6467394f60eca160c785cf)**

- **Remote:** https://github.com/jiwoochris/artex-global.git
- **Pinned sha:** `06b36d7219244c5e2b6467394f60eca160c785cf` (HEAD, shallow clone, 2026-11-30)
- **Clone (quarantine):** /Volumes/DEV-Working/AI-Models/_quarantine/UNREVIEWED/artex-global
- **License:** AGPL-3.0. Go backend (module `github.com/Autumn-27/artex`, go 1.26) + embedded Next.js frontend (`web/`).
- **I built and ran NOTHING.** No npm/go/docker/make, no scripts, no binaries. Read-only review only.

## Scope reviewed
Read in full or in relevant part: all lifecycle scripts (install/start/dev/update/build/*-cloud, start.bat not read line-by-line), the entire `selfupdate/` package, `go.mod`/`go.sum`, `web/package.json` + `package-lock.json`, `.github/workflows` (listed, not line-audited), husky/pre-commit, the two host-exec sites, `agent/provider.go` (LLM client), `guard/guard.go`, `notify/` layout, `server/customtool.go`, `intercept/prompt.go`, `skills/`. Enumerated every hardcoded URL in Go/TS/JS/sh/py.
Did NOT: translate all Chinese/Korean comments fully; line-audit every one of 392 Go + 155 tsx files; review the external module `github.com/Autumn-27/norma` (not in this repo — pinned + go.sum-hashed); inspect dependency source (read lockfiles only, as instructed).

## Findings (all LOW severity — adoption notes, none are malware)

1. **LOW — Host-side command execution by design.** ARTEX is an AI pentest agent; it runs shell commands **on the host it runs on** (the attacker box) against targets. Only TWO non-test `exec` sites exist: `selfupdate/bootstrap.go:184` (smoke test `bin -h`) and `server/customtool.go:412` (`execPython`, runs operator-authored Python). Commands flow through a "Bash CoreTool" with timeout/output caps. This is intended, not covert — but it means ARTEX MUST be run only in a disposable, network-isolated VM.

2. **LOW — Safety gating is soft / user-disablable.** `guard/guard.go` states the RoE authorization-scope mechanism was removed and destructive/exfil gating now lives in DB intercept rules seeded as `[内置]` rules that "users can disable or delete." `intercept/prompt.go` is a Chinese LLM classifier that gates destructive/irreversible target actions (it explicitly ALLOWs read-only ops incl. `cat /etc/shadow` on the target — normal for a pentest demo). No backdoor/exfil/C2/persist instruction found (grep for exfil/回传/c2/backdoor/后门/持久化 = empty). Posture note only.

3. **LOW — Self-updater trusts the GitHub repo owner.** `selfupdate/` downloads releases from the hardcoded repo `jiwoochris/artex-global` only (deliberately not configurable — comment: configurable source = RCE channel). Enforces HTTPS + a GitHub-only host whitelist on every redirect, verifies SHA256SUMS from the same release, zip-slip-safe (basename match), 512 MiB cap, atomic swap, smoke test, auto-rollback. User-triggered via `/api/update/apply`. This is textbook-correct; residual risk is only "a compromised GitHub release owner could push a signed-by-them binary" — inherent to any self-updater.

4. **LOW — One skill helper uses a China npm mirror.** `skills/api-recon/scripts/package-lock.json` resolves `puppeteer-core` from `registry.npmmirror.com` (85 refs). Legitimate well-known mirror, optional recon-skill runtime, separate from the main app. Flag only because it's a non-npmjs registry.

## Supply-chain / dependency counts
- **npm (web/package-lock.json):** 927 packages, 921 `resolved` entries — **100% from registry.npmjs.org**, zero git/url/file/link protocol deps, no off-registry sources, no typosquat-shaped names. `package.json` has **no preinstall/postinstall**; only `prepare: "husky || true"` (benign). All deps mainstream (next, react, radix-ui, recharts, zod, zustand, d3-geo, etc.).
- **Go (go.sum):** ~76 modules (13 direct). All reputable and version-pinned: projectdiscovery/* (dnsx, cdncheck, blackrock, retryabledns, utils), lqqyt2423/go-mitmproxy, miekg/dns, jackc/pgx, modernc.org/sqlite, golang-jwt, google/uuid, bluemonday, golang.org/x/*. Only first-party dep: `github.com/Autumn-27/norma v0.4.4` (author's agent-core engine) — pinned + hashed, not reviewable from this repo.

## Call-home / exfiltration
None found. Hardcoded hosts in source are overwhelmingly test fixtures (example.com, acme.com, attacker.tld, evil.example, localhost, 127.0.0.1). Real external hosts: notification channels (`api.telegram.org`, `oapi.dingtalk.com`, `qyapi.weixin.qq.com`, `open.feishu.cn` — all user-configured, with SSRF tests + secret masking in `notify/mask.go`), `api.github.com` (self-update), `api.openai.com`/Anthropic (LLM). The alarming `raw.githubusercontent.com.evil.com` is a whitelist-rejection unit test (`selfupdate/selfupdate_test.go:386`). **LLM client** (`agent/provider.go`): BaseURL defaults empty → official provider endpoints; only overridden by explicit user env/UI; no hardcoded third-party proxy, no key exfiltration. Sends prompts only.

## Secrets handling
API keys read via `os.Getenv("ANTHROPIC_API_KEY"/"OPENAI_API_KEY")` (`agent/provider.go:147-148`) or UI; Postgres password via config.json/env. No grep hits for secrets written to logs. `.env` is gitignored; `.env.example` ships placeholders only.

## Obfuscation / hidden code
None. No committed native binaries (only PNG screenshots/logos, locale JSON, lockfile). No `eval`/`new Function`/`atob`/dynamic `require` in frontend. One Go base64 call = pagination cursor decode (`db/chat_mentions.go:62`). Zero `//go:generate` directives. No zero-width/bidi unicode in any Go/TS source. The one `child_process` use is a build-time Biome-formatter dev script.

## Recommendation for Kam
**Safe to adopt for isolated self-testing**, by source read at the pinned sha. No malware, no backdoor, no call-home, no credential theft, clean dependency trees. It is a genuine, defensively-engineered offensive-security platform. Conditions:
- Run ONLY in a disposable, network-segmented VM/container — it executes attacker commands on its own host by design.
- Point it at OUR authorized targets only.
- Treat the self-update and the `[内置]` intercept rules as trust decisions: pin a reviewed sha, and don't disable the seeded safety rules without reason.
- If you ever build the `api-recon` skill runtime, note its puppeteer-core comes from npmmirror.com.
- Re-review on any version bump, and review `Autumn-27/norma` separately before first build (it's the agent-core engine, not in this repo).
