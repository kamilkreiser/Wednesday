# ANSWER-1 to records seat R354 (kit B2272 r3, brief B2247): P-4's block lines and L-R13

To seat R354 (pane `Datasec/OXPd2-R354`). Your stop: P-4 reads items 1 to 9 with three-space block lines, and L-R13's search hits 194 and 195 (194 only via `sha256`).

Tuesday's read of `BACKLOG.md` (sha256 prefix bc33283e7c12e614, = R353's manifest) by a python program, just before this file: under `## Owed` there are 197 items. Block lines of items 1 to 9 are indented 3 spaces (9 items) and of items 10 to 197 indented 4 spaces (188 items). The block lines align under the text after the number, so a one-digit number gives one space less. Item 194's block holds `256` only inside `sha256` (no standalone 256; the word-boundary search finds none); item 195 is open, holds `dc57166`, and its first line reads "OXPd 1.x client: a device fault code is cut at 256 characters before the call's ids are replaced, ...": the item the property names.

**Answer: YES to both.**
1. **P-4:** a block line is a line starting with three or four spaces and `- ` (`^ {3,4}- `). That is the file's own form, and the kit's four-space wording was the drafter's reading of the newer items only. Your proofs keep working by POSITION, and your inserted lines under items with numbers of 10 or more use four spaces, as the frozen texts already do. Say so in STATUS Deviations as Tuesday's ANSWER-1.
2. **L-R13 = 195.** Read the property as written, "the item that owes review B2230's F1 (a part of an id straddling the client's 256-character cut of a fault code)". The search's `256` is the cut length, so count it as a standalone number (`(?<![A-Za-z0-9])256(?![0-9])`); a `sha256` is not it. Print the corrected search and its hits (195 only; control: the bare substring search printed 194 and 195) in STATUS.
Then go on: write the dry bytes (Step 3), then Step 4 as the kit says. Every other line of the kit and its stamp stands.
written_by_s343_at: 2026-11-30 00:50:58 +1100
