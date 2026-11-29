Two commits on `29a0a1ff`, three paths. `backend/server.js` gains 23 lines and loses none. One new test file is added. `scripts/verify-expected-counts.json` moves by 52 tests and 1 suite (6668 / 424 to 6720 / 425). No other file, workflow or dependency is changed, and nothing is deployed.

## The defect
Many handlers in `backend/server.js` read their fields with a one-line destructure of `req.body`, with no check before it. Express 5 leaves the body `undefined` when no parser read it. That happens with a content type no parser reads (`application/merge-patch+json`, `application/vnd.api+json`, `text/plain`) and with no content type and no body. The destructure then throws, and the route answers 500.

## How the change was decided: a census first
The unchanged server was booted through the shared test harness in two shapes: the open-access window, and an enforced deployment with an administrator and a viewer. Each of the 31 one-line `req.body` destructures was sent five shapes in three modes (465 requests): the four unparsed shapes and a parsed empty object `{}`. The status, the answer and whether `settings.json` changed were recorded for each.
- 23 handlers answered 500 to an unparsed body in at least one mode. Each gets ONE line directly above its read:
  `if (!isPlainRequestObject(req.body)) return res.status(400).json(<answer>); // RD-1010: ...`
  The answer is what the same route gives `{}` when that is a 400 that changes nothing (15 routes). Otherwise it is the fixed `{ error: 'A JSON object body is required' }` (8 routes, where `{}` answers 200 or 404).
- Every read line is the line main had, byte for byte. Each answer is a constant: no request value, error text or path is sent back.
- The check runs inside the handler, after every gate that ran before the read. That covers the global sign-in gate and CSRF middleware, the route's administrator check, and the setup-mode administrator gate. A caller that was refused 401 or 403 before is still refused the same way: an unauthenticated caller on an enforced deployment reads 401 on every one of these routes before and after the change.
- Already below 500 and left alone: the user add route, the chat stream route, the Log Analytics setup route and the business hours route (each already checked its body), and the Log Analytics query route.

The 23 changed handlers (22 paths): POST `/api/auth/login`, PUT `/api/auth/users/:email`, POST `/api/auth/entra-config`, POST `/api/auth/verify-group`, POST `/api/setup/column-mapping` (both handlers), POST `/api/setup/configure`, `/api/setup/domain`, `/api/setup/ai-model`, `/api/setup/ai-config`, `/api/setup/data-sources`, POST `/api/models/switch`, `/api/validate-quick-question`, `/api/settings/cost-centers`, `/api/settings/user-assignments`, `/batch`, `/bulk`, `/api/risk-conditions/:id/execute`, `/api/settings/costs`, `/api/printers`, `/api/learning/learn`, `/api/learning/update-printers`, `/api/learning/confirm-clarification`.

## Left as they are (still 500 for an unparsed body)
- POST `/api/chat`: an existing cell holds its 500 and its constant text for such a body. Changing it needs that cell changed by its owner.
- POST `/api/validate-condition`: its 500 comes from the input validation middleware in `backend/validators.js`, which runs before the handler, so a check inside the handler cannot reach it.

## Cells (generated from the census, `__tests__/rd1010-unparsed-body-handlers.test.js`, 52 tests)
- U01 to U23: each changed route, in every mode in which it answered 500 and with every unparsed shape, answers 400 with its planned answer and changes no setting.
- N01 to N23: each changed route answers a parsed empty object with the status it answered before, in every mode.
- S01 to S05: the five routes that already answered below 500 still do, in every mode and shape.
- C1: each refusal sits directly above its read, as often as planned. RD-1007's block refusal still occurs once, and the shared check is defined once.
- Measured: every U cell and C1 read red before the change and green after. With one guard left out (three such copies), exactly that route's U cell and C1 read red.

## Verification
The full verify passes: 6720 tests in 425 suites, once as the update run that wrote the counts and once as a plain run at the committed pair. A local code-scanning comparison of the base and the head reads 29 results at each, with no new and no kept alert.

## Choices made by the coordinator, not by the product owner
- RD-1010 alone in this change; the related SCIM audit gap is a separate change.
- A census over HTTP decides which handlers change. The test file is generated from it.
- The one-line form of the check (as on the chat stream route), not the block form, so the block text counted by an existing cell stays at one.
- The answer is the route's own `{}` 400 where that is clean, else the fixed text.
- POST `/api/chat` and POST `/api/validate-condition` are excluded, for the reasons above.
- The census and the cells include a signed-in viewer.

## Named limits (nothing is refused for these)
- **A JSON array body is now answered 400 on the changed routes.** The shared check accepts only a plain object. Before this change an array was served on some of them: an administrator's `[]` was saved by the Entra configuration, AI configuration, cost centre, user assignment and cost settings routes (200; on the AI configuration route it changed a stored setting), and the user update and risk run routes answered 404. The product's own pages send objects to all of these routes.
- POST `/api/log-analytics/query` reads as below 500 only because the test server has no Log Analytics client: the route answers 400 "not initialized" before its read. With a configured client an unparsed body would reach the read. It is not changed here.
- Thirteen of the changed handlers let a signed-in viewer reach the body read with no role check ahead of it. A viewer's unparsed body now gets the constant 400 instead of a 500. The missing role checks are outside this change.
- The second POST `/api/setup/column-mapping` handler is never reached (the first one answers every request), so its new line is held by the source-text cell only.
- Malformed JSON (a parser refusal), JSON scalars, bodies over the parser's size limit, and the production setting were not part of the census.
- The cells and both verifies ran on a Mac. The hosted `build` job of this pull request is the first run on a real Linux machine.

## Reviewed
An independent review re-derived the change from main's `server.js`, re-derived every decision from the census, compared the generated cells with the plan, and probed two shapes the census did not hold: an unauthenticated caller on an enforced deployment, and a JSON array body.

## Deploy
None. The merge touches `__tests__/`, `backend/` and `scripts/`, which the Deploy demo workflow does not ignore, so a run starts on the push. Its jobs are expected to read skipped because the switch variable is not set.
