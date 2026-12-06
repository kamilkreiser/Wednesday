# VERDICT B2732, subject N222: RD-1081 and RD-1062, branch b2724a/feedback-list-text-and-scim-note, round 1 of 2

I found no stored feedback value that still reaches the admin page as markup or as a script link, and the SCIM panel's behaviour is unchanged. One clause of the new reload warning is untrue in one state (Minor, the seat's own C-6), which does not block landing; my own jest run is NOT RUN, so the test results below are the seat's raw files, read by program.

Subject re-measured at GitHub: head `3633cd3f04b438c0518c5610dee715d7da8c291e`, base and merge base `acf8d1662aab9c84fe43f4d34fda640fee7bbb83`, 2 ahead, 0 behind, 5 files (11/4, 4/0, 137/0, 179/0, 3/3). Main had not moved at 09:01:27.

## Findings
- **M-1 (Minor), `static/js/entra-provisioning-ui.js` 390.** The warning ends "a token already stored stays in use." It shows whenever a token has just been generated, whatever method is stored. If the stored method is Off or Graph and an old SCIM token is left over, nothing uses that token: the SCIM endpoint answers 404 unless the stored mode is scim (`backend/services/scimProvisioning.js` 170). An administrator switching to SCIM is then told that an idle token is working. Nothing is lost or exposed, and the rest of the warning is true. Known by reading source; no cell covers this state. The seat's wording, "a token already stored is not changed", is true in all three states. Land and ticket it, or fix it first: Tuesday's choice.
- **I-1 (Info), `static/js/feedback-admin.js` 71-73, 90, 121.** The type and id are still written raw, as the ticket says for the type. I found no writer that can store a bad one: create accepts only three exact type strings (`backend/routes/feedback.js`), PATCH cannot change the type, the server numbers the id, and the automatic item uses `bug`. A hand-edited or restored store is outside that.
- **I-2 (Info), older than the change, `static/js/feedback-admin.js` 96-99.** Create stores `page_url` without a type check. A signed-in user can send an object such as `{"toString":1,"valueOf":1}`; `showDetail` then throws, at base and at head alike. It throws after `selectedId` is set and before the status, priority and notes fields are filled, so Save would write the previously shown item's values to this one. The throw was run; the Save effect is a reading. Worth a ticket.
- **I-3 (Info), `static/js/feedback-admin.js` 93.** Some addresses that were links are now text: `localhost:3001/x`, `ftp:`, `mailto:`, `file:`, and a malformed `http://`. The first was never a working link. The product's own widget sends `window.location.href`, so ordinary items are unaffected. A link to another site (`https://...` or `//host`) is still allowed, as the ticket asks.

## Answers
8. **RD-1081.** My own census of the head (`N222-feedback-probe.txt`) finds 31 interpolations against 30 at base, the same numbers as the seat's program. Every stored value written through `innerHTML` is escaped, or is a type or id (I-1), a formatted date or a count. The creator, description and file name use `textContent` or DOM properties.
   - **Link guard.** I tried 48 named values: case, leading space and control characters, tab, CR and LF inside the scheme, NUL, entity text, full-width letters, nested schemes, `blob:`, `data:`, relative and scheme-relative addresses, arrays and objects. None that a browser would read as a script address became a link. Values such as `java<NUL>script:` or an entity-encoded colon do become links, but they resolve to a path on this site.
   - **Fuzz.** 300,000 built strings, each re-parsed as the HTML parser would leave it: 0 non-web links at the head. The control fired: 33,892 at base.
   - **Ordinary values.** All 11 known labels give a byte-identical row. A missing value still reads "undefined" or "null" as before, with a shorter class that no style uses.
9. **RD-1062**, read against the save route and the validator:

| state | what the panel says | true? |
|---|---|---|
| SCIM stored with a token | a save that changes only mappings or other settings keeps the token | Yes: the page sends no token, the route keeps the stored one (route 454; validator `keepStored`) |
| generated, not saved | lost on reload, nothing new stored | Yes: generate writes nothing, and the token is in page memory only |
| generated, SCIM token already stored | the stored one stays in use | Yes |
| generated, left-over token under another method | the stored one stays in use | **No: M-1** |
| generated, none stored | the clause refers to nothing | Harmless |
| no token, refused save, or failed load | no kept-token note | Correct |

   Behaviour is unchanged: the diff adds display elements only. The ruling's two texts are present and pinned. I read the ruling as the kit quotes it; its card id was not in my inputs.
10. **Questions 4 to 7 for this subject.**
   - **Q4.** The raw lane log has 28 judge PASS lines. All 16 red cells (6 at base; M1 to M4 and M6 to M8 one each; M5 three) are `expect` failures on the intended value, with no time-out or load error (`N222-mutant-failures.txt`). M1 to M3: the planted image element appears. M4: a link appears. M5: `constructor` reads as a label. M6 and M7: the text is empty. M8: the note shows where it is untrue. The other control cells were never turned red by a mutant; by reading, each can fail. The RD-1062 K cells use a stubbed server, so they prove what the page sends, not what is kept; the landed RD-455 cells T1 to T5 cover the server half.
   - **Q5.** Both raw verify logs read 7006 of 7006 in 457 suites with `VERDICT: PASS` (lines 27868 and 27417); the plain log has 457 PASS suite lines, 0 FAIL, and neither log has EADDRINUSE. No existing test file is changed.
   - **Q6.** Nothing unordered: all four product and test blobs equal the kit's frozen hashes, and the counts file moved only in its three fields.
   - **Q7.** PRIOR WORK is true where checked: over 299 pull requests RD-1081 and RD-1062 are named by 0 (control RD-1014: 7), and the five commits it cites exist with the subjects it gives.
11. **Both landing.** The only shared path is the counts file, and both branches change the same three lines, so the second to land will conflict there. After both land it must read **7057 tests and 458 suites** (6992 + 51 + 14; 455 + 1 + 2). That is arithmetic: the second lander regenerates it with the project's own command. I found no other clash: N223's caller check reads `static/` for four route names, and N222 adds none. The combined tree is NOT RUN.

## FOUND
0 Blocker, 0 Major, 1 Minor, 3 Info.

## TESTED
- By me: the diff, both test files and `feedback-admin.js` read whole; the panel, save route, validator, SCIM mode gate and feedback routes read; the shipped list and detail functions run in plain node at base and head; all red messages; both verify logs; the GitHub reads.
- Read from the seat's output, not repeated: the lane, both whole-suite runs, local CodeQL (kept 0, new 0, rc 0), gitleaks.
- **NOT RUN by me:** jest, in any form (reason in VERDICT-N223.md). My probe uses a small stand-in for the DOM and Node's URL parser, not a browser.
- **NOT YET RUN:** the hosted build and hosted CodeQL (no pull request). The one hosted check on the head, `audit-production-deps`, reads success.
- Not tested by anyone: real Linux, a real browser, a real Entra job, real stored feedback, and the M-1 state on a running server.

## HOW
Git read verbs and GitHub GET only. Programs `probe222.js`, `fails.py` and `prcount.py` are in `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/g2732/`. The head was read from the seat's clean worktree at `3633cd3f`; the base file's blob is `49a2e31c`.

GATE B2732-N222: GO WITH FINDINGS
