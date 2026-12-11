VERDICT: GO WITH NOTES — head fc59c31c648cbfaf0d3c1846ca25af8904edc860

Check seat QA-PAIR-HARDEN (Opus), lane PAIR-HARDEN, project CoAgent (general). Base D = 82617aeec08413eade5180d3596ca2eebd44e22b; lane = `git diff D H`, 8 commits. Seat started 2026-12-11 23:09:22 AEDT; verdict written 2026-12-12 (time in the STATUS last line). STATUS: `<proj>/5_Project_History/STATUS_QA_PAIR_HARDEN.md` (every figure below is quoted there with its command and times). Evidence: `gate_pair_harden_tests/` (MANIFEST.sha256 last).

## BLUF
1. **No small-order SPAKE2 element reaches `spake2::finish` at H, on either side, by any path.** All 14 small-order encodings were refused with `UnexpectedMessage("pake.msg")` before `finish`: the 8 canonical ones and the 6 non-canonical ones, which are the complete set under curve25519-dalek 4.1.3's `decompress`. That holds on both sides, directly and through `Pairing::handle` as inviter AND joiner. The only path to `finish` is `pake_raw_key`, and the check is its first statement. Every other way in (other lengths, other side bytes, undecodable bytes) is refused by `finish` itself, as at D.
2. **Nothing else changed, and no honest machine is refused.** 10 000 honest code pairings at H all finished with equal keys. Every element of all 20 000 was canonical and none was small-order. My probes give 383 observations per tree; D and H differ on exactly 100 lines, all in the small-order class and none outside it. The differential over 4 seeds (the lane's two and my two) gives 61 equal / 28 allowed / 0 failures under my comparer, and the lane's comparer agrees.
3. **Each new guard test goes red on its own property.** Mutants X-1 to X-6 are all killed, on the lines that assert the property. Each of the 7 pair-script rows fails on its own assertion, and each Item C log shows its "was ACCEPTED" line. Release and unknown-name builds are refused. Two of my own mutants survive, both graded Note: X-8 is EQUIVALENT (proved, and the probes match H line for line), and X-7 moves the check below `finish`, which no test can see. The placement is READ, not TESTED.
4. The lane is exactly its owned files (11 paths, protected sha256 equal, core script blob-equal). Its committed words claim nothing the code does not do. Merge is a fast-forward (main = D).
5. The notes are coverage gaps and loose lane evidence; every lane figure was confirmed by my fresh runs. Two wording points belong to the coordinator: the landing sentence (ii) "malformed", and (iii) "Two comments".

## Section 0 facts and the sleep line
- `git ls-remote` (the only network call): pair-harden = H, main = D. So there is no M; (G) is a fast-forward and nothing was run for it.
- cat-file: H, D and O are commits. merge-base D H = D; rev-list --count D..H = 8; every commit has one parent.
- Commit times (author = committer, +1100): 16aae6d 22:21:46, 702598c 22:22:33, 47fa740 22:23:33, 771afea 22:25:14, e0f958c 22:25:14, 60eb71c 22:25:28, 87eae0c 22:26:19, fc59c31 22:27:11.
- `<ls>` tail: `head fc59c31…` / `READY FOR QA PAIR-HARDEN`.
- df at start: 243 GiB on /private/tmp, 24 GiB on /Volumes/Laptop-DEV. ncpu 12.
- **Sleep line:** the hibernation ran 18:27:18–19:14:31. `<lsw>` was born 22:14:51 and the lane target 22:15:21, and every lane file and commit is dated 22:15–22:39. No lane run spans the sleep. `<ls>:3`'s "read 22:0x" is earlier than `<lsw>`'s birth (Note).
- My own runs: 23:19–00:21. No machine sleep fell in them; every log's times run on without a gap.

## BLIND LIST (closed 23:13:42; AFTER-BLIND opened 23:13:42)
BL-1 to BL-10 are in STATUS. They cover the brief's items 1–8, plus my mutants X-7 (BL-9) and X-8 (BL-10).
- **Lane holds my blind list did not name:** the two `ph_c0_` controls (the resolver test, and the hand-rolled peer's honest run in both roles); a differential corpus that carries reorder, double, reflect, context, wrong-words and all 14 small-order encodings.
- **Mine the lane did not test:** the joiner through `handle`; mixed-order elements; undecodable elements; non-canonical spellings of non-small-order points; lengths 0/32/34/65 and wrong side bytes carrying a small-order element; a wrong frame side; code first contact for Item C (Item C uses one key value); 10 000 honest runs; the placement mutant. Every one of these was run by me in (P) or (M), except the Item C code path, which is not run (see "What was NOT checked").
- **Run table:** the lane's runs, each marked SHOWN, LOOSE or UNSHOWN, are in STATUS ("Run-by-run table"), with my fresh figure beside each under (f) below.

## (D) Scope — TESTED, no N1
- **Paths:** 11 paths (892+/11−), all OWNED or GRANTED; the forbidden-path filter is empty, and its control (O..D, 26 paths) fires.
- **Protected files:** all 11 protected sha256 are equal at D and H; the control differs.
- **Blob and tree ids equal at D and H:** daemon, roster, relay, apps, DAEMON.md, red-controls-daemon.sh, red-controls-core.sh (42ba289ec108).
- **Doc-only hunks:** handshake.rs, pairing.rs and channel_map.rs changes are doc lines only, by classifier, and the classifier's control fires. The ready patch applied to D's files gives files byte-equal to H's.
- **pake.rs:** the hunks at 155/240/249/269 are all granted.
- **lib.rs:** only the 10 appended `#[cfg(test)] #[path]` lines.
- **RED list:** identical in all three build.rs (54 names); the control differs.
- **Other files:** CRYPTO-GLUE hunks sit under G-5, G-7 and Known limitations. BACKLOG is a byte prefix (428 997 → 431 842 bytes).
- **Unsafe code:** no `unsafe`, process, net or fs use among the 779 added crate lines (the control fires).
- No heavy run; 23:15–23:17.

## (P) Probes — TESTED 23:31:22–23:32:10 (p0 24 s, p1 24 s; builds p0 6.73 s, p1 4.80 s from empty)
| probe | expected | got (D → H) |
|---|---|---|
| 8 canonical + 6 non-canonical small-order encodings × 2 sides (48 observations) | H refuses all | D Ok (key computed) → H `Err(UnexpectedMessage("pake.msg"))` 48/48 |
| completeness of the small-order set | 14 | 14. y_raw ∈ [p, 2^255) (38 values) and every torsion sign-flip enumerated; matches the lane's six non-canonical encodings |
| decodable, not small-order (80 observations; 20 are non-canonical spellings of y = p+3…p+18) | unchanged | Ok = Ok |
| undecodable (56 observations) | unchanged | Err = Err |
| mixed order T1..T7 | Ok, keys differ | Ok, keys_equal=false at both trees; T0 control equal |
| lengths 0/32/34/65; side bytes own/0x53/0x00/0xff | unchanged | `Err(UnexpectedMessage("pake.msg"))` at both trees |
| `Pairing::handle`, right frame side, inviter / joiner | H refuses | D `Send[Noise/48]` / `Send[]` → H Err, failed=true, both roles |
| `handle`, wrong frame side; PakeMsg into a link pairing | unchanged | "pake.msg from the wrong side" / "pairing frame out of order", same at D and H |
| honest × 10 000 | all succeed | 10000/10000 both sides, keys equal, 20000 canonical, 0 small-order (D and H) |
| e2e: honest, other ctx, link honest, link wrong secret, link other ctx, wrong words (× 3 each) | equal | every line equal |

## (M) Mutants — TESTED 23:33–23:53 (+ probes on X-7/X-8 23:53:51–23:54:51)
| mutant | secs | result | first failing line |
|---|---|---|---|
| X-1 check off | 18 | KILLED 54/3 | ph_pake.rs:124:13 (ph_b_c), :94:13 (ph_b_a), :166:22 (ph_b_d) |
| X-2 identity only | 17 | KILLED 54/3 | :94:13 at EIGHT_TORSION[1]; :124 y = p s0; :166 at [1] |
| X-3 canonical only | 18 | KILLED 56/1 | :124:13 y = p, sign 0 |
| X-4 wrong bytes | 17 | KILLED 54/3 | :124, :94, :166 |
| X-5 one side only | 18 | KILLED 55/2 | :124 / :94 "inviter side false" |
| X-6 other error | 25 | KILLED 54/3 | :124, :94, :161:23 "refused with another error" |
| X-7 check after finish | 25 | survives (57 ok); probe output identical to H (0 differing lines) | — Note (AFTER-BLIND RULED 4); placement READ |
| X-8 `len >= 33` | 17 | survives; probe output identical to H | — EQUIVALENT. For len ≠ 33, `finish` returns WrongLength first, and pake_raw_key maps every `finish` error to the same error (Note) |

## (C) Item C — READ + T3 logs; no N4
- **What the tests run:** all four Item C tests and both ph_c0 tests run LINK first contact only, with one key value, `EIGHT_TORSION[1].to_montgomery()` (asserted non-zero).
- **Each hand-rolled message is self-consistent:**
  - It follows `-> e` / `<- e, ee, s, es` / `-> s, se, psk`, with psk-mode MixHash then MixKey on each e (snow-0.10.0 handshakestate.rs:365-373, read).
  - Where the real peer computes a DH with the small-order point, the result is all-zero, and the hand-rolled side mixes zeros at exactly that point: ee in msg2 (a/b), es (c), se (d).
  - Message 1 needs no DH.
- **T3:** each Item C row's own log shows its "…was ACCEPTED…" panic under its red: ph_noise_peer.rs:454:21, :472:21, :491:21, :516:21.
- **At D:** all six tests pass at D (Q/dc, 00:21:01–07). They test protections that already existed.

## (F) Differential — TESTED 00:06:12–00:13:06 (fd 9 s, fh 25 s, pl1 10 s, pl2 10 s; builds 8.65/23.47/8.87/8.92 s from empty)
- **Lock diff (the harness lock against the tree lock):** only `zz-ph-harness 0.0.1` added; 79 unused packages dropped; no version changed. 7 dependency-list edits, each a name-form change or a dropped dev-dependency (quoted in STATUS).
- **Plants first:** P1–P6 fire my comparer, all six. The lane's comparer misses P3 (other side's events before the abort), P4 (element not small-order but the tag says so) and P6 (an extra event after the refusal). These are its masks m2, m1 and m3. No real output differed in a way those masks hide, since my comparer passes the real outputs.
- **D against H, seeds 20261211, 7340033, 424242, 99991:** both comparers exit 0 with 61 / 28 / 0.
- **Noise control:** the D rerun is byte-identical.
- **D against PL-1:** exit 1, 20 failures under both comparers. **D against PL-2:** exit 1, 12 failures under both.
- **The lane's outputs:** its seed outputs in `<lsw>` are byte-identical to mine.
- **Fault firing at H:** Link-reorder fires 0/8 on every seed. The harness's link reorder does nothing (Note).

## (S) Suites and scripts
- **T1 (23:55:42–00:00:09):**
  - fmt 0, clippy 0. crypto+proto 91 passed (57, 4, 1, 4, 18, 7, 0, 0).
  - roster 252 at H and 252 at D, with equal name sets.
  - `--list`: D 82 → H 91, 0 removed, 9 added; all 9 ph_ tests pass.
  - The only warning is the `rand_core` unused workspace dependency (×4; carried Note).
- **T2 (00:14:59–00:18:59, 240 s from empty):** `rows: 65`, all RED. Seams RED (scan nontest=156 hits=0). GREEN 343. The script is blob-equal at D and H, with 59 row entries in each. Logs are under Q/tools/tmp/m1-core and binaries under Q/tc.
- **T3 (00:19:19–00:19:53, 34 s from empty):**
  - 7 rows, all RED on their own assertions. Rows B(c), B(d) and C(d) have no Compiling line in their own logs: they reuse the build of the row before them (same target, same value), and the marker is cargo's replay of the cached build-script warning.
  - Release refused (build.rs:103), unknown name refused (build.rs:99).
  - GREEN 84 = T1's coagent-crypto count.
  - The two ph_c0 controls have no red row (they are controls; Note).

## (W) Words — READ, no N5
The full table is in STATUS. Every added sentence is TRUE.
- **Narrower than the truth (safe side):**
  - handshake.rs's last clause leaves out the joiner's static in message 2. The preceding sentence names it (F-12; Note).
  - G-5 "through `Pairing::handle` on the inviter": the joiner refuses too (my probe).
- **Loose:** the pake.rs:155 relay line, which follows the coordinator's ruling text. The stored pin may be written `sha256:<hex>`, so the text can read `pin:sha256:<hex>` (Note, coordinator).
- **The G-7 claim** ("accepted with its red on") is confirmed by T3.
- **Landing sentences:**
  - (ii) is WIDER than the code. Struck; sign instead: **"A first message in the short-code exchange that carries a degenerate (small-order) point is now refused at once."** Confirmed by my probes.
  - (iii) "Two comments…" undercounts. The diff corrects doc text in pairing.rs (two passages), handshake.rs, pake.rs:155 and channel_map.rs. The direction is true; suggested words are in STATUS.

## (G) Merge
main = D at section 0, so this is a fast-forward. No merged-tree run is needed (brief).

## (N) Names — TESTED, no N7
3 hits, all the slug "coding" inside "decoding" and "encodings" (false positives). 0 hits in commit messages. The controls fire (13 hits).

## Judgement on the AFTER-BLIND's points
- **(a) The property:** holds. No element that decodes to a small-order point reaches `finish` at H, on either side, by any path. **Element classes no lane test holds:**
  - mixed order: not small-order, so outside the property; keys differ, so no equal-key Blocker.
  - non-canonical spellings of non-small-order points: accepted as at D, so outside the property (Note).
  - undecodable elements; other lengths; other side bytes: refused by `finish`, unchanged.
  - the joiner through `handle`: refused (RULED 6 → Note).
- **(b) Nothing else changed:** holds. See (P) and (F) above; the masks I tested are P3, P4 and P6.
- **(c) The mutants:** X-1 to X-6 are killed on the property. X-8 is EQUIVALENT (Note). X-7 is the placement mutant, a Note: READ, not TESTED.
- **(d) The reds:** all build. The markers are as tabled in STATUS T3, every Item C row shows its ACCEPTED line, and the core script is unchanged and green, 343.
- **(e) The words:** no claim exceeds the code. (ii) is struck and rewritten; (iii) undercounts (coordinator).
- **(f) The lane's evidence:** every lane figure is re-made and confirmed:
  - --list 82/91; core 65 RED / GREEN 343;
  - pair 7 RED / 84; differential 61/28/0, PL-1 20, PL-2 12;
  - roster 252/252; crypto+proto 91;
  - Item C passing at base (UNSHOWN by the lane, confirmed by me).
  - **LOOSE:** core base/head row logs not kept; differential outputs rewritten after a harness edit, with build logs showing only the harness compile; comparer born after the outputs; roster base in the differential's release target ("own target" not true); pair script 22 s. My times from empty (core 240 s, pair 34 s) make the lane's times plausible.
  - **UNSHOWN:** "Item B FAILED at 702598c".
  - All of these are Notes (RULED 2), because my runs confirm the figures.
- **(g) Merge:** fast-forward.

## Findings against the lane
**Blocker:** none. **Major:** none.

**Minor**
- **m-1 (process; undisclosed):** the lane ran heavy runs at the same time, against `<lb>` section 5 ("one heavy run of yours at a time").
  - Where: `<ls>` run lines :147 and :150-164.
  - The overlaps: the core head run (22:32:03–22:36:55) contained the ebase build, a `pair-harden-b` start the lane never reported (22:33:50–22:34:08, a target with no deps), roster base (22:34:18–22:36:23) and the first 32 s of roster head.
  - Repro: `stat -f '%SB %Sm %N' "<lsw>/core_head.out" "<lsw>/roster_base.log" "<lsw>/trees/ebase.log" "<proj>/tools/target/pair-harden-b"`.
  - Fix in words: run heavy steps one at a time, and disclose any aborted start.
  - N-kind: none (process; every figure re-made). Graded Minor rather than Note only because the lane did not disclose it.

**Notes**
- **n-1 (coverage):** no lane test feeds a small-order PakeMsg to the JOINER through `Pairing::handle`; ph_b_d covers the inviter only.
  - The joiner does refuse: my probe gives qph_4 `Err(UnexpectedMessage("pake.msg")) failed=true` at H.
  - Where: tests/ph_pake.rs:150-175.
  - Repro: `grep -n 'Joiner' Q/logs/qph_p1.txt | grep handle | head`.
  - Fix: add a joiner case to ph_b_d. N-kind: N3-coverage (AFTER-BLIND RULED 6).
- **n-2 (placement):** moving the check below `finish` (X-7) changes no outcome any test can observe.
  - Where: pake.rs:274 must stay before :278.
  - Repro: Q/x7, `cargo test … -p coagent-crypto` → 57 ok.
  - Fix: none possible by an outcome test; keep it as a reviewed line. N2-placement, Note (RULED 4).
- **n-3 (equivalent mutant):** `len >= 33` (X-8) is equivalent. Not a gap.
- **n-4 (harness coverage):** in the lane's harness the link-reorder fault never fires (0/8 on 4 seeds).
  - Where: the lane harness (`<lsw>/harness/src/main.rs`).
  - Repro: count `fired` for Link-reorder in `diffout/fh.*.jsonl`.
  - Fix: make the link reorder actually swap frames.
- **n-5 (comparer masks):** the lane comparer misses P3, P4 and P6 (masks m1–m3). My comparer caught all six plants, and no real output differs, so nothing escaped.
- **n-6 (evidence):** the LOOSE/UNSHOWN lane runs listed in (f), all confirmed by my runs (RULED 2).
- **n-7 (words, safe side):** handshake.rs's last clause is narrower than the truth (F-12). G-5 is narrower too (the joiner is not named).
- **n-8 (carried):**
  - the `rand_core` unused-workspace-dependency warning;
  - `<ls>:3`'s "read 22:0x" is earlier than the scratch folder's birth;
  - the lane's scratch is on the drive (`<lsw>`, `tools/target/pair-harden*`), to be quarantined at landing, not deleted;
  - the ph_c0 controls have no red row (they are controls);
  - Item C covers link first contact and one key value only;
  - KK positions are deferred in BACKLOG, as stated.
- **n-9 (outside the promise):** non-canonical spellings of NON-small-order points still reach `finish` and pair normally, as at D. This is not a security property of this lane, since `finish` hashes the received bytes.

## Findings against the coordinator (kept apart)
- **c-1 (AFTER-BLIND RULED 10):** "malformed" in `<lb>`'s title (:7) and in landing (ii) (:181) is wider than the code. Use the RULED 10 words.
- **c-2:** landing (iii) "Two comments" undercounts the corrected doc text (pairing.rs ×2, handshake.rs, pake.rs:155, channel_map.rs).
- **c-3 (AFTER-BLIND RULED 12):** `<lb>` contradicts itself on where the Item C rows go: :83 and :106 say the core script, :212 says the pair script. The lane followed :212, which is correct.
- **c-4 (RULING 2 text):** the relay line "the daemon writes `pin:` and the … fingerprint in hex" leaves out that a stored pin may carry the `sha256:` prefix (engine.rs:1708, Fingerprint FromStr/Display).
- **c-5:** the AFTER-BLIND's note on the harness output ("no element bytes") is not quite right. The harness's `fault` field prints the element bytes for SmallOrder, which my comparer uses.

## Merge readiness
**Ready**, as a fast-forward of main (D) to H, with the landing words corrected as in c-1 and c-2. No fix to the lane is required. n-1 and n-4 are worth a small follow-up test lane.

## For the owner, in plain words
The short-code pairing step now refuses a known class of trick messages, ones carrying a "degenerate" curve point, before any secret is used. I tried every such point (14 spellings), on both machines' roles, and every one was refused. Normal pairings were not affected at all: 10 000 honest runs worked, and every other kind of message behaves exactly as before. I deliberately broke the new check six ways, and the new tests caught every one. The new comments and docs are accurate. Two of the coordinator's announcement sentences are a little off: "malformed" says too much, and "two comments" is too few. Use the corrected wording above.

## What was NOT checked
- A real pairing between two machines; any daemon or relay run; the desktop app; Windows.
- KK (returning-contact) first-message positions with a self-consistent small-order key (deferred in BACKLOG).
- Item C on code (SPAKE2) first contact, and other small-order u values.
- Constant-time or side-channel behaviour of the check.
- Cross-binary pairing (a D binary against an H binary): checked by reading only (pake_start unchanged, lock equal).
- Any lane landing on main after section 0's `ls-remote` (23:09).

## What Q holds
`/private/tmp/qph-fc59c31`: 5.4G (du -sh, at verdict time).
- **What it holds:** the archive trees (h, c, d, p0, p1, x1–x8, x7p, x8p, fd, fh, pl1, pl2, dc, pa, dcell, n); own targets (t*, th, td, tc, tcp, tdc, tf*, tpl*); logs; diffout; plants; probe; cmp; tools/tmp.
- **After a restart empties /private/tmp:** every TESTED figure above would need its run made again, from the commands in STATUS: (P), (M), T1, (F), T2, T3 and Item C at D. The copied logs, outputs and scripts in the evidence folder stay valid as a record. (D), (N), (W) and (C) are reads from git and need no rerun.
