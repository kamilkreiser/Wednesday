#!/bin/bash
# red_first.sh <scratch> <raw dir>: round 5b's tests (tests/ of my byte copy) against ROUND 4b's code (git 4c9e1858eb, the hashes the
# third checker recorded), with ONLY the tool's pause points added to round 4b's braindb_index.py so the F1 cells can place their writer
# (the same 13 lines the seat printed at the head of its own red-first log). Then the same tests against ROUND 5's code... not available
# in git (round 5 was never committed apart from 5b), so the 5b red-first is read from the seat's log only and I say so.
SP="$1"; RAW="$2"; T="$SP/red/WEDNESDAY/2_Project_Files"
mkdir -p "$T/fleet/cockpit" "$T/tools" "$SP/red/scr"
cp -R "$SP/lane/WEDNESDAY/2_Project_Files/brain-db" "$T/"; cp "$SP/lane/WEDNESDAY/2_Project_Files/fleet/cockpit/seat_resolve.sh" "$T/fleet/cockpit/"; cp "$SP/lane/WEDNESDAY/2_Project_Files/tools/seat_note.sh" "$T/tools/"
cp "$SP/r4b/braindb.sh" "$T/brain-db/braindb.sh"
python3 - "$SP/r4b/braindb_index.py" "$T/brain-db/braindb_index.py" <<'PY'
import sys
ls = open(sys.argv[1], encoding="utf-8").read().split("\n")
fn = '''def test_hold(tag):
    """PAUSE POINTS ONLY, added to round 4b's code for the red-first run; nothing else is changed."""
    d = os.environ.get("BRAINDB_TEST_READ_HOLD")
    if not d or not os.path.exists(os.path.join(d, "at-" + tag)):
        return
    open(os.path.join(d, "waiting-" + tag), "w").close()
    t = time.time()
    while not os.path.exists(os.path.join(d, "go-" + tag)) and time.time() - t < 60:
        time.sleep(0.05)

'''.split("\n")
assert ls[262].strip() == "out[rel] = (kind, open_checked(dirfd, name))", ls[262]
assert ls[268].strip() == "os.close(dirfd)", ls[268]
assert ls[212].startswith("def enumerate_files"), ls[212]
new = ls[:212] + fn + ls[212:263] + ['                    test_hold("1-%s" % name)'] + ls[263:269] + ['    test_hold("1-VALIDATE"); test_hold("1-MIDVALIDATE")      # PAUSE POINTS ONLY: round 4b validates nothing here'] + ls[269:]
open(sys.argv[2], "w", encoding="utf-8").write("\n".join(new))
PY
{ echo "RED FIRST by the fourth checker: round 5b's tests on round 4b's code. $(date '+%Y-%m-%d %H:%M:%S %Z') ; $(uptime)"
  echo "sha256 round 4b braindb_index.py (git 4c9e1858eb): $(shasum -a 256 "$SP/r4b/braindb_index.py" | cut -c1-64) ; braindb.sh: $(shasum -a 256 "$SP/r4b/braindb.sh" | cut -c1-64)"
  echo "diff of the file under test against round 4b's:"; diff "$SP/r4b/braindb_index.py" "$T/brain-db/braindb_index.py"
  echo "braindb.sh under test identical to round 4b's: $(cmp -s "$SP/r4b/braindb.sh" "$T/brain-db/braindb.sh" && echo yes || echo NO)"
  echo "tests/run.sh under test identical to the lane's: $(cmp -s /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/brain-db/tests/run.sh "$T/brain-db/tests/run.sh" && echo yes || echo NO)"
} > "$RAW/red_first_5b_tests_on_4b_code.log" 2>&1
bash "$T/brain-db/tests/run.sh" "$SP/red/scr" >> "$RAW/red_first_5b_tests_on_4b_code.log" 2>&1; echo "suite rc=$?" >> "$RAW/red_first_5b_tests_on_4b_code.log"
echo "finished $(date '+%Y-%m-%d %H:%M:%S %Z') ; $(uptime)" >> "$RAW/red_first_5b_tests_on_4b_code.log"
