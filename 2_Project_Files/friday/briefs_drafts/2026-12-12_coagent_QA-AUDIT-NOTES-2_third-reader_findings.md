# QA-AUDIT-NOTES-2: third reader's findings (Friday's sentences added after the second reader)
Scope: RULED 5 (BRIEF :319-326), BRIEF 4a's line before the (RD) table (:216) and the table (:217-223), RULED 3 (g) (:317), section 5 (N3) (:283) and "Not stop reasons" (:289), section 6's owner section (:292), AB section 8 item 12 (:149). Rulings: note N line 138. Nothing built or run; reads by Read and grep only.

## a. Friday's six rulings against the pair
1. KEEP, applied: RULED 3 (e) (:315) is NO GO "whatever the direction of its moving input ... or, if the probe found none, the probe's inputs and count said"; AB 8.1 (:138) says the same.
2. CHANGE, applied with repairs (below): RULED 5 (e) is a Major on older code, NOT N3; (a) keeps N3 where the orders name the input masked. Differs on one point, left to Friday (Q1): (b) still makes an over-mask of a named-readable input N3 when `N` = `H` (older code); ruling 2 names only the masked side.
3. KEEP, applied: (T-a) row 2 (:230) is "NO GO (N2) ... the claimed kill at `T` not shown".
4. Accepted, applied: `Q` = `/private/tmp/qn2` (:6; 14 occurrences of the path in BRIEF).
5. KEEP, applied: the scan list stands at :26 (`hunter2pw`, `AKIA[0-9A-Z]{16}`, `ghp_[A-Za-z0-9]{20,}`, `github_pat_`, `xox[abp]-`, `-----BEGIN`, `<<<<<<<`).
6. KEEP, applied: AB section 7 item 11 present (:135).

## b. RULED 5 as a table (rows read in order, first that applies; after the edits below)
Input class: M = under a masked place, R = readable place, ND = a NOT-defects shape, 0 = none.
| N vs H | N's output | class | row |
|---|---|---|---|
| unequal | shows a byte H masks | any | (a) N3 |
| unequal | masks more | R | (b) N3 |
| unequal | masks more | M, ND, 0 | (c) Major |
| equal | shows a secret | ND | (f) no finding (read before (a), (e): edit 2) |
| equal | shows a secret | M | (a) N3 |
| equal | shows a secret | 0 | (e) Major, older code |
| equal | shows the value | R | none: correct output (before edit 1 (e) could catch it if the value "looked like" a secret) |
| equal | masks more than orders | R | (b) N3 (see Q1) |
| equal | masks more than orders | M, ND, 0 | (d) Major (Note if `<v1>` names the shape) |
| equal | correct | any | (g) no finding |
Collisions found and repaired: (1) ND shapes can lie under a masked place (`<a5>` Item D's `htpasswd -b -C 12 ...` sits under `<lb>` R6: R-table :111 "masked", item text :133 (d)); with (f) last, (a) took them first = N3 on a coordinator-ruled shape. (2) (e) did not exclude readable places. (3) (g) "0 differing inputs" read as an aggregate contradicted an (a)/(d)/(e) input on which N and H agree. (4) "a secret" undecidable when the orders are silent. (e) against (a): disjoint (masked place / unequal). (e) against (f): disjoint by (e)'s own exclusion; order matters only through the new "before (a) and (e)". (e) against (d): opposite directions, but ONE input can both over-mask a byte and show a secret: (d) wins and (e)'s BACKLOG and owner line are lost (Q2, not edited).

## c. Citing places
- :216 said "rows (a) to (g); for (RD) the rows below say the same in table form": no longer true. The (RD) comparison prints only differing inputs (:121), so (a)'s first half, (d), (e), (f) cannot arise from it (CONFIRMED: (e) needs N = H). The five (RD) rows match (STOP Q5 control; (a) second half; (b) on N not equal H; (c); (g)). Edited (edit 4); no (RD) row added.
- (N3) :283 last sentence said "not name as masked": an ND shape or a readable place would be called a Major there. Edited (edit 5).
- RULED 3 (g) :317 bracket: consistent (routes to RULED 5).
- Section 5 "Not stop reasons" :289: still true ("Anything NEW ... at its grade").
- Section 6 :292 owner section asks "what is still not protected": (e)'s line fits it, and the NO GO card body ("what is protected today") holds it too.
- AB 8.12 :149: consistent; edited for d. (edit 6).

## d. BACKLOG entry
Before: "with it the BACKLOG entry you would write for the next lane, in words" did not say where; section 7 :298 forbids "edit of the project", so it was implied only. Now explicit in BRIEF (e) and AB 8.12 (edits 1, 6).

## e. Tokens (counted after the edits, `grep -o -c`)
Time token `<HH:MM>` in backticks: BRIEF 1 (line 1), AB 1 (line 1). `@@LSREMOTE-LINE@@`: BRIEF 1 (line 5), AB 0. Not filled.

## f. Leak
Case-sensitive word `Y-[CASQ]`: BRIEF 0, AB 13 (control). (Case-insensitive gives 2 false hits in BRIEF: `clippy-audit`, `relay-cli`.) AB's moving inputs and edits `Compass_pw`, `upwardsPw`, `parts[i].1 < at`, `starts with an ordinary`, `compass1`, `passenger.`: BRIEF 0 each, AB 3/1/1/1/1/1.

## Edits (before -> after)
1. BRIEF RULED 5 (e): "(e) an input on which `N` shows a secret, `N`'s and `H`'s outputs ... the input under none of the masked places this rule's head lists and of none of its NOT-defects shapes: ... NOT N3; with it the BACKLOG entry you would write" -> "(e) an input on which `N` shows a secret (a value the input places as a password, token or key: one you planted as such, or the value of a name, flag or word that names one; the finding says which), `N`'s and `H`'s outputs ... the input under none of the masked places this rule's head lists, none of its readable places and none of its NOT-defects shapes: ... NOT N3; with it, in the finding (never in the repository), the BACKLOG entry you would write".
2. BRIEF RULED 5 (f): "(f) an input of one of the head's NOT-defects shapes, shown as the head says: listed, no finding; its earlier grade stands." -> "... shown as the head says, `N`'s and `H`'s outputs on it byte-equal: listed, no finding; its earlier grade stands. Such an input is read against this row before (a) and (e) (a NOT-defects shape may lie under a masked place: the htpasswd shapes under R6)."
3. BRIEF RULED 5 (g): "(g) 0 differing inputs, the control firing: no finding." -> "(g) no input of rows (a) to (f), and for (RD) 0 differing inputs with the control firing: no finding."
4. BRIEF :216: "RULED 5's rows (a) to (g); for (RD) the rows below say the same in table form." -> "RULED 5's rows (a) to (g); for (RD)'s comparison, which prints only inputs on which `N` and `H` differ, the rows below say the same in table form ((a)'s second half, (b), (c), (g)); (a)'s first half, (d), (e) and (f) need the two outputs equal and are graded by RULED 5 itself wherever you read `N`'s output on an input."
5. BRIEF (N3) :283: "A secret shown by `N` on an input the orders do not name as masked, `N`'s and `H`'s outputs equal on it," -> "A secret shown by `N` on an input the orders do not name as masked or readable, not of RULED 5's NOT-defects shapes, `N`'s and `H`'s outputs equal on it,".
6. AB 8.12: "with a BACKLOG entry in words and a line for the owner;" -> "with a BACKLOG entry in words, written in the verdict and never into the repository, and a line for the owner;".
No grade changed. BRIEF now 328 lines, 102,129 bytes; AB 161 lines, 38,873 bytes.

## Questions for Friday
- Q1 (ruling 2 vs (b)): an over-mask of a named-readable input on older code (N = H) stays N3 by (b). Ruling 2 reads "unless the orders name that input as one that must be masked"; the readable side is not named. Recommend: keep (b) as N3 (it is RULED 3's head's own "unless ... must stay readable, then NO GO", the symmetric case), and say so in one clause of ruling 2's record.
- Q2 ((d) vs (e) on one input): recommend appending to (d): "(an input that also shows a secret is graded by (e) as well, both written)".
- Q3 (older code test): ruling 2 says code the diff did not touch; (e) tests output equality with `H`. A secret shown through a touched line of `fn sensitive` with an unchanged answer is (e), Major. Recommend keep: output equality is what the check can decide and is Item C's promise.
- Q4 (H for probes): (e)/(f) need `H`'s output on a probe input in (M), (T), (W); `Q/rh` gives it. Recommend nothing added; the check can run the input through `Q/rh`.
