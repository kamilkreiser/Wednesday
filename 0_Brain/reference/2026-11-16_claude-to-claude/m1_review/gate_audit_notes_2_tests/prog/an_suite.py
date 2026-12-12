import re,sys,collections
s=open(sys.argv[1],errors='replace').read()
q1='/private/tmp/qan-190b740/list_h.txt'
print(s.split('\n')[0],'->',[l for l in s.split('\n') if re.match(r'\w{3} +\d+ \w{3} 2026|\w{3} \d+ \w{3}|\w{3} \w{3} +\d+',l)][-1:])
print([l for l in s.split('\n')[1:6]])
# split by STEP
prev=0; tot=collections.Counter()
for m in re.finditer(r'^STEP (\S+) exit (\d+)$',s,re.M):
    b=s[prev:m.start()]; prev=m.end()
    run=re.findall(r'^\s+Running .*$',b,re.M); doc=re.findall(r'^\s+Doc-tests (\S+)',b,re.M)
    res=re.findall(r'^test result: (\w+)\. (\d+) passed; (\d+) failed; (\d+) ignored',b,re.M)
    oks=len(re.findall(r'^test .* \.\.\. ok$',b,re.M)); d=[sum(int(r[i]) for r in res) for i in(1,2,3)]
    print(f'{m[1]}: exit {m[2]}; Running {len(run)} + Doc-tests {len(doc)}; results {len(res)}; passed/failed/ignored {d}; "test … ok" lines {oks}; bad {[r for r in res if r[0]!="ok"]}')
    print('    Compiling coagent:',sorted(set(re.findall(r'Compiling (coagent-\S+) v\S+ \((\S+)\)',b)))[:3],'Checking audit:',re.findall(r'Checking coagent-audit v\S+ \((\S+)\)',b),'Finished',re.findall(r'Finished .* in (.*)$',b,re.M))
print('FAILED tests',re.findall(r'^test .* FAILED$',s,re.M)); print('SKIPPED',sorted(collections.Counter(re.findall(r'.*SKIPPED.*',s)).items())[:8])
L=s.split('\n')
for i,l in enumerate(L):
    if 'panicked at' in l: print('PANIC',l[:200],'|',L[i+1][:160])
w=collections.Counter(re.findall(r'^warning: .*$|^error.*$',s,re.M)); print('warnings',dict(w))
print('void words',[x for x in ('no toolchain','is not installed','syncing channel','downloading component','installing component') if x in s])
new=['aun_r1_one_mask_across_a_split_the_narrow_pass_sees','aun_r2_an_ordinary_word_does_not_hide_another_secret_part','aun_r5_a_name_inside_an_eq_slash_value_is_still_read','aun_r7_a_window_end_inside_link_user_info_shows_none_of_it','aun_evidence_write_failing_once_keeps_the_evidence_written_before_it','aun_redaction_time_scales_linearly_on_long_names_of_ordinary_parts']
for n in new: print([l for l in L if n in l])
names=lambda t: collections.Counter(re.findall(r'^(.*): test$',t,re.M))
try:
    h=names(open(q1).read()); n=names(open('/private/tmp/qn2/list_n.txt').read())
    print('list H',sum(h.values()),'N',sum(n.values()),'removed',list((h-n).elements()),'added',list((n-h).elements()))
    h2=h.copy(); h2['qn2::planted']=1; print('control removal reported',list((h2-n).elements()))
except Exception as e: print('list',e)
