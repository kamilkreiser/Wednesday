## Why

The server VM's template and boot (the previous change) left three small items: a README clause said
what-if shows the OS disk's storage type, which it does not; the VM identity's bearer token was a curl command-line
argument while a call ran; and the database container could read every staged secret, the TLS key among them. This
change fixes the three, with two optional items taken. Nothing is deployed.

## What changed (5 files, all modified; nothing added or removed)

- `packaging/linux/boot.sh`, `packaging/linux/backup.sh`: the three calls that carry the bearer token take it from
  curl's configuration on standard input (`printf 'header = "Authorization: Bearer %s"\n' "$TOKEN" | curl --config -
  ...`, `printf` being the shell's builtin), so no process argument holds it. A token holding a character outside
  letters, digits, dot, dash and underscore is refused before use. Both metadata calls carry `--noproxy '*'`; the
  backup PUT carries `If-None-Match: *`. The boot stages `postgres-password` into `/run/datasec-suite/db/` (root,
  `0700`, the file `0400`) and the TLS certificate and key into `/run/datasec-suite/kv/` as before.
- `packaging/linux/compose.json`: `db` mounts `/run/datasec-suite/db` (its password alone) in place of the `kv`
  folder; the server keeps `kv`.
- `deploy/azure/README.md`: the VM's planned-payload list drops the OS disk; a sentence says the OS disk's storage type
  and the boot text are checked over the compiled template, not in what-if's answer; the secrets' folders.
- `packaging/linux/README.md`: the same changes in words; the old argument-form limit replaced.
- `deploy/azure/main.bicep`, `packaging/linux/cloud-init.yaml` and `packaging/linux/Dockerfile` are unchanged.

## What proves it

- Sixteen boot cells against local fakes (bash 3.2), each with a planted fault seen red: every fake counts the plan
  tokens in its own arguments (0 over the boot and the backup; main's argument form turns it red), and the bearers
  that reached curl on standard input (6 in the boot, 1 in the backup); after a boot, `db`'s secret mount holds
  `postgres-password` alone and the server's the certificate and key (main's compose file turns it red); a token
  holding a quote and a newline is refused before any vault call.
- Fourteen static checks over the files and the compiled template, among them: no `-H "Authorization` line and every
  token line in the stdin form; no `db` mount of the `kv` folder; `--noproxy '*'` on every metadata call; the two
  README sentences.
- The compiled template (pinned Bicep CLI, 0 warnings) differs from main's build in exactly the three boot-text
  values and the template hash; the boot text reaches only the VM's custom data, which what-if shows masked, so no
  what-if was run.
- Repository rules, the build tests, the secret scan and the word checks clean; the branch's push run green.

## Named limits

- Whether Ubuntu's curl takes the header from `--config -`, Blob storage's answer to `If-None-Match: *`, Docker's
  handling of the `db` folder at a reboot, and the PostgreSQL image reading a root-owned `0400` password file are
  measured by a deployed VM's first boot (the cells run against fakes).
- The fakes see the arguments of the programs they replace; the programs the scripts run unfaked (`mv`, `gzip`,
  `mkdir`, ...) are covered by a static rule on every line that names a token.

Nothing here is deployed: the repository's only workflow (`.github/workflows/ci.yml`) builds, tests and scans, and no
line of it reads `deploy/` or runs `az`.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
