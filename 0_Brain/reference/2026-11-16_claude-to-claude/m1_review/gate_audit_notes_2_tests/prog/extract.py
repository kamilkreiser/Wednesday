# Extract every string literal of the crate's test files at H (Q/h). Rule: Rust "..." and b"..." with escapes
# \n \r \t \0 \\ \" \' \u{..} \x.. and line-continuation backslash decoded; raw r#"..."# / br"..." taken as written;
# comments (// and /* */) and char literals skipped. Non-UTF-8 (b"" with \x80+) dropped. Empty strings dropped.
import sys, glob, os, re
root=sys.argv[1]; out=sys.argv[2]
files=sorted(glob.glob(root+'/crates/coagent-audit/tests/**/*.rs',recursive=True))
lits=[]
def parse(s):
    i=0;n=len(s);res=[]
    while i<n:
        c=s[i]
        if s.startswith('//',i): i=s.find('\n',i); i=n if i<0 else i; continue
        if s.startswith('/*',i):
            d=1;i+=2
            while i<n and d:
                if s.startswith('/*',i): d+=1;i+=2
                elif s.startswith('*/',i): d-=1;i+=2
                else: i+=1
            continue
        m=re.match(r'b?r(#*)"',s[i:i+12]) if c in 'rb' and (i==0 or not (s[i-1].isalnum() or s[i-1]=='_')) else None
        if m:
            h=m.group(1); st=i+m.end(); en=s.find('"'+h,st); res.append(s[st:en]); i=en+1+len(h); continue
        if c=="'" :
            m=re.match(r"'(\\u\{[0-9a-fA-F]+\}|\\x[0-9a-fA-F]{2}|\\.|[^\\'])'",s[i:i+14])
            if m: i+=m.end(); continue
            i+=1; continue
        if c=='"' or (c=='b' and i+1<n and s[i+1]=='"' and not(i>0 and (s[i-1].isalnum() or s[i-1]=='_'))):
            i+= 2 if c=='b' else 1; buf=[]
            while i<n and s[i]!='"':
                if s[i]=='\\':
                    e=s[i+1]
                    if e=='n': buf.append('\n');i+=2
                    elif e=='r': buf.append('\r');i+=2
                    elif e=='t': buf.append('\t');i+=2
                    elif e=='0': buf.append('\0');i+=2
                    elif e in '\\"\'': buf.append(e);i+=2
                    elif e=='u': j=s.find('}',i); buf.append(chr(int(s[i+3:j],16))); i=j+1
                    elif e=='x': buf.append(chr(int(s[i+2:i+4],16))); i+=4
                    elif e=='\n':
                        i+=2
                        while i<n and s[i] in ' \t\n\r': i+=1
                    else: buf.append('\\'+e); i+=2
                else: buf.append(s[i]); i+=1
            res.append(''.join(buf)); i+=1; continue
        i+=1
    return res
per={}
for f in files:
    L=parse(open(f,encoding='utf-8').read()); per[os.path.relpath(f,root)]=len(L); lits+=L
seen=set(); uniq=[]
for x in lits:
    if x and x not in seen:
        try: x.encode('utf-8'); seen.add(x); uniq.append(x)
        except UnicodeEncodeError: pass
with open(out,'w') as w:
    for x in uniq: w.write(x.encode('utf-8').hex()+'\n')
print('files',len(files),'literals',len(lits),'unique non-empty',len(uniq))
