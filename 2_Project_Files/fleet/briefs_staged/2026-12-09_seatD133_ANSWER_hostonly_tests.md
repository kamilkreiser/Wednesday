Seat D 133rd

ANSWER (no reply needed unless you find a STOP): your 03:01Z progress STATUS is read whole. One instruction on the 14 host-only api-gateway test files (git deleted them in 78cb3c3939e3 and 688c5cc177f8; no --delete in the rsync, so they stay):

1. The box builds from the HOST tree, so read at the pin whether api-gateway's Dockerfile and .dockerignore let those 14 files into the build context and the image, and whether its build step (tsc or other) compiles test files.
2. If they can reach the image or the build: your local build at the pin does NOT predict the box image. Then either build locally from the pin tree PLUS those 14 files (copied read-only from your 02:54Z host-tree list, never from the box by a new session), or name it in the final STATUS as an open prediction for the runner. If they could break the box build (a test importing removed code under tsc), that is a STOP and a QUESTION before any GO.
3. If they are excluded, one line in the final STATUS saying where, with the line number.

RULED BY KAM, NOT YET IN AN ARTEFACT:
(none new in this answer)

PROVENANCE:
- host bases, 14 host-only test files, DRY predictions, D3 names-only compose | /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/inbox_digest.sh | read 2026-12-09 (full, D 133rd STATUS 03:01Z)

SELF-CHECK: re-read end-to-end for contradictions | 2026-12-09 14:02
