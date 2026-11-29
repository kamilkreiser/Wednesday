#!/usr/bin/env python3
"""my_mutate5.py <name|--list|--expect n|--what n|--verify lane> <scratch lane copy> <its 2_Project_Files> <dst>
The fourth checker's own NEW mutants, on round 5 / 5b's new code only (snapshot validation X, gap counts G, scope guards S, K).
Shape adapted from the third checker's my_mutate.py; every mutant here is new. expect = what I wrote down BEFORE running."""
import sys, os, shutil
I, B = "braindb_index.py", "braindb.sh"
M = {
 "none": None,
 # ---- snapshot validation
 "X01_stamp_no_device": (I, "    return (st.st_dev, st.st_ino, st.st_size, st.st_mtime_ns, st.st_ctime_ns)\n", "    return (st.st_ino, st.st_size, st.st_mtime_ns, st.st_ctime_ns)\n", "survive", "(F1) a lesson's version no longer includes the device number"),
 "X05_validation_follows_symlinks": (I, "                    now = stamp(os.stat(name, dir_fd=dirfd, follow_symlinks=False))\n", "                    now = stamp(os.stat(name, dir_fd=dirfd, follow_symlinks=True))\n", "survive", "(F1) the second stat of a lesson follows a symlink"),
 "X06_index_unreadable_at_recheck_is_unmoved": (I, "                except (Unsafe, OSError):\n                    again = None\n", "                except (Unsafe, OSError):\n                    again = hashlib.sha256(out[rel][1]).digest()\n", "survive", "(F1) a rules index that cannot be read again (gone, a symlink, unreadable) counts as unchanged"),
 "X07_lesson_gone_at_recheck_is_unmoved": (I, "                except OSError:\n                    now = None\n", "                except OSError:\n                    now = stamp(st)\n", "caught", "(F1) a lesson that is gone when it is stat-ed again counts as unchanged"),
 "X08_only_first_try_validated": (I, "        moved = snapshot_moved(out, held, attempt)\n", "        moved = snapshot_moved(out, held, attempt) if attempt == 1 else []\n", "caught", "(F1) the second and third reads are not validated"),
 "X09_refusal_exits_1": (I, "Run the command again when the files are still.\" % SNAPSHOT_TRIES, 5)\n", "Run the command again when the files are still.\" % SNAPSHOT_TRIES, 1)\n", "caught", "(F1) the refusal exits 1, not 5"),
 "X11_index_rechecked_by_stat_not_hash": (I, "            if kind == \"rules_index\":\n                try:\n", "            if False:\n                try:\n", "survive", "(F1) the rules index is stat-ed again like a lesson instead of being read and hashed again"),
 "X12_folder_opened_once_per_line_not_held": (I, "            keep.append(os.dup(dirfd))               # the SAME open folder, kept for the snapshot validation\n", "            keep.append(os.open(absd, os.O_RDONLY))               # MUTANT: the folder opened AGAIN by name for the validation\n", "survive", "(F1) the validation stats through a folder opened again by name, not the descriptor the lesson was read through"),
 # ---- gap counts
 "G01_folder_symlink_uncounted": (I, "    if why.startswith((\"symlink\", \"hard link\", \"not a regular\", \"directory is\")):\n", "    if why.startswith((\"symlink\", \"hard link\", \"not a regular\")):\n", "survive", "(F2) a folder that is or sits under a symlink is not counted as a gap"),
 "G03_not_regular_uncounted": (I, "    if why.startswith((\"symlink\", \"hard link\", \"not a regular\", \"directory is\")):\n", "    if why.startswith((\"symlink\", \"hard link\", \"directory is\")):\n", "survive", "(F2) a directory or FIFO standing where a file should be is not counted as a gap"),
 "G05_unopenable_folder_silent": (I, "        except OSError as e:\n            skipped.append((d + \"/\", \"unreadable: %s\" % type(e).__name__))\n            continue\n        try:\n", "        except OSError as e:\n            continue\n        try:\n", "caught", "(F2) a folder that cannot be opened is skipped silently"),
 "G10_amber_does_not_name_files": (I, "            if fault_class(why):\n                print(\"  NOT indexed: %s  [%s]\" % (rel, why))\n", "            pass\n", "caught", "(F2) AMBER no longer names the files that are not indexed"),
 "G11_amber_does_not_name_lessons": (I, "            if clause == \"f\":\n                print(\"  NOT indexed: %s  [%s]  (a lesson; clause f)\" % (rel, why))\n", "            pass\n", "caught", "(5b) AMBER no longer names the lesson that could not be read"),
 "G13_check_ignores_stored_cut": (I, "    gap_c = last.get(\"cut_files\") if isinstance(last.get(\"cut_files\"), int) else None\n", "    gap_c = 0\n", "caught", "(F2) check takes the cut count as 0 whatever the last rebuild stored"),
 "G17_doctor_reads_retry_notice_as_answer": (B, "  first=\"$(printf '%s\\n' \"$out\" | /usr/bin/grep -v -F 'braindb: the tree changed while it was read (try' | sed -n 1p)\"\n", "  first=\"$(printf '%s\\n' \"$out\" | sed -n 1p)\"\n", "survive", "(F1/F2) doctor takes a 'read it again' notice for check's first line"),
 "G18_doctor_stopped_ok_whatever_the_count": (B, "         \"\") echo \"WARN brain-db: server stopped, and the files could not be counted, $PGDATA | $first\"; return 1 ;;\n", "         \"\") echo \"OK brain-db: server stopped (on demand; the next search starts it), $PGDATA\"; return 0 ;;\n", "survive", "(F2) with the server stopped and NO count on check's line, doctor says OK"),
 # ---- scope guards, stop, K18
 "S01_init_wants_a_scope_file_but_not_a_valid_one": (B, "  init)    need_scope; locked __init ;;", "  init)    need_scope_file; locked __init ;;", "caught", "(F4) init only tests that a scope file exists"),
 "S03_stop_needs_a_valid_scope": (B, "           locked __stop ;;", "           need_scope; locked __stop ;;", "caught", "(F4) a RUNNING server cannot be stopped under a refused or missing scope"),
 "S07_up_unscoped": (B, "cmd_up() {\n  need_scope\n", "cmd_up() {\n", "caught", "(F4) up does not validate the scope first"),
 "K20_failed_rebuild_exits_0": (I, "The transaction was rolled back; the previous index, if any, is unchanged.\" % rc, 1)\n", "The transaction was rolled back; the previous index, if any, is unchanged.\" % rc, 0)\n", "caught", "(K18) a failed rebuild says REBUILD FAILED but exits 0"),
}
name = sys.argv[1]
if name == "--list":
    print(" ".join(M)); sys.exit(0)
if name == "--expect":
    print(M[sys.argv[2]][3] if M[sys.argv[2]] else "control"); sys.exit(0)
if name == "--what":
    print(M[sys.argv[2]][4] if M[sys.argv[2]] else "nothing (control)"); sys.exit(0)
if name == "--verify":
    bad = 0
    for n, m in M.items():
        if m:
            c = open(os.path.join(sys.argv[2], m[0]), encoding="utf-8").read().count(m[1])
            if c != 1:
                print("ANCHOR %s found %d times" % (n, c)); bad += 1
    print("anchors checked: %d, wrong: %d" % (len(M) - 1, bad)); sys.exit(bad)
lane, pf, dst = sys.argv[2:5]
t = os.path.join(dst, "WEDNESDAY", "2_Project_Files")
os.makedirs(os.path.join(t, "fleet", "cockpit")); os.makedirs(os.path.join(t, "tools"))
shutil.copytree(lane, os.path.join(t, "brain-db"), ignore=shutil.ignore_patterns("pgdata-*", "_quarantine_*", "__pycache__", "evidence", "*.lock"))
shutil.copy2(os.path.join(pf, "fleet", "cockpit", "seat_resolve.sh"), os.path.join(t, "fleet", "cockpit"))
shutil.copy2(os.path.join(pf, "tools", "seat_note.sh"), os.path.join(t, "tools"))
if M[name] is None:
    sys.exit(0)
f, old, new, expect, what = M[name]
p = os.path.join(t, "brain-db", f)
s = open(p, encoding="utf-8").read()
if s.count(old) != 1:
    sys.exit("mutation anchor for %s found %d times in %s, need exactly 1" % (name, s.count(old), f))
open(p, "w", encoding="utf-8").write(s.replace(old, new))
