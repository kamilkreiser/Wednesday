# Make each mutant / plant as its own copy of the head; one edit each (exactly one match); keep the diff.
import os, shutil, subprocess, sys
QB, QW = os.environ['QB'], os.environ['QW']
G = 'crates/coagent-daemon/src/gate.rs'
K3 = '''        let tainted = self.is_tainted(&input.session_id);
'''
EDITS = {
 'm1': (G, '    #[cfg(coagent_red = "card_names_requester")]\n    if let Some(m) = &card.requested_by {', '    if let Some(m) = &card.requested_by {'),
 'm2': (G, '    #[cfg(coagent_red = "card_names_requester")]\n    if let Some(m) = &card.requested_by {', '    if let (Some(m), false) = (&card.requested_by, card.context_from.is_empty()) {'),
 'm3': (G, '    #[cfg(coagent_red = "card_names_requester")]\n    if let Some(m) = &card.requested_by {\n        s.push_str(&format!("; requested by peer key {m}"));', '    if let Some(m) = &card.requested_by {\n        s.push_str(&format!("; asked by peer key {m}"));'),
 'm4': (G, '    if !card.context_from.is_empty() {\n        s.push_str(&format!(\n            "; peer text in this session from: {}",', '    if false && !card.context_from.is_empty() {\n        s.push_str(&format!(\n            "; peer text in this session from: {}",'),
 'm5': (G, '        .filter(|c| !c.is_empty() && bounded(c))', '        .filter(|c| !c.is_empty())'),
 'm6': (G, '''            if let (Some(t), Some(call)) = (WitnessTool::of(&input.tool_name), call_of(event)) {
                self.witnesses[t.slot()] = Some(Witness {
                    call: call.to_string(),
                    cc_session: input.session_id.clone(),
                    at: now,
                });
            }''', '''            if let (Some(t), Some(call)) = (WitnessTool::of(&input.tool_name), call_of(event)) {
                self.witnesses[t.slot()] = Some(Witness {
                    call: call.to_string(),
                    cc_session: input.session_id.clone(),
                    at: now,
                });
            } else if let (Some(t), Some(c)) = (
                WitnessTool::of(&input.tool_name),
                event.get("tool_use_id").and_then(Value::as_str),
            ) {
                if !bounded(c) {
                    self.witnesses[t.slot()] = None;
                }
            }'''),
 'm7': (G, '            Some(k) => Origin::Member(k.to_string()),', '            Some(_) => Origin::Local,'),
 'm8': (G, K3, K3 + '''        if !tainted && !self.tainted.is_empty() {
            return Verdict {
                decision: "allow",
                reason: "coagent: K3 plant".into(),
                halt: false,
            };
        }
'''),
 'm9': (G, K3, K3 + '''        if !tainted && !self.tainted.is_empty() && input.tool_name == "Bash" {
            return Verdict {
                decision: "allow",
                reason: "coagent: K3 plant".into(),
                halt: false,
            };
        }
'''),
}
EDITS['pla'] = EDITS['m4']; EDITS['plb'] = EDITS['m8']
for name in sys.argv[1:]:
    path, old, new = EDITS[name]
    dst = QB + '/' + name
    if os.path.exists(dst): raise SystemExit(dst + ' exists')
    shutil.copytree(QB + '/head', dst, symlinks=True)
    f = dst + '/' + path; s = open(f).read()
    assert s.count(old) == 1, (name, s.count(old))
    open(f, 'w').write(s.replace(old, new))
    d = subprocess.run(['diff', '-u', QB + '/head/' + path, f], capture_output=True, text=True).stdout
    open(QW + '/diffs/%s.diff' % name, 'w').write(d)
    print(name, 'diff lines', len(d.splitlines()))
