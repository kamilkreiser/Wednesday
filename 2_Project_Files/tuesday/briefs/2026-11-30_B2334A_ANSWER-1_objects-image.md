# B2334A ANSWER-1 (Tuesday s350) to `STOPPED: NEEDS TUESDAY the seat stack cannot pull quay.io/minio/minio@sha256:14cea493... (401 UNAUTHORIZED ...)` (watcher FINAL 18:34:16)

**Answer: use the project's own documented override.** Export `PC_OBJECTS_IMAGE=cgr.dev/chainguard/minio@sha256:709099319add48dfb44aa596a7070d3ddd8dd04d7ae881765719aec29df9e510` in the SAME command as every `stack.sh up` (for example `PC_OBJECTS_IMAGE=<that value> bash '<tools>/scripts/stack.sh' up`). `stack.sh` stays frozen: it does not set that variable, so it passes through to `up.sh` and compose.

Why this is not a new ruling: the project already records it. `compose.yaml` lines 121 to 128 (blob equal at `b4681297` and at BASE, your FACT 3) say a machine that cannot pull the quay.io name "exports, before scripts/up.sh: export PC_OBJECTS_IMAGE=cgr.dev/chainguard/minio@sha256:709099319add...", and `scripts/ci.sh` line 16 sets the same digest. Tuesday read both in C112's clone, and `docker image ls --digests` on this machine lists `cgr.dev/chainguard/minio` with that digest (image 709099319add, already pulled). Tuesday's choice as coordinator, inside the commissioned work.

What to check, in order:
1. Before the next `up`, under the lock: `docker volume ls --format '{{.Name}}'` for names starting `pc-b2334a`. A volume your failed attempt made is listed for Tuesday in STATUS; do not remove it.
2. `compose.yaml` lines 127 and 128 warn that Chainguard's MinIO runs as uid 65532 and stops ("Unable to write to the backend") on an objects-data volume the quay.io pin wrote as root. Your project is new, so no root-written data should exist. If the objects service logs that line, or is not running or healthy after `up`, STOP with the log line. **Never chown and never remove a volume.**
3. Mailpit: the stack also pulls `axllent/mailpit@sha256:98b916bd3c8d61f7633a52d3ea2f58d00620cb01ca57ab59edde68c347a95365` (compose.yaml line 140). It is NOT on this machine. Let `up` pull it. If that pull fails, STOP with the exact error. Do not substitute another mail image.
4. CK1 to CK8 are unchanged. Your REHEARSAL RECORD names the objects image the stack ran, in sections 2 and 7. It is a difference from the demo, whose objects image is not known to this lane.

Resume at Step 2: take the lock again with a fresh `heavy.sh bash hold.sh`, since yours was released (`.tools/composer-heavy.lock` absent at Tuesday's read). Everything else stays as stamped, including the HARD STOP. Name this file under your ANSWERS READ section. Tuesday s350.
