PR 2308: GO WITH NOTES (at head 61f82b55836bd02fb321a944234981f3a4fc561b; tier 1)

Read: Mon  7 Dec 2026 06:12:26 UTC, by gh GET as kksecura. PR open, not merged, updated_at 2026-12-07T06:09:25Z. Head 61f82b55836bd02fb321a944234981f3a4fc561b and develop 43507b009dfcaa3e92f97ca76760feff470f8c6a, both unmoved.
Live body: 5551 bytes, sha256 d86a01f719edc6c28197759813c4ccace21de4b1233f1a9bed48ec2aeecfbfb9, 0 at-signs. Both figures equal the licence.
Diff against the body I judged (5436 bytes, sha256 66afe329...6c9a): `diff` rc 1, one changed line (line 40, 1 out, 1 in), the `- Moving that digest` bullet only. Nothing else in the body changed.
G438-2308-1 is CLOSED. The new sentence says the guard fails without the `apk-packages.lst` update, and that only `base-image-watch.sh --self-test` case 7 notices `BASES` and `LOCAL_BASES`, which no hook runs and which is already red. That is what I measured: a digest bump in the Dockerfile and list only gave guard rc 0 and self-test case 7 rc 12 naming the stale ref. It is also my smallest change, word for word.
My Mediums (G438-2308-2, -3, -4), Lows (-5, -6) and Notes (-7 to -10) stand as written in verdict.md.

## K6 AND AKTO
Source: job logs 146427333514 (k6) and 146427333605 (Akto), gh GET, read after Mon  7 Dec 2026 06:12:26 UTC.
k6: NO, the failure does not trace to the eleven paths.
- The `migrations` service (originate's image, psql 18 client) is one of the services the boot step starts with `up -d --wait --no-build`. That step ended outcome=success.
- api-gateway gates on `migrations: condition: service_completed_successfully` (compose lines 545 to 546), and its log came up Healthy. So the migration job exited 0 under psql 18.
- Deep health went green ("API up (deep health green) on http://localhost:7082.").
- It then stopped at the login precondition: "[run] KS-955 precondition: 2 run account(s) cannot log in, so k6 was NOT started"; "admin (the issuer seeded account): HTTP 401" and "verifier (the verifier seeded account): HTTP 401", with the hint "ALLOW_DEFAULT_SEED_PASSWORDS=true (and ENABLE_DEMO_SEED=true) is not set".
- Pre-suite: "BOOTSTRAP_ADMIN_PASSWORD is unset". These accounts are seeded by auth at boot from environment variables, which this PR does not touch.
Akto: NO. It refused before scanning: "REFUSED: config.aktoImageVersion 2.46.5 is behind the latest Akto pair 2.50.3 (KS-2266, mandatory)" (log line 5534). That is a pin under systemTest/akto, outside the eleven paths.
Line 1 stands: GO WITH NOTES.
docker image rm g438-demo:head g438-originate:head g438-migrate:head: rc 0, printed "Untagged: g438-demo:head / Deleted: sha256:1e74744a0ef0... / Untagged: g438-originate:head / Deleted: sha256:b57a22926d62... / Untagged: g438-migrate:head / Deleted: sha256:d026a8ca0987..."; no g438- image remains. Nothing else was removed.
