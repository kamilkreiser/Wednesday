PROPOSAL ONLY (B2334, read-only drafter, lane C of commission `2026-11-30_B2334-B2335_COMPOSER-X2-X3-AND-MPS-PART-B_COMMISSION.md`). NEVER RUN by the drafter. NOT A CARD. The measurement, its access and the card are Tuesday's, under the deploy card's own grant (plan B2303 section 5). Nothing here touches the demo.

# Security Composer: the deploy card's read-only measurement of the demo engagements that would become read-only

## 1. What the card must say, and why it needs a measurement
The product owner's 2026-11-30 ruling (option a) promises "a deploy card naming the demo engagements that would become read-only, measured first. Nothing reaches the demo before that card." A version stays editable and renderable only while it is pinned to the release pair the service runs (`apps/api/src/queries.ts:74` to `:79` at main, RELAYED from the plan section 5: `pins.content_hash === services.engine.contentReleaseHash && pins.capability_hash === services.engine.capabilityReleaseHash`; false answers `409 CONTENT_VERSION_CHANGED`). The capability hash is derived from the content hash (`packages/db/src/releases.ts:86`, RELAYED). So the engagements that become read-only on a deploy of main are **exactly those with a version pinned to the release the demo runs now**. October's count was "4 of the demo's 20 engagements" (C-71 row COMP-1, `CLARIFICATIONS.md:1297`): to be measured again, never copied.

## 2. The order (each step read-only; STOP on any surprise)
1. **Read what the demo runs, from the demo itself, before anything else** (the records may be stale: C-152 relays code `b4681297` with `SYNTHETIC DEMO 05070f1de8f964a6` and `SYNTHETIC DEMO capabilities-699fb1ad4ab6145e`, and nobody has measured it since 2026-11-16). Two independent reads, which must agree:
   - the running release as the app reports it: `GET /api/content-releases/running` (made by the app itself as a signed-in user, as seat B14 read it on 2026-09-27: `{"label":"SYNTHETIC DEMO 05070f1de8f964a6","synthetic":true,"running":true}`), and
   - the `content/release-demo/CONTENT_HASH` file of the tree the demo VM runs (the deploy runbook's running tree; `DEPLOY.md` lines 30 to 33 at main say `remote-update.sh` moves the running tree to `composer.prev` and unpacks the new archive).
   If either read is not `05070f1de8f964a68be3ea668fd4220f80d252e9463b3a0737f84adc143f3047`, the card's numbers below are measured against what IS running, and the CONTENT_HASH refusal (`DRAFTER_RULES.md`, the 2026-11-20 ruling) is re-checked against that value.
2. **The engagements pinned to the running release**, in ONE read-only transaction on the demo's database. The container name is the runbook's (`DEPLOY.md:43` at main: `docker exec hpsm-demo-db-1 psql -U composer -d composer -At ...`); `composer` is the database superuser (`compose.yaml:21`), so it reads every tenant through row-level security:

```sh
docker exec -i hpsm-demo-db-1 psql -U composer -d composer -v ON_ERROR_STOP=1 -X -A -F ' | ' -P footer=off <<'SQL'
BEGIN READ ONLY;
SELECT t.name AS tenant, e.engagement_id, e.name AS engagement, pv.version_seq, pv.state, pv.release_label,
       cr.label AS content_label, dcr.label AS capability_label
  FROM pc.policy_version pv
  JOIN pc.content_release cr ON cr.content_release_id = pv.content_release_id
  JOIN pc.device_capability_release dcr ON dcr.device_capability_release_id = pv.device_capability_release_id
  JOIN pc.policy p ON p.policy_id = pv.policy_id
  JOIN pc.engagement e ON e.policy_id = p.policy_id
  JOIN pc.tenant t ON t.tenant_id = e.tenant_id
 WHERE cr.content_hash = '<the running hash read in step 1>'
 ORDER BY t.name, e.name, pv.version_seq;
SELECT 'engagements total' AS what, count(*) FROM pc.engagement
UNION ALL SELECT 'engagements with a version on the running hash', count(DISTINCT e.engagement_id)
  FROM pc.engagement e JOIN pc.policy_version pv ON pv.policy_id = e.policy_id
  JOIN pc.content_release cr ON cr.content_release_id = pv.content_release_id
 WHERE cr.content_hash = '<the running hash>'
UNION ALL SELECT 'engagements with no version on the running hash (already read-only, or empty)',
       (SELECT count(*) FROM pc.engagement) - count(DISTINCT e.engagement_id)
  FROM pc.engagement e JOIN pc.policy_version pv ON pv.policy_id = e.policy_id
  JOIN pc.content_release cr ON cr.content_release_id = pv.content_release_id
 WHERE cr.content_hash = '<the running hash>';
SELECT label, content_hash, status FROM pc.content_release ORDER BY label;
ROLLBACK;
SQL
```

   The table and column names are measured at main from `packages/db/migrations/0001_core_schema.sql` (python over the CREATE TABLE blocks: `pc.policy_version` has `content_release_id`, `device_capability_release_id`, `version_seq`, `release_label`, `state`; `pc.content_release` and `pc.device_capability_release` have `label`, `content_hash`, `status`; `pc.engagement` has `tenant_id`, `engagement_id`, `policy_id`, `name`; `pc.tenant` has `name`), and no migration differs between `b4681297` and main (`git diff --name-only` over `packages/db/migrations/`: 0 paths), so the same names hold on the demo. **The first query is exactly the one the X2 seat (B2334A, `sql_measure.sh`) rehearses on its local stack after moving a database from `b4681297` to main**: read its REHEARSAL RECORD section 5 before running it here (the rows it lists for the old hash on the local copy are the shape the demo answer will take).
3. **Two controls that must fire:** the same query with 64 zeros lists 0 rows; with the main hash (`5db37614db639330a398957b852be76235fc1e411880ec87c2d80ab1420d2c1d`) it lists 0 rows on the demo before any deploy (a non-zero answer means main's release is already registered there: STOP and say why).
4. **What the card shows:** one row per engagement that becomes read-only (tenant, engagement name, its highest version, state, release label), the total engagements, the count already on older releases, and the two examples of C-09 (`8eac291a-…` and `8754dc06-…`, RELAYED from the B14 STATUS) named among them if the query lists them. No password, no token, no person's email in the card; tenant and engagement names as the demo holds them (they are synthetic or fictional on this demo by the records; say so only if the `pc.tenant` read shows it, by its `synthetic` column, added by migration `0013`).

## 3. UNMEASURED and open (for Tuesday)
- How Tuesday reaches the demo VM for step 1 and step 2 (the runbook's access, the deploy card's grant): not read by this drafter.
- Whether the demo still runs `b4681297` (step 1).
- Whether `GET /api/content-releases/running` is readable without a sign-in on the demo (B14 read it as a consultant, through the app).
- The `synthetic` column of `pc.tenant` was added by migration `0013_synthetic_tenant_and_content_release_fence.sql` (by its file name; its columns were not parsed by the drafter).

PROPOSAL ENDS. Never a card; never run by the drafter.
