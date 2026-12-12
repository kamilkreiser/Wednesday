# usage: mut.py <name> [apply <copy>] : counts the anchor in Q/h (must be 1); with apply, edits <copy> and counts after
import sys
Q='/private/tmp/qapn-6c2db79'; S='apps/desktop/src-tauri/src/'
MUT={
# BM-1: the name/text rule (any path holding a folder named .claude) dropped from the Claude class
'forbidden':(S+'service/workfolder.rs','    if checks::forbidden(work, env).is_err() || claude.iter().any(|c| inside(c)) {\n','    let _ = checks::forbidden;\n    if claude.iter().any(|c| inside(c)) {\n'),
# BM-2: the uninstall's data step asks nothing about a program that answers
'noprogram':(S+'service/mod.rs','        no_program && no_relay && self.relay_pid().is_none()\n','        let _ = no_program;\n        no_relay && self.relay_pid().is_none()\n'),
# BM-3: End's restart meets a program that is not the app's: the not-ours line is written over
'notours':(S+'service/mod.rs','                                if !self.found(st, s) {\n                                    return Ok(done.ended);\n                                }\n                                None\n','                                let _ = self.found(st, s);\n                                None\n'),
}
def lines(tree,f,a,b): return ''.join(open(Q+'/'+tree+'/'+f,encoding='utf8').read().splitlines(True)[a-1:b])
SM=S+'service/mod.rs'
def s1():
    L=open(Q+'/h/'+SM,encoding='utf8').read().splitlines(True)
    i=[k for k,l in enumerate(L) if l.startswith('                    // A program is started only over nothing')]; assert len(i)==1; i=i[0]
    j=next(k for k in range(i,len(L)) if L[k]=='                    };\n')
    return ''.join(L[i:j+1]), (i+1,j+1)
XS1,XR=s1()
MUT.update({
'X-S1':(SM,XS1+'                    if let Some(relay) = start {\n',lines('b',SM,1461,1465)),
'X-U1':(S+'service/uninstall.rs','    if *coagent != home.join("Library/Application Support/CoAgent") {\n        return Err(UninstallError::Data);\n    }\n',''),
'X-B1':(S+'launch/mod.rs','    if os != Os::Mac {\n        return None;\n    }\n    let tail = ','    if os != Os::Mac {\n        return None;\n    }\n    return None;\n    let tail = '),
'X-W1a':(SM,'let a = self.mac_start_args(relay.as_ref())?;','let a = self.mac_args_now(relay.as_ref())?;'),
'X-W1b':(SM,'if let Err(e) = self.mac_start_args(None) {','if let Err(e) = self.mac_args_now(None) {'),
'Y-NR':(SM,'        no_program && no_relay && self.relay_pid().is_none()\n','        no_program && no_relay\n'),
})
def count(tree,f,t): return open(f'{tree}/{f}','rb').read().count(t.encode())
if __name__=='__main__':
    m=sys.argv[1]; f,a,b=MUT[m]
    print(m,f,'anchor in Q/h:',count(Q+'/h',f,a),'edited text in Q/h:',count(Q+'/h',f,b))
    if len(sys.argv)>2:
        c=sys.argv[3]; assert c.startswith(Q+'/') and c!=Q+'/h'
        s=open(f'{c}/{f}','rb').read(); assert s.count(a.encode())==1
        s=s.replace(a.encode(),b.encode()); open(f'{c}/{f}','wb').write(s)
        print('after in copy: anchor',count(c,f,a),'edited',count(c,f,b))
