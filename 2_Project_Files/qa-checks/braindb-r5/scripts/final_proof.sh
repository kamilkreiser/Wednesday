#!/bin/bash
# final_proof.sh <scratch>: compare the before and after manifests section by section; list postmasters by executable and -D.
SP="$1"; Q=/Volumes/DevMASTER/WEDNESDAY/2_Project_Files/qa-checks/braindb-r5; B="$Q/raw/manifest_before_mine.txt"; A="$Q/raw/manifest_after.txt"
echo "final proof ; $(date '+%Y-%m-%d %H:%M:%S %Z')"
echo "manifest lines: before $(wc -l < "$B" | tr -d ' ') after $(wc -l < "$A" | tr -d ' ')"
sec() { awk -v s="$1" '/^-- /{on=($0 ~ s)} on' "$2"; }
for s in "lane files" "pgdata" "first checker" "second checker" "third checker" "real brain"; do
  b="$(sec "$s" "$B" | shasum -a 256 | cut -c1-16)"; a="$(sec "$s" "$A" | shasum -a 256 | cut -c1-16)"
  n="$(sec "$s" "$B" | wc -l | tr -d ' ')"; d="$(diff <(sec "$s" "$B") <(sec "$s" "$A") | /usr/bin/grep -c '^[<>]')"
  echo "section '$s': $n lines before ; $([ "$b" = "$a" ] && echo IDENTICAL || echo "DIFFERENT ($d differing lines)") ($b / $a)"
done
echo "-- differing lines, all sections:"; diff "$B" "$A" | /usr/bin/grep '^[<>]' | sed -E 's/^([<>]) [0-9a-f]{56}/\1 ..../' | cut -c1-200
echo "-- real brain: lesson files (learnings/20*.md) and the rules index only"
lb="$(/usr/bin/grep -E '/0_Brain/learnings/(20[^/]*\.md|_rules_index\.tsv)$' "$B")"; la="$(/usr/bin/grep -E '/0_Brain/learnings/(20[^/]*\.md|_rules_index\.tsv)$' "$A")"
echo "lines before $(printf '%s\n' "$lb" | wc -l | tr -d ' ') after $(printf '%s\n' "$la" | wc -l | tr -d ' ') ; differing: $(diff <(printf '%s\n' "$lb") <(printf '%s\n' "$la") | /usr/bin/grep -c '^[<>]')"
diff <(printf '%s\n' "$lb") <(printf '%s\n' "$la") | /usr/bin/grep '^[<>]' | cut -c1-200
echo "-- processes: every postgres postmaster on this Mac, selected by executable, -D read"
snap="$(ps -axww -o pid=,command=)"
printf '%s\n' "$snap" | awk '$2 ~ /\/postgres$/ {for(i=3;i<=NF;i++) if($i=="-D") print $1, $(i+1)}' > "$SP/pm.txt"
echo "postmasters on this Mac: $(wc -l < "$SP/pm.txt" | tr -d ' ') ; with -D under my scratchpad: $(/usr/bin/grep -c -F "$SP" "$SP/pm.txt") ; with -D under my folder: $(/usr/bin/grep -c -F "$Q" "$SP/pm.txt") ; with -D in the lane: $(/usr/bin/grep -c -F '/2_Project_Files/brain-db/' "$SP/pm.txt") ; (control: the same snapshot sees $(printf '%s\n' "$snap" | /usr/bin/grep -c -E '(^| )(/bin/)?bash( |$)') bash processes)"
cat "$SP/pm.txt" | sed -E 's|/private/tmp/claude-501/-Volumes-DevMASTER-WEDNESDAY/||' | cut -c1-140
echo "postmaster.pid files under my scratchpad: $(find "$SP" -name postmaster.pid 2>/dev/null | wc -l | tr -d ' ')"
echo "lane cluster: postmaster.pid present: $([ -e /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/brain-db/pgdata-wednesday/postmaster.pid ] && echo YES || echo no) ; its socket directory holds: $(ls -A /tmp/wed-braindb-501-wednesday 2>&1 | wc -l | tr -d ' ') entries"
echo "df: $(df -h / | tail -1)"
