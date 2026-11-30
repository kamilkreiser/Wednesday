OUT="$1"; R="/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/2_Project_Files"; F=/Volumes/Laptop-DEV/FRIDAY
s() { repo="$1"; mode="$2"; q="$3"
  echo "=== $mode '$q' in $repo"
  git --no-optional-locks -C "$repo" log --all --date=iso-strict --format='@%h %ad %s' --name-only "$mode" "$q" $4 2>&1 | python3 -B -I -c '
import sys
blocks=[]
for l in sys.stdin.read().split("\n"):
    if l.startswith("@"): blocks.append([l[:220]])
    elif l and blocks: blocks[-1].append(l)
    elif l: print(l)
blocks.sort(key=lambda b:b[0].split(" ")[1])
print("commits:",len(blocks))
for b in blocks[:8]:
    print(b[0]); [print("    ",x) for x in b[1:9]]
'
}
for q in 'takes no arguments' 'literally true' 'takes no argumentz'; do s "$R" -S "$q"; s "$F" -S "$q"; done
for q in 'no arguments' 'literally true' 'refusal text' 'no argumentz'; do s "$R" --grep "$q" -i; s "$F" --grep "$q" -i; done
for q in 'requested by peer key' 'requested by' 'requested_by' 'requested by peer kez'; do s "$R" -S "$q"; s "$F" -S "$q"; done
for q in 'requested by' 'requester' 'own window' 'peer key' 'requested bz'; do s "$R" --grep "$q" -i; s "$F" --grep "$q" -i; done
echo DONE
