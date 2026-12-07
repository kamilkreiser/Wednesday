Q=/private/tmp/ql2-68cd610; G="git -C $Q/gho"; H=68cd610ac1a5d54547917e7d088d26eca4047061; M=3266ab971e28b7827e26e761f420d412b02b1a5c; O=$Q/out_H; mkdir -p $O
RE='^apps/desktop/src-tauri/src/(launch/|commands\.rs$|lib\.rs$|tray\.rs$)|^apps/desktop/src-tauri/tests/(ln_[^/]*\.rs$|ln_support/|as_client_has_six_commands\.rs$|as_handler_list_is_closed\.rs$|as_web_view_rules\.rs$)|^apps/desktop/ui/(claude\.js|index\.html)$'
$G diff --name-only $M $H > $O/names.txt; echo "names: $(wc -l < $O/names.txt)"
echo "--filter (must be empty):"; grep -v -E "$RE" $O/names.txt; echo "filter grep exit $? (1 = nothing printed)"
echo "--control:"; (cat $O/names.txt; echo apps/desktop/ui/app.js) | grep -v -E "$RE"
echo "--lib.rs -U0:"; $G diff -U0 $M $H -- apps/desktop/src-tauri/src/lib.rs | grep -E '^[+-]' 
echo "--commands.rs numstat:"; $G diff --numstat $M $H -- apps/desktop/src-tauri/src/commands.rs
$G show "${M}:apps/desktop/src-tauri/src/commands.rs" > $O/cm.rs; $G show "${H}:apps/desktop/src-tauri/src/commands.rs" > $O/ch.rs
n=$(wc -l < $O/cm.rs | tr -d ' '); head -n $n $O/ch.rs | cmp - $O/cm.rs && echo "commands.rs: M's $n lines = H's first $n lines (cmp 0)"
echo "--new commands take only State:"; sed -n "$((n+1)),\$p" $O/ch.rs | grep -n 'pub async fn' -A2
echo "--tray.rs:"; $G show "${M}:apps/desktop/src-tauri/src/tray.rs" > $O/tm.rs; $G show "${H}:apps/desktop/src-tauri/src/tray.rs" > $O/th.rs
python3 -B - $O/tm.rs $O/th.rs <<'PY'
import sys,difflib
m=open(sys.argv[1]).read().split('\n'); h=open(sys.argv[2]).read().split('\n')
sm=difflib.SequenceMatcher(a=m,b=h,autojunk=False)
removed=[(i,m[i]) for tag,i1,i2,j1,j2 in sm.get_opcodes() if tag in('replace','delete') for i in range(i1,i2)]
print("M lines not kept verbatim (in the item's hunks):",len(removed))
for i,l in removed: print("  M:%d %s"%(i+1,l))
def arm(lines):
    s=[k for k,l in enumerate(lines) if l.strip().startswith('"start_session" => {')]
    assert len(s)==1,s; k=s[0]; out=[]
    depth=0
    for l in lines[k:]:
        out.append(l); depth+=l.count('{')-l.count('}')
        if depth==0: break
    return out
a,b=arm(m),arm(h)
open(sys.argv[1]+'.arm','w').write('\n'.join(a)); open(sys.argv[2]+'.arm','w').write('\n'.join(b))
print("start_session arm lines M/H:",len(a),len(b))
PY
cmp $O/tm.rs.arm $O/th.rs.arm && echo "start_session arm byte-equal (cmp exit 0)"
echo "--cmp control (one byte changed):"; sed 's/session_start/session_stArt/' $O/th.rs.arm > $O/ctl.arm; cmp $O/tm.rs.arm $O/ctl.arm; echo "control cmp exit $?"
echo "--index.html:"; $G diff -U0 $M $H -- apps/desktop/ui/index.html | grep -E '^(@@|[+-])'
echo "disabled added: $($G diff $M $H -- apps/desktop/ui/index.html | grep -c '^+.*disabled')"
