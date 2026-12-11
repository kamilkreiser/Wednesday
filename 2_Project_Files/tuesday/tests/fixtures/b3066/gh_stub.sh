#!/bin/bash
# gh_stub.sh: a stand-in `gh` for the stamp_gate refs_zero arms (B3066). Installed as `gh` on PATH by the arms only.
# matching-refs/heads/main prints $STUB_MAIN (default 3); any other matching-refs prints $STUB_LANE (default 0);
# anything else is refused rc 1 (so no other leg can read a stub answer as real).
case "$*" in
  *"-X GET"*matching-refs/heads/main*) echo "${STUB_MAIN:-3}";;
  *"-X GET"*matching-refs/heads/*) echo "${STUB_LANE:-0}";;
  *) echo "gh_stub: refused: $*" >&2; exit 1;;
esac
