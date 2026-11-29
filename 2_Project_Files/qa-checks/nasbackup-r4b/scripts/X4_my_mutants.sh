#!/bin/bash
# X4 — the fourth checker's own mutants on ROUND 4 and 4b code. For each: a scratch copy of the checker's run copy
# of the lane, ONE guard broken in the copy's nb_core.py (the target text must occur exactly once), the copy's
# whole tests/run.sh, and the verdict: CAUGHT when the suite exits non-zero with at least one FAIL line (ANY
# failing line: looser than the lane's own rule, which wants the cell named for the mutant), SURVIVED when it
# stays green, BROKEN when the mutation could not be applied. The FAIL lines of every caught mutant are kept so a
# catch by an unrelated, load-sensitive cell can be told apart.   usage: X4_my_mutants.sh [how many at once]
S=/private/tmp/qa4nb; SRC=$S/run/WEDNESDAY/2_Project_Files; PY=/opt/homebrew/bin/python3
RUN="$S/x4/$(date +%H%M%S)_$$"; mkdir -p "$RUN/results"; PAR="${1:-2}"; N=0; ORDER=""
one() { local name="$1" what="$2"; shift 2; local c="$RUN/$name/WEDNESDAY/2_Project_Files"; mkdir -p "$c" "$RUN/$name/base"
  /opt/homebrew/bin/rsync -a --exclude round1 --exclude round2 --exclude round3 --exclude round4 "$SRC/" "$c/" 2> "$RUN/$name/copy.err"
  if ! "$PY" -c 'import sys
p, pairs = sys.argv[1], sys.argv[2:]
s = open(p, encoding="utf-8").read()
for i in range(0, len(pairs), 2):
    n = s.count(pairs[i])
    if n != 1:
        sys.stderr.write("mutation target found %d times (need exactly 1): %r\n" % (n, pairs[i])); sys.exit(1)
    s = s.replace(pairs[i], pairs[i + 1])
open(p, "w", encoding="utf-8").write(s)' "$c/nas-backup/nb_core.py" "$@" 2> "$RUN/$name/apply.err"; then
    printf '  BROKEN    %-44s %s\n' "$name" "$(head -1 "$RUN/$name/apply.err")" > "$RUN/results/$name.txt"; return; fi
  "$PY" -m py_compile "$c/nas-backup/nb_core.py" 2> "$RUN/$name/compile.err" || { printf '  BROKEN    %-44s does not compile: %s\n' "$name" "$(tail -1 "$RUN/$name/compile.err")" > "$RUN/results/$name.txt"; return; }
  bash "$c/nas-backup/tests/run.sh" "$RUN/$name/base" > "$RUN/$name/out.txt" 2>&1; local rc=$?
  local nf; nf="$(/usr/bin/grep -c -F '  FAIL  ' "$RUN/$name/out.txt")"
  if [ "$rc" -ne 0 ] && [ "$nf" -gt 0 ]; then
    { printf '  CAUGHT    %-44s %s | %s FAIL line(s) (load %s):\n' "$name" "$what" "$nf" "$(uptime | sed 's/.*averages: //')"; /usr/bin/grep -F '  FAIL  ' "$RUN/$name/out.txt" | head -4 | cut -c1-210 | sed 's/^/              /'; } > "$RUN/results/$name.txt"
  else printf '  SURVIVED  %-44s %s | exit %s, %s FAIL lines, %s\n' "$name" "$what" "$rc" "$nf" "$(tail -3 "$RUN/$name/out.txt" | /usr/bin/grep -F 'passed' | cut -c1-30)" > "$RUN/results/$name.txt"; fi; }
mutant() { ORDER="$ORDER $1"; one "$@" & N=$((N+1)); if [ $((N % PAR)) -eq 0 ]; then wait; fi; }
date; uptime; df -h / | tail -1; echo "engine mutated: $(shasum -a 256 < "$SRC/nas-backup/nb_core.py" | cut -c1-64)"

# ── point 1: nested destination names ──
mutant Y14-names-not-NFC-normalised "an NFD name against its NFC twin is no longer seen as the same part" \
  'return tuple(unicodedata.normalize("NFC", p).casefold() for p in s["dest"].split("/"))' 'return tuple(p.casefold() for p in s["dest"].split("/"))'
mutant Y15-names-not-case-folded "X and x/sub are no longer seen as nesting by this rule" \
  'return tuple(unicodedata.normalize("NFC", p).casefold() for p in s["dest"].split("/"))' 'return tuple(unicodedata.normalize("NFC", p) for p in s["dest"].split("/"))'
# ── point 2: the destination chain, containment, file names ──
mutant Y01-link-back-to-the-base-accepted "a folder that resolves to the seat folder itself passes" \
  '        if rp == base or not contains(base, rp):' '        if not contains(base, rp):'
mutant Y02-pass2-pass3-versions-not-looked-at "only versions/<stamp> is in the containment check, not _pass2 or _pass3" \
  'paths += [os.path.join(croot, "versions", stamp + tag, *dest.split("/")) for tag in STAMP_TAGS]' 'paths += [os.path.join(croot, "versions", stamp + tag, *dest.split("/")) for tag in ("",)]'
mutant Y03-no-recheck-before-a-type-change-move "the containment is not asked again before a type-changed entry is moved" \
  '                    if plan["type_changes"]:
                        esc = dest_escape(ctx, s["client"], s["dest"], stamp)          # ROUND 4b: asked again, the plan took time
                        if esc:' '                    if plan["type_changes"]:
                        esc = dest_escape(ctx, s["client"], s["dest"], stamp)          # ROUND 4b: asked again, the plan took time
                        if False:'
mutant Y04-chunk-check-without-the-stamp "before a chunk the run does not look at its own versions/<stamp>" \
  '                        # the chain while the set is being copied gets at most the one chunk that was in flight.
                        esc = dest_escape(ctx, s["client"], s["dest"], stamp)' '                        # the chain while the set is being copied gets at most the one chunk that was in flight.
                        esc = dest_escape(ctx, s["client"], s["dest"], None)'
mutant Y30-only-live-links-refused "a DANGLING link at a file name is not seen" \
  '        if os.path.islink(p):
            return p' '        if os.path.islink(p) and os.path.exists(p):
            return p'
mutant Y31-only-dangling-links-refused "a link to an EXISTING outside file is not seen" \
  '        if os.path.islink(p):
            return p' '        if os.path.islink(p) and not os.path.exists(p):
            return p'
mutant Y32-set-start-file-check-misses-the-lists "at a set's start the symlink-list names are not looked at (the end check still looks)" \
  'lk = linked_file(dest_file_names(croot, stamp, [x["dest"] for x in c["sets"] if x["client"] == s["client"]]))' 'lk = linked_file(dest_file_names(croot, stamp, []))'
# ── point 3: a second hard link after the plan ──
mutant Y08-proof-accepts-two-links "the proof refuses only a file with MORE THAN TWO links" \
  '        if ls.st_nlink > 1:
            return ("hardlinked"' '        if ls.st_nlink > 2:
            return ("hardlinked"'
mutant Y09-chunk-check-accepts-two-links "before a chunk only a file with MORE THAN TWO links is held back" \
  '    return stat.S_ISREG(st.st_mode) and st.st_nlink > 1' '    return stat.S_ISREG(st.st_mode) and st.st_nlink > 2'
mutant Y24-chunk-check-on-pass-1-only "a file re-sent on pass 2 or 3 is not looked at again" \
  'linked = set(rel for rel in todo if hard_linked_now(os.path.join(s["src"], rel)))' 'linked = set(rel for rel in todo if npass == 1 and hard_linked_now(os.path.join(s["src"], rel)))'
mutant Y19-content-there-always-yes "the SENT line says the content is at the destination whether it is or not" \
  'there = os.path.isfile(dpath) and sha256_of(dpath) == sha256_of(os.path.join(s["src"], rel))' 'there = True'
# ── point 4: the left-out lists ──
mutant Y11-tab-in-a-name-not-escaped "a name holding a tab is written raw into the tab-separated list" \
  '.replace("\\", "\\\\").replace("\t", "\\t").replace("\n", "\\n")' '.replace("\\", "\\\\").replace("\n", "\\n")'
mutant Y33-list-only-for-real-runs "a dry run writes no left-out list" \
  'left_out_file = write_left_out_list(ctx, stamp, mode, s["dest"].replace("/", "__"), src["secret_names"])' 'left_out_file = write_left_out_list(ctx, stamp, mode, s["dest"].replace("/", "__"), src["secret_names"] if mode == "run" else [])'
# ── point 5: the deletion proof ──
mutant Y13-unknown-parent-takes-the-root-id "a parent the walk has no record of is judged by the root (fails open)" \
  'return plan["root_id"] if prel == "" else plan["src"]["dir_ids"].get(prel, (-1, -1))' 'return plan["root_id"] if prel == "" else plan["src"]["dir_ids"].get(prel, plan["root_id"])'
wait
echo "=== results ($(date)) ==="
for n in $ORDER; do cat "$RUN/results/$n.txt"; done
echo "caught: $(cat "$RUN"/results/*.txt | /usr/bin/grep -c -E '^  CAUGHT ') ; survived: $(cat "$RUN"/results/*.txt | /usr/bin/grep -c -E '^  SURVIVED ') ; broken: $(cat "$RUN"/results/*.txt | /usr/bin/grep -c -E '^  BROKEN ') ; of $(echo $ORDER | wc -w | tr -d ' ')"
date; uptime; df -h / | tail -1
