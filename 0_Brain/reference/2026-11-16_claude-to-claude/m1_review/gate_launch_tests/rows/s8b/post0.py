import os
p=os.path.join('/private/tmp/ql2-68cd610/hm/s8b/Library/Application Support/CoAgent','settings.json'); q='/private/tmp/ql2-68cd610/out/'+os.path.basename('/private/tmp/ql2-68cd610/rows/s8b')+'_settings_prev.json'
os.rename(p,q)
head=b'{"v":1,"workspace":"'+os.fsencode('/private/tmp/ql2-68cd610/ws/s8b/w')+b'","exclude":""'; tail=b'}'
n=4097-len(head)-len(tail)
c=head+b' '*n+tail
assert len(c)==4097
open(p,'wb').write(c); os.chmod(p,0o600)
