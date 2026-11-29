## BLUF
The hint under the "Explanation / business justification" box on a control's decision form said "Required for a custom value or an exclusion." under every decision, while the box's label (correctly) asks for nothing when a secret field's value is supplied locally. The hint now reads "Required for an exclusion, or for a custom value that is not a local value.", which is true for every decision and agrees with the label. Words only; no logic, no data, no content release, nothing deploys.

## What changes (two files, 262 lines added, 1 removed)
- `apps/web/src/screens/ControlDetail.tsx`: the one hint sentence (line 767). The character count after it, the label, the predicate and the error message (`model.ts`) are unchanged.
- `apps/web/src/screens/w2/b2303-justification-hint-dom.test.tsx` (new, five tests): mounts the real screen in the project's minimal DOM and reads the box's label and its hint together for no decision, an exclusion, a custom value, and a secret field's local value; a fifth test checks that the character count follows the box.

## Test results (CI image, no network)
- New file over the unchanged screen: 4 failed, 1 passed (the four hint tests red, the count guard green). With the change: 5 passed.
- Mutants: the old hint, the word "not" dropped, the count dropped, the label never saying required: each turns the new file red; the unmutated head is green.
- Workspace project: 3046 passed, 2 failed (base 3041 passed, the same 2 failed: the two citation rows that read the withheld SOW text); test names lost 0, the 5 added all in the new file. Renderers project unchanged (296 passed, 1 skipped). Lint, format check, typecheck, build and content check pass. No secret found.
- Both `CONTENT_HASH` files are byte-identical to main.
- Hosted checks: read at landing.

## Status
Words-only fix on one screen; not a content release. No release, no deploy.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
