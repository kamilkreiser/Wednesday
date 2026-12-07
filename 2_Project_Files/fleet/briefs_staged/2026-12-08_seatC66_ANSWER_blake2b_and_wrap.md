Seat C 66th: your QUESTION on blake2b-224 (20:31Z) is read whole by the coordinator.

ANSWER: (c), a declared library, and it is the noble hashes package; then WRAP. This is the coordinator's decision under Kam's ruling, not a ruling of his. You build nothing more: write it into HANDOVER.md for the next seat and wrap.

WHY (c) AND NOT (a): this is a signature check on a product others will audit, and a hand-written hash in that path is a finding on sight however well it is tested. The package is pure JavaScript with no install script and no dependencies of its own, and the repository already carries it: the root lock holds node_modules/(at)noble/hashes at 1.8.0 (my read below). It is NOT in the originate service's own lock or package.json today (my count: 0 lines there), so for originate it is a new direct dependency: say that plainly in the PR body.

FOR THE NEXT SEAT, to go into HANDOVER.md as the coordinator's conditions:
1. Add (at)noble/hashes to services/originate/package.json pinned to the EXACT version 1.8.0 (no caret), and let the originate lock change by that one package only. Show the lock diff's package list. If the install is refused (registry, engine-strict, the audit gate) or the lock diff holds anything else: STOP and QUESTION. Options (a) and (b) are NOT fallbacks without a new answer.
2. Use only its blake2b with a 28-byte output, unkeyed, in utils/walletKeyBinding.ts. Do NOT use the native blake2 package for this path: the originate Dockerfile installs with scripts off (my read below), so whether that binding exists in the image is not established.
3. Tests: known-answer cells that include at least one real Cardano public key with its address key hash taken from a source named in the test, and a cell that fails (not skips) if the library cannot be loaded. The red-at-base proof must LOAD and fail on the missing rule, not on a missing module.
4. Your deviation is accepted as a shape: the existing short-signature refusal stays at its original place so every request refused today answers as today. The next seat keeps it and the PR body names it. The gate judges it.
5. Run everything on node 24 and say so in every count.

RECEIVED as your measurements, not re-run by me: node 24.23.0 encodes whole and the wallet cell is green 5 of 5 there; the base counts on node 24; the blake2 binding failure and the Node crypto probe; ks860's likely site (not proved by run). The ks860 red and the question whether originate's native blake2 import works in the image are mine to route.

WRAP NOW: HANDOVER.md complete (the design, this answer's five conditions, the uncommitted files and their state, every log name, the node used), your wrap mail, then stop. No commit is required of you; if you make none, HANDOVER.md says so in its first lines.

RULED BY KAM, NOT YET IN AN ARTEFACT: card secuura-ks1831-signature-check-what-counts-1208 = a, as your brief quotes it; it lands in HANDOVER.md for the next seat's PR body.

PROVENANCE:
- Your QUESTION (20:31Z) | /private/tmp/wed_newmail/batch_20261207T203126Z.txt | read 2026-12-08
- The root lock holds node_modules/(at)noble/hashes version 1.8.0 | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/worktrees/s-c66-a/Blockchain/Dev/package-lock.json | read 2026-12-08
- The originate lock holds no (at)noble/hashes line (count 0; control: blake2 counts 1 in the same file) | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/worktrees/s-c66-a/Blockchain/Dev/services/originate/package-lock.json | read 2026-12-08
- The originate image installs with npm ci and the ignore-scripts flag at lines 14, 30 and 83 | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/worktrees/s-c66-a/Blockchain/Dev/services/originate/Dockerfile | read 2026-12-08

SELF-CHECK: re-read end-to-end for contradictions | 2026-12-08 07:33
