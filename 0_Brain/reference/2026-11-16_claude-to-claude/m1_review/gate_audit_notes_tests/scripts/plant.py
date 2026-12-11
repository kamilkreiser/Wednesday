# usage: plant.py SRC_TREE DST_TREE FILE(rel) then pairs old,new given in the spec table below by name
import sys, shutil, os, subprocess
Q='/private/tmp/qan-190b740'; H=Q+'/h/crates/coagent-audit/src/'
SPEC={
 'pl1':('rdh','redact.rs',[("        SENSITIVE_NAME_PARTS.iter().any(|p| {","        SENSITIVE_NAME_PARTS.iter().any(|p| { if *p == \"key\" { return parts.iter().any(|&(s, e)| &lower[s..e] == b\"key\"); }")]),
 'pl2':('rdh','redact.rs',[("        out.push_str(MASK);\n        pos = e;\n","        out.push_str(MASK);\n        out.extend(text[s..e].chars().filter(|c| is_kept_invisible(*c)));\n        pos = e;\n")]),
 'pl3':('rdh','redact.rs',[("    let Some(cut) = raw.as_bytes()[..end]","    let Some(cut) = raw.as_bytes()[..]"),("    truncate(&short[..same])","    truncate(&short)")]),
 'pl4':('rdh','redact.rs',[("        let narrow = Stripped::new(text, is_format_char);\n        let mut ranges = narrow.map_back(&patterns::find(&narrow.text));\n","        let mut ranges: Vec<(usize, usize)> = Vec::new();\n")]),
 'x1':('rdh','redact.rs',[("            Some(last) if only_invisible(last.1, s) => last.1 = e,","            Some(last) if last.1 == s => last.1 = e,")]),
 'x2':('rdh','redact.rs',[("                            s <= at\n                                && at + p.len() <= e\n                                && ORDINARY_PASS_WORDS","                            ORDINARY_PASS_WORDS")]),
 'x3':('rdh','redact.rs',[("        !(c.is_ascii_alphanumeric() || matches!(c, b'-' | b'_' | b'.' | b'/'))","        c.is_ascii() && !(c.is_ascii_alphanumeric() || matches!(c, b'-' | b'_' | b'.' | b'/'))")]),
 'x4':('rdh','redact.rs',[("                        slash_to = v.1;","                        masked_to = v.1;")]),
 'x5':('rdh','redact.rs',[("    truncate(&short[..same])","    truncate(&short)")]),
 'x6':('sdh','session.rs',[("        self.drop_unused_chain(head.author, fresh, answer.is_err());","")]),
 'x7':('sdh','session.rs',[("                        Err(_) => {}","                        Err(_) => self.conflict = Some(ev.offered.clone()),")]),
 'x8':('sdh','session.rs',[("                failed = Some(e);\n                break;\n","                failed = Some(e);\n")]),
 'x9':('sdh','session.rs',[("        if let Err(e) = self.write(k, &r) {\n            if cfg!(coagent_audit_red = \"evidence_store_error_answered\") {\n                return Err(e);\n            }\n            return refuse(e, found);\n        }","        if let Err(e) = self.write(k, &r) {\n            return Err(e);\n        }")]),
 'x10':('sdh','session.rs',[("                return Ok(head.countersign_held(id, held)?);\n            }\n            Err(ReceiveError::Fork(ev)) => {\n                self.keep_evidence(&ev, Some(author))?;","                return Ok(head.countersign_held(id, held)?);\n            }\n            Err(ReceiveError::Fork(ev)) => {\n                self.store_evidence(&ev, Some(author))?;")]),
 'pls1':('sdh','session.rs',[("        if !fresh || !refused || cfg!(coagent_audit_red = \"empty_chain_left\") {\n","        if !refused || cfg!(coagent_audit_red = \"empty_chain_left\") {\n"),("        if unused {\n","        if unused || refused {\n")]),
}
for name in sys.argv[1:]:
    src,f,edits=SPEC[name]; dst=Q+'/'+name
    s=open(H+f).read()  # counts against Q/h as it stands
    for old,new in edits:
        c=s.count(old); print(f'{name}: anchor count in Q/h/{f} = {c}'); assert c==1
    subprocess.run(['cp','-a',Q+'/'+src,dst],check=True)
    p=dst+'/crates/coagent-audit/src/'+f; t=open(p).read()
    for old,new in edits: assert t.count(old)==1; t=t.replace(old,new)
    open(p,'w').write(t)
    if name=='x10': print('  control: keep_evidence line count in Q/h =',s.count('                self.keep_evidence(&ev, Some(author))?;'))
    if name=='pl2': print('  control: push_str(MASK) alone count =',s.count('        out.push_str(MASK);'))
