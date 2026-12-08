import re,sys
setup=open(sys.argv[1]).read(); html=open(sys.argv[2]).read(); diff=open(sys.argv[3]).read()
plant = len(sys.argv)>4
if plant: setup += '\n$("qz-planted-unknown").hidden = true;\n'
looked=set(re.findall(r'\$\("([^"]+)"\)',setup)) | set(re.findall(r'\bsay\("([^"]+)"',setup))
ids=re.findall(r'\bid="([^"]+)"',html)
bad=0
for i in sorted(looked):
    c=ids.count(i)
    print(f"lookup {i}: {c} in index.html"); bad+= (c!=1)
added=set()
for l in diff.split('\n'):
    if l.startswith('+') and not l.startswith('+++'):
        added|=set(re.findall(r'\bid="([^"]+)"',l))
for i in sorted(added):
    print(f"added id {i}: looked up by setup.js: {i in looked}; count {ids.count(i)}")
print("RESULT", "FAIL" if bad else "OK", bad)
