# usage: rows.py <run.py file> <identity_file.rs file>  -> rows by ast, anchor counts for rows naming identity_file.rs
import ast,sys
src=open(sys.argv[1]).read(); idf=open(sys.argv[2]).read()
mod=ast.parse(src); consts={}
for n in mod.body:
    if isinstance(n,ast.Assign) and len(n.targets)==1 and isinstance(n.targets[0],ast.Name):
        try: consts[n.targets[0].id]=ast.literal_eval(n.value)
        except Exception: pass
def ev(node):
    if isinstance(node,ast.BinOp) and isinstance(node.op,ast.Add): return ev(node.left)+ev(node.right)
    if isinstance(node,ast.Name): return consts[node.id]
    return ast.literal_eval(node)
Mnode=[n for n in mod.body if isinstance(n,ast.Assign) and getattr(n.targets[0],'id',None)=='M'][0]
rows=[tuple(ev(e) for e in t.elts) for t in Mnode.value.elts]
print('rows',len(rows))
idrows=[r for r in rows if r[3].endswith('identity_file.rs')]
print('rows naming identity_file.rs',len(idrows))
bad=0
for r in idrows:
    c=idf.count(r[4]); 
    if c!=1: bad+=1
    print(r[0],'count',c, '| new', repr(r[5])[:60], '| args', r[6])
print('anchors not 1:',bad)
import json; json.dump([list(r) for r in rows],open(sys.argv[3],'w')) if len(sys.argv)>3 else None
