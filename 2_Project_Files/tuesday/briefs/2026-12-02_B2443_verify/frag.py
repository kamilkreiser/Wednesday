import zipfile,re,subprocess
D='/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/1_Project_Definition/Design/'
def word(p):
    x=zipfile.ZipFile(p).read('word/document.xml').decode()
    ps=re.findall(r'<w:p[ >].*?</w:p>',x,re.S)
    return '\n'.join(''.join(re.findall(r'<w:t[^>]*>([^<]*)</w:t>',q)) for q in ps).replace('&amp;','&').replace('&apos;',"'").replace('&quot;','"').replace('&lt;','<').replace('&gt;','>')
def pdf(p):
    t=subprocess.run(['/opt/homebrew/bin/pdftotext',p,'-'],capture_output=True,text=True).stdout
    return re.sub(r'\s+',' ',t)
chk={'02_architecture':['OXPD2-66','Panel profiles','Embedded design system','SEC-01','C-143 answer 2','tries the frame first',"Target HP's 1.9",'zzqxnonexist'],
'03_plan-of-attack-and-build':['OXPD2-83','OXPD2-66','Panel profiles','SEC-01','Approval points A to D','C-143 answer 1','tries the frame first',"Target HP's 1.9",'zzqxnonexist']}
for b,ks in chk.items():
    for ext,fn in (('docx',word),('pdf',pdf)):
        t=fn(D+b+'.'+ext).replace('’',"'")
        print(b,ext,{k:t.count(k) for k in ks})
