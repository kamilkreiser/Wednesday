#!/bin/bash
# B3 — point 3 (finding 3): my own timings of a second hard link on a planned file, and a file whose two links are
# BOTH inside the plan. The secret is 4_Credentials/token.txt (marked); files/later.txt is an ordinary planned file.
# chunk_files=1, so every file is its own engine call and a stub can act exactly before, in, or after later.txt's.
. "$(dirname "$0")/lib4.sh"; date; uptime; df -h / | tail -1
M="QA4SECRETMARK"
hl() { fixture "$1"; W="$T/vol/WEDNESDAY"; mkdir -p "$W/4_Credentials" "$W/files"; echo "$M token" > "$W/4_Credentials/token.txt"; echo "plain v1" > "$W/files/later.txt"; echo "x1" > "$W/files/x.txt"; echo "zz" > "$W/zlast.txt"; CONF_CHUNK=1; }
onnas() { /usr/bin/grep -r -l -F "$M" "$T/nas" 2>&1 | sed "s|$T/nas/General/Wednesday/nightly-backup/||" | tr '\n' ' '; }
rep() { say "    rc=$RC GOOD=$(good r) COMPLETE=$(completed) state=$(state last_attempt.status) | marked copies on the fake NAS: [$(onnas)] | $(line r 'HARD LINK AFTER THE PLAN,' 3 230 | sed "s|$T/||g" | tr '\n' '|')"
        say "    NOT DELIVERED lines: $(/usr/bin/grep -c -F '  NOT DELIVERED:' "$T/o/r.txt") first: $(line r '  NOT DELIVERED:' 1 150)"; }
HERE='tr "\0" "\n" < "$LIST" | /usr/bin/grep -q -x "files/later.txt"'
SWAP='mv "$V/files/later.txt" "$STUBDIR/taken/later.orig"; ln "$V/4_Credentials/token.txt" "$V/files/later.txt"'

say "== t0. CONTROL: no swap"
hl t0; std_conf; RC=$(run "$(at 0 1 0)" r); rep
say "== t1. the second link exists BEFORE the plan (the walk's own rule)"
hl t1; mv "$W/files/later.txt" "$T/held/"; ln "$W/4_Credentials/token.txt" "$W/files/later.txt"; std_conf; RC=$(run "$(at 0 1 0)" r); rep
say "    the run's note: $(line r 'more than one hard link' 1 400 | sed 's/.*NOTE,/NOTE,/' | cut -c1-140)"
say "== t2. swapped in between the plan and its chunk (during the FIRST engine call, which carries another file)"
hl t2; CONF_RSYNC="$(mk_stub s2 'if [ "$N" = 1 ]; then '"$SWAP"'; fi; exec "$REAL" "$@"')"; std_conf; RC=$(run "$(at 0 1 0)" r); rep
say "== t3. swapped in during its OWN engine call, before the engine reads it (between the hand-over and the proof)"
hl t3; CONF_RSYNC="$(mk_stub s3 'if '"$HERE"'; then '"$SWAP"'; fi; exec "$REAL" "$@"')"; std_conf; RC=$(run "$(at 0 1 0)" r); rep
say "== t4. swapped in AFTER its engine call has finished and before the proof reads it (the plain content was sent)"
hl t4; CONF_RSYNC="$(mk_stub s4 'if '"$HERE"'; then "$REAL" "$@"; rc=$?; '"$SWAP"'; exit $rc; fi; exec "$REAL" "$@"')"; std_conf; RC=$(run "$(at 0 1 0)" r); rep
say "== t5. a second link given to the SAME file (ln, content unchanged) while the proof is hashing it (NB_TEST_HASH_DELAY=1.5; the link is made 0.6 s after the engine call returns)"
hl t5; CONF_RSYNC="$(mk_stub s5 'if '"$HERE"'; then "$REAL" "$@"; rc=$?; ( sleep 0.6; ln "$V/files/later.txt" "$V/4_Credentials/second-name.txt"; date +%s.%N > "$STUBDIR/linked_at" ) > /dev/null 2>&1 & exit $rc; fi; exec "$REAL" "$@"')"; std_conf
NB_TEST_HASH_DELAY=1.5 nb --run --now "$(at 0 1 0)" > "$T/o/r.txt" 2>&1; RC=$?; rep; say "    (control: the link was made: $([ -e "$T/stub/linked_at" ] && echo yes || echo no); link count of files/later.txt now: $(stat -f '%l' "$W/files/later.txt"))"
say "== t6. swapped in during its own engine call and SWAPPED BACK before the proof (the seat's stated limit: a link that appears and is gone again)"
hl t6; CONF_RSYNC="$(mk_stub s6 'if '"$HERE"'; then '"$SWAP"'; "$REAL" "$@"; rc=$?; mv "$V/files/later.txt" "$STUBDIR/taken/the.link"; mv "$STUBDIR/taken/later.orig" "$V/files/later.txt"; exit $rc; fi; exec "$REAL" "$@"')"; std_conf; RC=$(run "$(at 0 1 0)" r); rep
say "    the run's reason for it: $(line r '  NOT DELIVERED:' 1 260 | sed 's/.*later.txt//')"
say "    the NEXT night: rc=$(CONF_RSYNC=""; std_conf; run "$(at 1 1 0)" r2) GOOD=$(good r2) | marked copies on the fake NAS now: [$(onnas)]"
say "== t7. found by the nightly SAMPLE's read-back on a later night: the file was proven on night 1 and is given a second link during night 2 (before its plan)"
hl t7; CONF_SAMPLE=50; std_conf; RC=$(run "$(at 0 1 0)" n0); say "    night 1 rc=$RC"; mv "$W/files/later.txt" "$T/held/"; ln "$W/4_Credentials/token.txt" "$W/files/later.txt"
RC=$(run "$(at 1 1 0)" r); rep; say "    destination files/later.txt still holds night 1's content: '$(cat "$(CURG)/WEDNESDAY/files/later.txt")' ; the run's note: $(line r 'more than one hard link' 1 400 | sed 's/.*NOTE,/NOTE,/' | cut -c1-120)"
say "== t8. TWO links that are BOTH inside the plan: at plan time (ln files/x.txt files/y.txt before the run)"
hl t8; ln "$W/files/x.txt" "$W/files/y.txt"; std_conf; RC=$(run "$(at 0 1 0)" r); rep
say "    files/x.txt at the destination: $([ -e "$(CURG)/WEDNESDAY/files/x.txt" ] && echo yes || echo no) ; files/y.txt: $([ -e "$(CURG)/WEDNESDAY/files/y.txt" ] && echo yes || echo no) ; named in the drive manifest: $(/usr/bin/grep -c -F '"files/x.txt"' "$T"/lane/manifests/wednesday/*_run_manifest.json | tr '\n' ' ') ; SKIPPED line: $(line r 'SKIPPED' 1 110)"
say "== t9. TWO planned files made into links of each other AFTER the plan (rm files/later.txt; ln files/x.txt files/later.txt during the first engine call)"
hl t9; CONF_RSYNC="$(mk_stub s9 'if [ "$N" = 1 ]; then mv "$V/files/later.txt" "$STUBDIR/taken/"; ln "$V/files/x.txt" "$V/files/later.txt"; fi; exec "$REAL" "$@"')"; std_conf; RC=$(run "$(at 0 1 0)" r); rep
say "    files/x.txt at the destination: $([ -e "$(CURG)/WEDNESDAY/files/x.txt" ] && echo yes || echo no) ; files/later.txt: $([ -e "$(CURG)/WEDNESDAY/files/later.txt" ] && echo yes || echo no)"
say "== t10. the planned path becomes a SYMLINK to the secret after the plan"
hl t10; CONF_RSYNC="$(mk_stub s10 'if [ "$N" = 1 ]; then mv "$V/files/later.txt" "$STUBDIR/taken/"; ln -s ../4_Credentials/token.txt "$V/files/later.txt"; fi; exec "$REAL" "$@"')"; std_conf; RC=$(run "$(at 0 1 0)" r); rep
date; uptime; df -h / | tail -1
