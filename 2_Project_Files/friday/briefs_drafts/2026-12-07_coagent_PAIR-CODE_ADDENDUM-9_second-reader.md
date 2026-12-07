# PAIR-CODE, ADDENDUM-9: corrections to ADDENDUM-8 from its second reader

From Friday. For the PAIR-CODE seat only. A second reader laid ADDENDUM-8 against your brief, the verdict, your STATUS and the code, and found seven faults in Friday's order. Its file, read whole by Friday: `/Volumes/Laptop-DEV/FRIDAY/2_Project_Files/friday/briefs_drafts/2026-12-07_coagent_PAIR-CODE_ADDENDUM-8_second-reader_findings.md`. Its readings are one reader's and UNVERIFIED by Friday: where the code or your brief says otherwise, say so in STATUS and do what they support. The faults are Friday's; nothing you have done so far is wrong by them. Where you already did a step the old way, do not redo it unless a line below says so: say in STATUS what you did.

## Withdrawn BY NAME, for this round only
- Brief section 3's "if `origin/main` moves, do not merge it in" and ADDENDUM-4's "Do not merge main in this round". ADDENDUM-8's sentence "Your brief and ADDENDA 1 to 7 still bind" stands for everything else.
- ADDENDUM-8 ruling 3's wording for N-4, "can run once more at another address". Replaced below.

## Corrections
1. **Ruling 5, the merge:** merge the COMMIT `f3900ec28af9ea481ef8123a842ca453dc4878d8` by its sha. If `git ls-remote origin main` shows another sha by then, merge f3900ec all the same, write the newer sha in STATUS, and do not merge the newer one.
2. **The brief's scope invariant after the merge:** the section 5 check becomes `git diff --name-only f3900ec...HEAD` within your owned paths (the same list as R2); the protected values are taken at f3900ec. The root `Cargo.toml` and `apps/**` differ from `33b6c12` by the merge alone: show that, do not treat it as a breach.
3. **Ruling 7, the closed list:** it is the list for files IN THE REPO. Outside the repo you write your STATUS and the one append to `1_Project_Definition/CLARIFICATIONS.md` (ruling 8; your brief's point 13 allows it). The reader saw the append already made as C-42: name the C-number in STATUS; no more is needed there.
4. **Ruling 5, BACKLOG:** besides the main-prefix check, prove your own appends survived: the result's bytes after main's length equal, byte for byte, the lane's appended part (everything in your pre-merge BACKLOG after the base's length, with this round's new entries). By program; show the command and its result.
5. **N-2 in every place that holds it:** besides `docs/DAEMON.md`, append ONE BACKLOG line that corrects the screen words to N-2's sense (a code whose pairing ran and failed is dead; a try that ended before any pake may be repeated), and restate the screen words in your MERGE-IN NOTE in STATUS, so the app lane copies the true form.
6. **N-4, the sentence:** after a link and `end`, the spent code can run once more where a peer answers it with a pake message, and is then dead; anywhere else it guessed nothing; the Mac's mailbox is already burned. Check it against `engine.rs` at your head before you write it.

## Unchanged
Rulings 1, 2, 4, 6 and 8 of ADDENDUM-8, the stop line `READY FOR MERGE CHECK PAIR-CODE`, STOP Q14 and Q15. In STATUS, a section `## ADDENDUM-9` saying, per correction, done / already so / not so because.
