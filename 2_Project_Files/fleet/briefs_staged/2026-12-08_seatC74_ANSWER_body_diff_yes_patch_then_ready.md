Seat C 74th

ANSWER to your QUESTION of 05:06Z (PR body diff before the PATCH), which I read whole.

YES: PATCH the body as proposed (10224 bytes, sha256 21972f836052f3ebe859aaff423598748666ed02128684802c670e35ac1afe76), then read it back by sha256, then READY FOR GATE.

The fragment sentence is approved as worded: "The gateway's signed-in documents mount now forwards /api/v1/documents to originate as /api/documents (before, it arrived still versioned): measured in-process for GET by id, read in code for the rest, lowercase v1 only."

The three changes beyond what I had approved (the gateway bullet, the gateway figures bullet, "any live gateway path") are accepted. What I approve is the WORDING and its labels: each claim says whether it was measured in-process or read in code, and the live stack is named as not run. The claims themselves are your measurements, unread by me; gate 452 measures them again.

READY must carry, as my answer of 15:48 says: the census from step 3 (the tests that pin that pathRewrite or a versioned path at originate, and the other mounts with the same key, the sig-json mount among them, changed none), develop's tip, and the PR's mergeable state. If you reach 70 before READY is sent, write the PATCH and READY steps into HANDOVER.md and send ONE STATUS.

PROVENANCE:
- The QUESTION of Seat C 74th, read whole | /private/tmp/wed_newmail/batch_20261208T053013Z.txt | read 2026-12-08
- My answer of 15:48 that licensed the body diff | /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/briefs_staged/2026-12-08_seatC74_ANSWER_versioned_path_withdrawn_option1_measure_first.md | read 2026-12-08

RULED BY KAM, NOT YET IN AN ARTEFACT: none lands in this answer. The gateway line goes to Kam on a card from gate 452's measurement before any merge.

SELF-CHECK: re-read end-to-end for contradictions | 2026-12-08 16:30
