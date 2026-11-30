## Why

The Home screen e2e asserted the page head's `align-items` as the exact string `flex-end`. A newer Chrome (158) reports a specified `flex-end` as `flow-end` in computed style. The layout is the same, but the check read red on an unchanged page and an unchanged stylesheet (six rows: three roles at 1440 and 390).

## What changed

One test file, `web/e2e/b46-home.spec.ts` (+8 -1):

- The keyword check accepts `flex-end` or `flow-end`. `flex-start`, `center`, `stretch`, `baseline` and `end` still fail.
- At 1440 px it also asserts what the keyword means: the title block and the buttons end on one bottom edge (under 0.5 px apart).

## Proof (local, Chrome 158.0.8127.38, Playwright 1.63.0)

- Base: the six rows fail with `Expected: "flex-end"`, `Received: "flow-end"`; whole stub run 6 failed / 255 passed / 17 skipped.
- Head: the six rows pass; whole stub run 261 passed / 17 skipped / 0 failed; eslint clean; vitest 149 files / 1750 tests pass.
- Planted wrong layouts (flex-start, center, stretch, baseline, end) each fail all six rows. With the keyword check removed, the geometry check alone still fails flex-start and center at 1440.

## Scope

No product file changes: the stylesheet is untouched and no customer-visible text changes. Nothing is deployed. The hosted `web` job result is what this PR run shows.
