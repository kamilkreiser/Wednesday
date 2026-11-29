PR 2299: NO GO (at head e71fac689f07614ef7579c253d39324871c1e966; full, tier 1)

# QA GATE 429, full, tier 1: PR 2299, KS-1933 (a credit Stripe has applied is not applied again by the next delivery for its payment)

Gate: claude-opus-5-5, findings only. Started 2026-11-29T20:43:03Z, finished about 21:05Z (times from `date -u`).

**PR state**
- Start (20:43:33Z, gh as kksecura, raw JSON through urllib): OPEN, not draft, not merged, head e71fac689f07 (one parent 90b085d96dd1, tree d1101ac5e071), base develop, 1 commit, 8 files, +545 -15, mergeable true, mergeable_state unstable, body 14,517 bytes, sha256 b82ecb69094fada8..., 150 lines, updated 20:30:28Z. Develop's ref: c3c630d31525. Every figure equals Wednesday's.
- End (20:59:17Z): every figure the same; the body is byte-identical (`cmp`). The head did not move.
- **Develop has moved (c3c630d31525, PR 2298's squash).** It touches exactly five paths: originate's `documents.ts`, two ks1688 test files, two KS-1688 fragments. None is a path of this PR or anything billing imports. `git merge-tree --write-tree c3c630d31525 e71fac689f07`: rc 0, no conflict, tree c3375e5b6cda. In that merge tree, `services/billing` (dae580eee17d), `packages` (0b5eb030cff7), both KS-1933 fragments and the root lock are the SAME objects as at the head. So every billing result below holds unchanged for the merge result.
- `git diff --stat 90b085d96dd1 e71fac689f07`: exactly the eight files, as Wednesday read them. No migration (0 diff lines under `migrations/`). Nothing outside billing and the two fragments.

**My setup**
- `_work/repo`: a `--no-local` clone of `s-c53-base`. It is not shallow and has no promisor. The head commit is in it, with tree and parent as above. Develop c3c630d was not in the base clone, so I fetched `develop` READ-ONLY from GitHub (https, kksecura's gh credential) into `refs/remotes/gh/develop`.
- Worktrees: `head` (e71fac68); `dev` (90b085d9); `a` (develop plus ONLY the new test file, sha256 3cc93662... equal to the head's; develop's own ks488); `atk` and `atkA` (my attack file over head and develop); `mut` (mutants, restored by sha256 after each).
- Install: `cp -c` clone copies of root `node_modules`, `packages/shared/{node_modules,dist}` and `services/billing/node_modules` from the builder's `s-c53-fix`. That tree is checked out at this head and clean. The blobs are equal at the head, at develop and in the donor's files: root lock ff1da2f213ce, root package.json ef0945606314, billing package.json 713f1ef21792, billing lock a66194071a02, shared package.json 15c9d4d49ac6. Planted control: the root lock plus one byte hashes 2746179b0cb3, unequal. For leg 16 I also copied the six services' node_modules into `head` (auth, api-gateway, vc-issuer, security, m365-integration, originate). No `npm` command, no registry fetch.
- Every vitest run started from `env -i` with only PATH, HOME, TMPDIR and NODE_ENV=test. In that shell, `STRIPE_` variables number 0, beside a `PATH=` control of 1. Every run printed both. Node v26.8.1.
- **No Stripe call of any kind.** I read no Stripe key. Every cell runs over the PR's own fake `stripe` module and `loadStripeConfig` mock (`sk_test_unit`). Stripe's behaviour is taken from its public docs and the installed SDK's source, quoted in point 3; none of it is exercised against Stripe.
- No database, no Docker, no box, no Linear read or write, no GitHub write, no extranet call. Outputs went to /private/tmp/g429 first; copies are in `_work/out`, tools in `_work/tools`, my attack file in `_work/tools/src`.

## BLUF

- **NO GO, on one finding the change itself introduces (G429-1, Blocker by the commission's rule) and the body sentence that misses it (G429-2, Medium).** The fix itself does what the card asks. On every E5 path I could build, a credit Stripe applied is credited ONCE at the head and TWICE on develop.
- **G429-1 (Blocker, introduced): a customer whose metadata already holds 50 keys has every webhook credit refused at the head.** Develop grants it.
  - Stripe documents a limit of 50 metadata keys. The head's credit update ADDS a new key, `lastCreditedPaymentKey`. Develop's update only replaces `certificationCredits`, which every customer already has.
  - In a fake that enforces the documented limit, the first credit for such a customer is refused at the head: 500 on the first delivery, on the redelivery and on an admin replay, the grant row left `failed`, the balance unchanged. Develop credits it (200, +5). See C7.
  - The customer's own owner can create that state. `PUT /customers/:id` accepts any number of non-reserved keys. Measured as role OWNER: PUT of 48 keys → 200, 50 keys on the customer. Then the payment is 500 at the head and +5 on develop (C8o). Control: with one slot free, the credit lands (C8b).
  - This is modelled on Stripe's documented limit, not exercised against Stripe. It needs an unusual input. The commission's rule makes a refused genuine first credit a Blocker even so.
  - Smallest change: in point "Findings".
- **The fix, measured (my 21 cells on the PR's own harness, both arms):**
  - E5 is closed at the head and double-credits on develop for each of these: the same event redelivered; the purchase's other event in either order; the `async_payment_succeeded` event of the same session; an admin replay; window (a) and window (b); a `cs:` key; an admin credit or a debit in between; both events in flight at once; a lost grant row.
  - What must still be credited is credited on both arms: E2 then a redelivery; two payments; a customer with no key; a case-variant key planted by the owner.
- **The builder's figures are re-derived and equal.**
  - Whole billing suite: head 28 files, 542 of 542; arm A 28 files, 542 tests, 533 passed, 9 failed, exactly the 9 named cells, each an AssertionError. Develop alone: 27 files, 525 of 525.
  - P8's line is identical on both arms: `P8-REPORT status=200 balance=23 expected_if_not_credited_again=18 updates=3`.
  - Billing tsc: rc 0 on both arms.
  - eslint: 0 errors on both arms; the same 2 warnings in `stripeService.ts` on both. Planted control: 1 warning.
  - docs-fragments: OK on both arms, with identical ADVISORY lines.
  - Leg 16: OK, 0 new and 0 stale for each of the six services.
  - Census: no existing test passes because of a permissive mock.
  - Mutants: the builder's M1, M3, M4 and M5 die by the same cells. Of my 15, 11 die; 4 survive every suite, each a harmless or test-only shape (G429-4).
- **Lower findings:** G429-3 (Low): the owner route reserves the exact spelling only; Stripe's docs do not say keys are case-sensitive. G429-4 (Low, tests). G429-5 to G429-11 are Notes. Among them is G429-6, an unbounded lock wait that holds the webhook's answer. It is pre-existing and measured equal on both arms, so it is graded Major (pre-existing) and does not count against this head.

## Point 1: the event table, from the code at the head

Read whole at the head:
- `routes/webhooks.ts` 56-352 (claim, finalise, release, `POST /stripe`, `POST /replay`) and 358-643 (dispatch, `checkoutCustomer`, both credit handlers).
- `creditGrants.ts` 1-148.
- `creditLock.ts` 1-92.
- `db.ts` 1-213.
- `services/stripeService.ts` 97-310 (constructor, `createCustomer`, `updateCustomer`, `addCertificationCredits`, `useCertificationCredits`, `logOutsideWriter`).
- `routes/billing.ts` 110-160, 295-330, 443-479, 795-880.
- `checkoutBuyer.ts` 45-53.

**One credit at the head:**
- The handler resolves the customer:
  - checkout: `checkoutCustomer`, 503-529;
  - payment_intent: `paymentIntent.customer`, 611.
- `grantCreditsOnce` claims the payment's row (102-104).
- `addCertificationCredits(customer, N, { paymentKey, eventId })` runs (123). Inside `withCustomerCreditLock` (BEGIN 68, `pg_advisory_xact_lock(hashtext('billing-certification-credits:<customer>'))` 69, then the function at 70):
  - retrieve (stripeService 247);
  - if `grant` is set and `metadata.lastCreditedPaymentKey === grant.paymentKey`: one warn, return the current balance, no update (253-260);
  - otherwise ONE update whose metadata is `{ certificationCredits, lastCreditedPaymentKey }` with a grant, or `{ certificationCredits }` without one (263-268);
  - the verify retrieve (270).
- Then COMMIT (81; a failure is logged, 82-85). A throw marks the row `failed` and rethrows (124-134); a return marks it `granted` (137-146).

**Stripe calls per case, measured by the fake's call log** (P0, P13a, P13b; C-cells in `out/atk_*.jsonl`).

| case | develop (measured) | head (measured) | READY's "as built" | changed? |
|---|---|---|---|---|
| E1 first delivery succeeds | +N; retrieve, update(balance), retrieve | +N; retrieve, update(balance AND key), retrieve (P6, P13a) | +N, key in same update | yes: the key rides in the update |
| E2 update refused before applying | 500, row failed, +0 | same (P5) | unchanged | no |
| E3 applied, then the response lost (a) or the verify read fails (b) | 500, row failed, +N on the balance | same; the key is now on the customer | unchanged on that delivery | key written |
| E4 next delivery after E2 | +N once | +N once (P5, C19 with an admin credit between) | unchanged | no |
| E5 next delivery after E3: same event | **+N again** (20) | +0, 200, 1 retrieve only, row granted, one warn (P1, P2, P12, P13b) | not credited again | yes |
| E5: the purchase's other event, either order | **+N again** | +0 (P3, C3 window a, C3b pi first) | not credited again | yes |
| E5: `async_payment_succeeded` of the same session | **+N again** | +0 (C23) | (not listed) | yes |
| E5: admin replay | **+N again** | +0, replay answers `creditsAdded: 5` (P4, C4, C15) | not credited again | yes |
| E5: a `cs:` key (session with no PaymentIntent) | **+N again** | +0 (C5, C6); the field reads `cs:cs_c5` | (not listed) | yes |
| E5 with an admin credit or a debit between | **+N again** (27; 18) | +0 (22; 13) (C1, C2) | not listed (U3) | yes |
| E5 with both events in flight at once | +N twice (20) | once (15) (C12) | not listed | yes |
| E5 with the grant row lost (key as second defence) | +N again | +0 (C16) | not listed | yes |
| E6 two payments, one customer | each once | each once (P7) | unchanged | no |
| E6b A in E3, B credited, A redelivered | A again (23 for 18) | **A again (23 for 18)** (P8, C11) | NOT COVERED | no |
| E7 one payment twice at once | one claim wins | same | unchanged | no |
| E8 a customer with no key | +N | +N, key written (P9) | +N and key | key written |
| **E8b a customer already holding 50 metadata keys (new case)** | **+N (C7, C8, C8o)** | **refused: 500 every delivery and replay, row failed, +0 (C7, C8, C8o)**: G429-1 | (not listed) | **yes: a first credit develop grants is refused** |
| E9 process dies before MARK_GRANTED | row granting, manual | same (code; header 33-35) | unchanged | no |
| E10 admin credit, debit | balance-only update | balance-only update; the key is kept in the fake (P14, P10, C1, C2) | unchanged | no |
| E11 owner writes the exact key | 200, written | 400, no update (P11, C9) | 400 | yes |
| E11b owner writes a case or space variant | 200 | 200: a different key; the real field is untouched and a later first credit is still granted (C9, C10) | (not listed) | no; see G429-3 |
| E12 writer outside billing | not serialised | not serialised | unchanged | no |
| E13 (new) a redelivery that resolves a DIFFERENT customer for the same payment | credited again | credited again (code: the key is per customer, the grant row per payment) | (not listed) | no; Note G429-7 |

**Against the READY:** every row it gives equals mine. Its table lacks E8b (G429-1), E11b (G429-3) and E13 (G429-7). It also lacks the E5 variants I added (C1-C23), and each of those holds at the head.

## Point 2: the recognition and the lock
- **Place.** The recognising read is the same retrieve that reads the balance (stripeService 247). It runs inside the lock: creditLock 68 BEGIN, 69 lock, 70 `fn()`. The update follows at 263. No other billing writer of this customer can run between the read and the update while the lock holds: the admin credit (billing.ts 817) and the debit (861) take the same lock. That is KS-1935's design, unchanged.
- **Can two deliveries for one payment both pass recognition?** No.
  - Two deliveries cannot both be inside `addCertificationCredits` for one payment. The grant row's claim is exclusive: `ON CONFLICT ... WHERE status = 'failed'` (creditGrants 45-50). The loser gets null and adds nothing (105-118).
  - After a throw the row is `failed` before the next claim can win it (126).
  - Measured, both events in flight with a window-(b) throw: credited once at the head (C12); develop credited twice.
  - My mutant M5b (the recognition read moved before the lock, an extra retrieve) dies on P0, P13a, P13b. My M5 (the balance-and-recognition read moved before the lock, same call count) survives every PR cell. It dies only on ks1935's K1b, K5, K5b, the existing lost-update cells (G429-4).
- **The lock's scope.** It is a PostgreSQL transaction-scoped advisory lock (`pg_advisory_xact_lock(hashtext($1))`, creditLock 23 and 69), taken on a connection from billing's one pool (`DATABASE_URL`, db.ts 18-30, 55-57).
  - It is database-wide, so every billing replica on the same database is serialised per customer. It is not in-memory.
  - Two customers whose `hashtext` collides are serialised together, which is harmless.
  - It is released early when its connection drops (creditLock 22, 55-64). Another writer can then interleave. That is pre-existing, and the same payment stays blocked by its grant row.
  - The multi-tenancy pools (db.ts 182-213) are not used by the lock.
- **The key and the balance in one update.** On every webhook grant path, yes: both call sites pass the grant (webhooks.ts 573, 626 → creditGrants 123 → stripeService 266). Mutants M1 and M4 die, and G11 and G12 die too.
- **A grant path that writes the balance without the key.**
  - The admin credit (billing.ts 817, no grant, 267) and the debit (292-294) write `{ certificationCredits }` only.
  - They erase the key only if Stripe REPLACES metadata on update. Stripe's docs say it merges (point 3).
  - In the fake, which merges, C1 and C2 hold at the head (22 and 13, not 27 and 18).
  - G8 and G9 (each writing the key empty) die on C1 or P14, and on C2 or P10.
  - So this is not "at least Major": the code relies on documented Stripe behaviour, which is not exercised here.

## Point 3: Stripe's behaviour the fix rests on (docs and SDK source; nothing called)

**Merge or replace (Q1, Q2):**
- https://docs.stripe.com/metadata: "This parameter uses a merge mechanism, which allows you to add new key-value pairs to an object in an update call without affecting any existing metadata."
- https://docs.stripe.com/api/customers/update: "Individual keys can be unset by posting an empty value to them. All keys can be unset by posting an empty value to `metadata`." The same page: "Any parameters not provided are left unchanged."

So a one-key update keeps the other keys, and an update with no metadata keeps the existing key, by Stripe's own documentation. **Not exercised against Stripe.**

The SDK sends `metadata: {}` as nothing at all: `stringifyRequestData({metadata:{}})` returns `""` (`node_modules/stripe/cjs/utils.js` 24-34, run by me). An owner's `PUT` with `metadata: {}` therefore cannot clear keys, and the route's zod refuses `metadata: ""` (C9: 400).

**Limits (Q3):**
- https://docs.stripe.com/api/metadata: "You can specify up to 50 keys, with key names up to 40 characters long and values up to 500 characters long. Keys and values are stored as strings and can contain any characters with one exception: you can't use square brackets ([ and ]) in keys."
- What this means for the key:
  - `lastCreditedPaymentKey` is 22 characters.
  - Its value is `pi:` or `cs:` plus a Stripe id, far under 500.
  - **The key is a NEW key on every existing customer, and that is G429-1.**
- **Case sensitivity of keys: not stated** (G429-3).

**Atomicity (Q5):** not stated on any page read. The body names it unverified; correct.

**The SDK's automatic retry (stripe 14.25.0, the installed copy):**
- `cjs/stripe.core.js` 17 `DEFAULT_TIMEOUT = 80000`; 79 `maxNetworkRetries` default 1. `stripeService.ts` 104-107 sets neither.
- `cjs/RequestSender.js` 196-203: a POST with retries gets an `Idempotency-Key: stripe-node-retry-<uuid>`. The same headers are reused on the retry (309, 322).
- 135-170 `_shouldRetry`: a connection error or timeout (no response) is retried once. So are a 409, a 5xx, or `stripe-should-retry: true`.
- https://docs.stripe.com/api/idempotent_requests: "For API v1, Stripe saves the status code and body of the first request made with a given idempotency key after endpoint execution begins. Retries with the same key return the saved response, including `500` errors."
- Consequences:
  - A retried update whose first try applied is answered with the saved result, not applied again.
  - Even if it were applied again, the update carries an ABSOLUTE balance (`String(newBalance)`, stripeService 266), so it would set the same value, not add twice.
  - Window (a) survives the SDK only when both tries fail, or when the saved answer is itself an error. The recognition then covers the NEXT delivery (P2, C3, C4).
  - Window (b), the verify read, is a GET and gets no idempotency key; the recognition covers it (P1).
- **None of this is exercised against Stripe.**

## Point 4: the key itself
- **Form:**
  - checkout: `checkoutPaymentKey` (creditGrants 80-84), which is `pi:<payment_intent>`, or `cs:<session id>` when the session carries none;
  - payment_intent: `` `pi:${paymentIntent.id}` `` (webhooks 625);
  - replay: the stored payload through the same handler (webhooks 325), so the same key.
  - The value written is the grant row's key unchanged (creditGrants 123 → stripeService 266).
- **The two events of one purchase** produce the same key when the session carries its PaymentIntent. Measured: C3 and C3b in both orders, and C23 for `async_payment_succeeded`.
  - A session whose payload has no `payment_intent` yields `cs:` while its PaymentIntent event yields `pi:`. These are two keys and two grant rows, pre-existing (the original KS-1933 T11). The head does not change it.
- **Collisions.**
  - Between kinds: the `pi:` and `cs:` prefixes differ, and the ids themselves carry Stripe's `pi_` and `cs_` prefixes. G1, a compare that drops the prefix, survives every cell for that reason; it is equivalent in practice.
  - Between customers: the field is per customer, so no collision. The grant row is per payment, so a redelivery that resolves another customer is a separate case (G429-7).
- **The owner route** (billing.ts 449-460: zod `record(string, string)` plus `refine` on `hasOwnProperty` of each reserved key; an object without `.strict()`, so unknown fields are dropped). Measured (C9), after a credit set the field to `pi:pi_c9`:
  - the exact key: 400;
  - the exact key set empty: 400;
  - `metadata: ""`: 400; `metadata: null`: 400;
  - `{"__proto__":"x","lastCreditedPaymentKey":...}`: 400;
  - `{"__proto__":{"lastCreditedPaymentKey":...}}`: 200, and the key never reaches the update;
  - duplicate `metadata` members: 200, the last one wins, no key;
  - `metadata: {}`: 200, encoded as nothing (point 3);
  - `LastCreditedPaymentKey`, `lastcreditedpaymentkey`, `LASTCREDITEDPAYMENTKEY`, a leading or trailing space, a trailing NUL, a trailing zero-width space, a Cyrillic `у`: each **200**. Each writes a key of its own spelling.
  - The field stayed `pi:pi_c9`, and the only update that ever named the exact key was the webhook credit's (`updatesNamingExactKey: 1`).
  - With a variant planted, a first credit is still granted (C10).
  - On develop every one of these was 200, and the exact key was written.
  - So no customer can set or clear the key through the owner route, **provided Stripe treats keys case- and byte-exactly**, which its docs do not state (G429-3).
  - G10 (the refine reading only the first key) survives every cell: no cell sends the key after another key (G429-4).

## Point 5: red first, re-derived (`out/suite_*.json`)
- **Whole billing suite** (load1 9.95-10.19 at 20:50Z):
  - head: 28 files, 542 tests, 542 passed;
  - arm A: 28 files, 542 tests, 533 passed, 9 failed, all in the new file: P1, P2, P3, P4 "expected 20 to be 15"; P12 "2 updates, expected 1"; P6 a one-key update; P13b three calls for one; P10 "undefined, expected pi:pi_p10"; P11 "200, expected 400";
  - develop alone: 27 files, 525 of 525.
  - Each red is an AssertionError on the credit or the call. None is a setup fault.
- **The controls are real controls**, each green on both arms:
  - P0 counts every call on the fake built with `sk_test_unit`;
  - P5 is E2, which must still credit;
  - P7 is two payments whose keys share a prefix; it kills M9;
  - P8 is reported, not asserted, and identical on both arms;
  - P9 is a customer with no key;
  - P11b is the owner writing a non-reserved key;
  - P13a is today's three calls inside BEGIN/LOCK/COMMIT;
  - P14 is the admin credit's balance-only update.
- **P10 is red on arm A for a narrower reason than its title** (Note G429-5): develop never writes the key, so P10 shows "the key is written". That a debit keeps it is a property of the fake, as P10's own title says.
- **ks488 line 180:**
  - The head's version fails on develop: called with `['cus_test_1', 50]`, expected a third argument.
  - Develop's version fails at the head: called with three arguments.
  - So the change is forced by the new argument.
  - The old assertion's intent is kept: exactly one credit call, for this customer and this amount. The added third argument pins the key `cs:cs_test_1` (that fixture's session has no PaymentIntent) and the event id.
  - The body names it with old and new.
- **Census, by program, with a positive control** (a probe in `mut` at `grantCreditsOnce`, `addCertificationCredits` and `useCertificationCredits`; the whole suite, 542 of 542 with the probe; 153 records). Positive control: the new file records 26 grants, 24 keyed credits, 1 keyless credit and 1 debit.
  - Existing files reaching `grantCreditsOnce`: ks1933-billing-one-purchase (39), ks1934 (14), ks1897 (11), ks1868-handler (7), ks488 (4) and ks1935-lock-connection (1). Each passes a MOCKED credit call that ignores the third argument.
  - Existing files reaching the REAL `addCertificationCredits`: ks1935-one-writer (16) and ks2231 (2). Both call it with no grant (direct calls and the admin route).
  - None plants `lastCreditedPaymentKey`. So the real code would credit in every case those mocks admit, and no existing test passes only because its mock admits what the real code would refuse.
  - ks1850:109 asserts the admin route's two-argument call. That is unchanged and green.

## Point 6: the mutants (`tools/mut.py`; exact-string edits, each anchor counted 1; tsc first, then the WHOLE billing suite with my attack file present, 562 tests; restored and sha256-asserted equal to the head after each; planted tsc control TS2322)

**Re-derived from the builder (all killed, the same killers as claimed):**

| mutant | killers (PR file) | also |
|---|---|---|
| M1 key not written | P1 P2 P3 P4 P6 P10 P12 P13b | C1-C6 C9 C12 C16 C23 |
| M3 recognition always true (my first shape did not compile, TS2339; reshaped `grant && grant.paymentKey.length > 0`) | 14: P0 P1-P7 P8 P9 P10 P12 P13a P13b | 14 C-cells |
| M4 key in a second update | P0 P1-P6 P12 P13a | C3 C4 C6 |
| M5b recognition read before the lock (extra retrieve) | P0 P13a P13b | ks1935 K5 K5b, ks2231 P1 |

**Mine (15):**
- **Killed (11):**
  - **G3**, the key is the event id: P3, P6, P10, plus C3, C3b, C5, C23.
  - **G5**, the recognised path throws (refuses): P1, P2, P3, P4, P12, P13b.
  - **G7**, the `grant &&` guard dropped (the admin route no-ops on a keyless customer): P14, C19, and 9 ks1935 cells plus ks2231 P1.
  - **G8**, the admin credit writes the key empty: P14, C1.
  - **G9**, the debit writes the key empty: P10, C2.
  - **G11**, the checkout site uses `cs:<session>`: P3, P6, P10, P12, plus C3, C3b.
  - **G12**, `grantCreditsOnce` passes the event id as the key: P3, P6, P10, P12, plus ks488 and C3, C3b, C5, C23.
  - **G13**, no lock for the credit: P13a, P13b, and ks1935 K1b, K5, K5b, K6, K7, R1.
  - **G14**, the recognised path still sends a zero-credit update: P1, P2, P3, P4, P12, P13b.
  - **G15**, the reserved name case-shifted: P11, C9.
  - **M5**, my form: the balance read moved before the lock, same call count. No PR cell kills it; ks1935 K1b, K5 and K5b do.
- **Survived every suite (4)** (G429-4):
  - **G1**, a compare without the `pi:`/`cs:` prefix. Equivalent in practice: Stripe ids carry their own prefixes.
  - **G4**, the recognised path returns balance plus credits; **G6**, it returns 0. The returned balance only reaches a log line (webhooks 581, 634): equivalent at every answer and every write.
  - **G10**, the reserved check reads only the first metadata key. The code at the head is right. No cell sends the key after another key.

## Point 7: every wait on the path
The change adds no call, await, query, lock or retry. Read in the diff: the recognised branch RETURNS before two Stripe calls, and the other branch changes only the update's argument. It relies on these waits, each pre-existing:

| wait | bound | fails | never returns |
|---|---|---|---|
| event claim INSERT (webhooks 70-78) | pool connect 5 s (db.ts 29); none on the statement | 503 (205-211) | the webhook's answer is held without bound |
| grant claim and READ_GRANT (creditGrants 102, 106) | as above | throw, 500, event claim released | held without bound |
| BEGIN and `pg_advisory_xact_lock` (creditLock 68-69) | none | ROLLBACK, row failed, 500 | **held without bound**, measured on both arms: with a holder that never lets go, no answer at 2.5 s, 0 Stripe calls during the hold; freed, it completes once (C13) |
| retrieve (247), the recognising read | SDK 80 s per try (stripe.core.js 17), one retry after a 0.5-2 s sleep (RequestSender 171-187), a socket timeout (NodeHttpClient.js 46) | throw, row failed, 500: E2, credited by the next delivery | bounded by the SDK timeout, about 2 × 80 s plus the sleep |
| update (263) | as above, with one idempotency key | E2 or E3, as the table | as above |
| verify retrieve (270) | as above | E3 window (b), covered by the recognition | as above |
| COMMIT (81) | none | logged, not thrown (82-85) | held without bound |
| MARK_FAILED, MARK_GRANTED (126, 138) | pool connect 5 s | logged | held without bound |
| finaliseEvent, releaseClaim (webhooks 101, 129) | as above | logged, never thrown | the 200 or 500 is held |

No `statement_timeout`, `lock_timeout`, `query_timeout` or `idle_in_transaction` exists in billing's or `packages/shared`'s sources (`git grep` 0; control `connectionTimeoutMillis` 1 in db.ts). The builder's W1, W3, W5 and W9-W12 equal these and are filed under its FINDINGS FOR TICKETS. **No wait is added or lengthened by this change.** A recognised delivery holds the lock for one Stripe call instead of three. G429-6 records the unbounded ones.

## Point 8: the PR body and the fragments, sentence by sentence
Body: raw JSON (`out/pr_start_body.md`, 150 lines, byte-equal at the end). Both fragments read whole at the head.
- **Title:** "Refs KS-1933: ..." uses Refs, with no closing word. At-signs in the title and body: 0, and none in either fragment's changed line. No person is named ("the option he chose", "the coordinator's answers ... not the owner's"). Line 1 is the Linear URL.
- **What this changes (5-9): true.**
  - The two windows, the three next-delivery kinds, "a purchase of 5 on a balance of 10 ends at 20" (measured).
  - "one warn" (P12).
  - The key's form and visibility.
- **Ruling (13-14):** the card's id, choice, time, label and detail match `decision_queue.sh show`. U1-U6 are called the coordinator's answers. True.
- **The change, per site (18-32): every line number checked true at the head.**
  - stripeService: 26-33, 238-242, 246-249 (247 the retrieve), 253-260, 263-268, 270, 279-300, and the uncalled pair at 603 and 616. `git grep` finds only their definitions.
  - creditGrants: 26-35, 100, 123.
  - webhooks: 573, 626.
  - billing.ts: 113-118, and the 400 message at 457.
  - creditLock: 69 and 70.
  - "No other billing writer of this customer's balance runs between that read and the update": true while the lock is held (point 2). "One Stripe call instead of three": P13b.
  - "an export missing from such a mock throws when it is read": consistent with vitest's factory mocks. Not run by me.
- **The event table (36-50):** every row equals my measurement.
  - **E8, "a customer with no key yet: +N and the key written", is overstated.** For a customer already at Stripe's 50-key limit, the head refuses that credit (G429-1, G429-2).
- **Not covered (54-58):**
  - **E6b is stated plainly**, in one sentence, with P8's line, which I re-derived on both arms. True.
  - E9: true (creditGrants 33-35). E12: true (creditLock 12).
  - "Stripe's own behaviour is not verified here" is true and honestly marked. "the key and value limits" are named as unverified. **The CONSEQUENCE of the limit for this change is not stated** (G429-2).
  - "Today's code already assumes a balance-only update keeps the other keys": true as evidence about the code. `createCustomer` writes `userId` and `tenantId` (stripeService 146-148). The owner check reads them back (billing.ts 137, 140; checkoutBuyer.ts 49, 51) after credits whose updates send only the balance.
  - "No test and no run touched Stripe": consistent with every file I read and ran.
- **Still owed (62-63):** true as a statement of the record.
- **Test Evidence (67-136): every figure I re-ran is equal.**
  - Touched; the suite figures; tsc; eslint; fragments; P8.
  - Red first: the 9 names and their reasons. The 8 controls.
  - The changed expectation, old and new.
  - "the other mocks of the credit call ignore a third argument": true by my census.
  - The mutants: M1, M3, M4 and M5 re-derived. **"Survivors: none" is true of its 11**; my G1, G4, G6 and G10 survive (G429-4).
  - The no-Stripe proof: the env count is re-derived; P0 is green.
  - The hook verdict is quoted with "This is NOT a pass".
  - Leg 16 is re-derived, line for line.
  - NOT run: complete for what the builder ran; the type-check of billing's test files is named.
  - Migrations and config: none (0 diff lines).
- **What a gate should attack:** answered in points 2-4.
- **Cheat fragment:** "no longer credited again by the next delivery ..., except when another payment of the same customer was credited in between: only the last key is kept". True for E5 and E6b. It misses the 50-key refusal (G429-2). Its "Not measured here" line still names "the real Stripe service and its retry behaviour": true.
- **Flow fragment:** the same sentence, plus "a row left `granting` ... needs a manual check", which stays true. It has the same omission.

## Point 9: the unchanged guarantees
- **Diff by path:** exactly the eight files; no migration; nothing outside billing and the two fragments. Every changed product line is accounted for:
  - stripeService: 27-33 (the constant), 235-242 (the JSDoc and signature), 250-260 (the recognition), 264-267 (the update's metadata).
  - creditGrants: 26-35 (the comment), 100 (the type), 123 (the argument).
  - webhooks: 573, 626.
  - billing.ts: 113-118.
  - `useCertificationCredits`, the admin route, `checkoutCustomer`, the paid check, the event claim and `creditLock.ts` are byte-unchanged (diff).
- **The admin credit and debit answers:** unchanged. P14 (the same params), ks1850's B-cells (`toHaveBeenCalledWith('cus_ks1850', 5)` and its 200 body), ks2231 and ks1935 are all green at the head. C19 shows E2 → admin credit → redelivery equal on both arms (22).
- **Billing `tsc --noEmit -p tsconfig.json`:** rc 0, 0 lines, at the head and on develop. Control: a planted file gives TS2322 rc 2.
- **eslint** on the six files, from `services/billing`:
  - head and arm A: 0 errors, 0 warnings on five files;
  - `stripeService.ts`: 2 `no-unused-vars` warnings on both arms (head 164 and 573; develop 156 and 545: the same two symbols, shifted 8 and 28 lines by the added lines);
  - develop: the same on its four existing files.
  - Planted control: 1 warning.
- **`node scripts/docs-fragments.mjs check`:** rc 0, `OK`, at the head and on develop. The 2 ADVISORY lines are byte-identical (diff). Counts: flow 117 legacy + 324 new, cheat 112 legacy + 324 new.
- **Leg 16** (`bash scripts/preflight/test-types-ratchet.sh` from the head's `Blockchain/Dev`, 18 s): auth 41/41, api-gateway 15/15, the other four 0/0, each 0 new and 0 stale; "OK — 6 service(s) type-check against their baseline." Identical to the builder's.
- **Hook legs 3, 4 and 8** (`preflight.sh` 347, 369, 553):
  - leg 3 sends UNAUTHENTICATED requests to bearer-authed operations;
  - leg 4 checks that each spec path routes;
  - leg 8 compares the two served spec files.
  - None reaches a signed webhook or a credit, so none could have exercised this change.
- **The builder's declared deviations:**
  - `scripts/audit/node_modules` clone-copied: it feeds the audit legs (5-7), not any billing test.
  - One `cd /`: it changed no tree.
  - Neither affects what was tested.

## E6b, for Wednesday and Kam (what the code does today; no recommendation)
With one "last key" field the customer remembers only the most recent payment credited. The open sequence:
1. Payment A's update is applied by Stripe and the call then fails.
2. Before A is delivered again, the same customer's payment B is credited cleanly, so the field now holds B.
3. A's next delivery does not match and is credited a second time.

Measured identically on develop and at the head: 23 where 18 is right (P8, C11). The sequence needs a failure at one exact moment and a second purchase by the same customer before Stripe's redelivery; how often either happens is unmeasured.

A later short-list round (card `secuura-ks1933-second-payment-between-one-key-or-short-list-1130`, the option he chose: "Remember the last few payments (a short list)") would change:
- what the field holds: a list in one metadata value, at most 500 characters by Stripe's docs. A key is `pi:`/`cs:` plus an id;
- the compare at stripeService 253: membership instead of equality;
- the update at 266: the new key prepended and the list trimmed to its cap;
- new cells: E6b asserted, a list at its cap, a key that fell off it, a value at the character limit.

The owner route's reservation and the 50-key point (G429-1) apply to it unchanged.

## Findings

### G429-1 (Blocker by the commission's rule; introduced): a customer already holding 50 metadata keys is refused every webhook credit
- **Found:**
  - `services/stripeService.ts` 265-267: with a grant, the update ADDS `lastCreditedPaymentKey`. That is a new key on every customer that has not been credited since this change.
  - Stripe's docs: "You can specify up to 50 keys" (https://docs.stripe.com/api/metadata). Develop's update sends only `certificationCredits`, which `createCustomer` writes at creation (stripeService 147), so it never adds a key.
  - `PUT /customers/:id` (billing.ts 449-468) accepts any number of non-reserved keys from the customer's owner or a platform administrator.
- **Tested**, in a fake that enforces the documented limit and refuses an update that would exceed it without applying it (`atk` C7, C8, C8o, C8b; both arms):
  - **C7**, a customer holding 50 keys: head 500, 500, replay 500, balance unchanged (10), row `failed`. Develop 200, 200, 200, credited once (15).
  - **C8**, a platform principal PUTs 48 keys (200, 50 keys on the customer), then a payment: head 500 twice, row `failed`. Develop 200, credited.
  - **C8o**, the same PUT by role OWNER (the customer recorded as theirs): 200, then head 500. Develop 200, credited.
  - **C8b, control**: 47 own keys, one slot free: credited on both arms.
  - The admin credit still works at the head (balance only), so the refused credit can be granted by hand.
- **Reach:**
  - A customer who has written 47 or more keys of their own through the owner route, or any customer already at 50 keys in Stripe. That count is unmeasured: no Stripe read.
  - Every webhook delivery and admin replay for that customer then fails until someone intervenes. Stripe retries a 5xx for days.
  - It rests on Stripe enforcing its documented limit as a refusal. That is not exercised against Stripe.
- **Smallest change:**
  - In `PUT /customers/:id`, refuse (400, before Stripe) a metadata write that would leave the customer with more than 49 keys while `lastCreditedPaymentKey` is absent, counting the found customer's keys plus the body's non-empty new keys. Alternatively, refuse more than a fixed number of owner keys.
  - One cell at the route, and C7/C8 as cells.
  - The body and both fragments name the residue: a customer already at 50 keys before the deploy (unmeasured) is refused until a key is freed.
  - Another way: write the key at `createCustomer`. That leaves existing customers to the same residue.

### G429-2 (Medium; the body and both fragments): the 50-key consequence is not stated, and E8 is overstated
- **Found:** body line 46, "E8 a customer with no key yet | +N | +N and the key written". Body line 57 names "the key and value limits" as unverified, but not that the change can refuse a credit because of them. The cheat and flow fragments say the same by omission.
- **Smallest change:** one sentence under "Not covered", or none once G429-1 is answered; E8 qualified; the fragments' residual sentence extended.

### G429-3 (Low; hardening): the owner route reserves the exact spelling only
- **Found:** billing.ts 456, `hasOwnProperty` per reserved name. Measured (C9): the key with different case, a leading or trailing space, a trailing NUL, a zero-width space or a Cyrillic letter is accepted (200) and written as its own key. At the head the real field is untouched, and a later first credit is still granted (C10). Stripe's docs do not state that metadata keys are case-sensitive or byte-exact. If Stripe folded case or trimmed keys, an owner could set the field, which would be a Blocker by the commission's rule. Not exercised against Stripe. The three older reserved keys have the same shape (pre-existing).
- **Smallest change:** compare each body key after trim, lowercase and removing non-printing characters against the reserved names; one cell over the variants.

### G429-4 (Low; tests only): unpinned shapes
- G10 (the reserved check reads only the first key) survives every suite. G4 and G6 (the recognised path's returned balance) are equivalent at every answer. G1 is equivalent in practice. My M5 (the balance read before the lock, same call count) dies only on ks1935 cells, not on any cell of this PR.
- **Ask:**
  - a P11 variant sending `{ note: 'x', lastCreditedPaymentKey: ... }`;
  - an assertion on the recognised path's returned balance (for example the `Bundle purchase details` log's `newBalance`, or a replay's answer);
  - optionally a P13 variant whose fake changes the balance between a pre-lock read and the in-lock read.

### G429-5 (Note): P10 on arm A
- It is red because develop never writes the key. "A debit leaves the key in place" is a property of the fake, as its title says.

### G429-6 (Major, pre-existing, NOT introduced; does not count against this head): waits that hold the webhook's answer without bound
- `pg_advisory_xact_lock` (creditLock 69), COMMIT (81) and every grant or event SQL statement (db.ts 46-52 via `queryWithTenantGuc`) have no statement or lock timeout.
- Measured: a lock holder that never lets go keeps the webhook unanswered on both arms (C13).
- The change neither adds nor lengthens any of them, and the recognised path is shorter. The builder filed them (W1, W3, W5, W9-W12) under FINDINGS FOR TICKETS.

### G429-7 (Note; pre-existing): the recognition is per customer, the grant row per payment
- If a redelivery of a payment resolves a DIFFERENT customer than its applied-then-failed first delivery, that customer is credited again. That can happen through the KS-1897 email path (webhooks 503-529) when the buyer's set of customers changes between deliveries. Develop does the same. Read from code, not run.

### G429-8 (Note; U2 as ruled)
- A recognised delivery reports `creditsAdded: 5` while adding none. That includes an admin replay's answer and its `credits_added` (C15). The sum over the purchase's events stays N (P12).

### G429-9 (Note): the SDK retry
- The update is retried once on a timeout or connection error under one idempotency key. Stripe documents replaying the saved response, and the update carries an absolute balance. Point 3 has the sources. Not exercised against Stripe.

### G429-10 (Note; pre-existing, builder named)
- `createCustomer` spreads the caller's metadata after `userId` and `certificationCredits` (stripeService 145-149), so a caller could set any key at creation, the new one included. The only caller passes `tenantId` alone (billing.ts 323-328).

### G429-11 (Note): the lock
- It is database-wide, so it holds across billing replicas on one database. It is released early if its connection drops mid-hold (creditLock 55-64). That is pre-existing, and the same payment stays blocked by its grant row.

## NOT TESTED
- Any Stripe account, live or test: the merge, limit, case and idempotency behaviour come from Stripe's public docs and the SDK source, never exercised.
- Real SQL: no database; the lock and the grant-row statements run in the PR's fake `db`. Two real billing replicas.
- Any box, deploy, gateway, real JWT, billing's `index.ts`, the systemTest suites, the four platform suites, the pre-push hook (I pushed nothing) and preflight legs 3, 4 and 8.
- A type-check of billing's test files: no config exists, and leg 16 does not cover billing.
- The builder's M2 and M6a-M10: my G3, G5, G11, G12, G14 and G15 cover their ground.
- G429-7 by a cell: read from code.
- KS-1933 on Linear (not read).
- The SDK's real retry against a network: read from source.

## Process disclosures
- **Files:** I wrote only under this gate folder (`_work/`) and /private/tmp/g429. The builder's trees, its record, the vault and other gates' folders were only read. My attack file is untracked in `_work/atk` and `_work/atkA` and in `_work/tools/src`. `mut` is restored to the head's bytes (sha256) with no untracked file left: the attack file was moved out for the census run, and a tsc control file and an eslint control file were moved to /private/tmp/g429 by `mv -n`.
- **GitHub:** read-only as kksecura (`gh auth status`). PR reads as raw JSON through urllib at 20:43:33Z and 20:59:17Z. One read-only `git fetch` of `develop` into my clone.
- **Slips, each named:**
  - My first M3 shape did not compile (TS2339) and was reshaped; my first patch script failed on an anchor before writing anything.
  - My first attack runs captured no console lines (the JSON reporter alone); I re-ran with the default reporter added. The cells and results are unchanged.
  - C12's two concurrent deliveries swap which one answers 500 between runs. The final balance (15 at the head) is the same in every run.
  - One shell probe carried a stray `head -0` (error printed, nothing else affected).
- No process of mine is left running (vitest count 0).
