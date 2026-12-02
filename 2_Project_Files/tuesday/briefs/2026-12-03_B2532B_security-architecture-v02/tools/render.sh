#!/bin/bash
# Render v0.2 the way v0.1 was rendered (render agent of 2026-12-03, its commands copied):
# docx = pandoc --reference-doc (the reference whitepaper with Datasec header/footer, images and metadata
# removed: mkref.py) then tables.py; PDF = tools/md2pdf/md2pdf.sh (pandoc html5 + headless Chrome).
# Diagrams: extract.py writes mermaid 10.9.1 pages; Chrome screenshots them into diagrams/ (done separately).
# Usage: render.sh <scratch dir>
set -euo pipefail
O="$(cd "$(dirname "$0")/.." && pwd)"; SP="$1"; N=OXPd_Security_Architecture_v0.2_DRAFT
REF="/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/kam_attachments_1203/f-ef2a44d1bb5a_HPAS_Enterprise_Architecture_Security_Reference_Design_Whitepaper_-_v1.2.docx"
python3 -I "$O/tools/mkref.py" "$REF" "$SP/datasec_ref.docx"
python3 -I "$O/tools/subst.py" "$O/$N.md" "$SP/$N.docx.md" docx "$O/"
python3 -I - "$SP/$N.docx.md" <<'PY'
import sys;p=sys.argv[1];s=open(p).read()
anchor="\n### Document control\n"
toc='''
### Contents

```{=openxml}
<w:p><w:r><w:fldChar w:fldCharType="begin" w:dirty="true"/></w:r><w:r><w:instrText xml:space="preserve"> TOC \\o "1-2" \\h \\z \\u </w:instrText></w:r><w:r><w:fldChar w:fldCharType="separate"/></w:r><w:r><w:t>[Table of contents]</w:t></w:r><w:r><w:fldChar w:fldCharType="end"/></w:r></w:p>
```

*Right-click the table of contents and choose Update Field to fill it.*
'''
assert s.count(anchor)==1; open(p,'w').write(s.replace(anchor,toc+anchor))
PY
pandoc "$SP/$N.docx.md" --resource-path="$O" -o "$O/$N.docx" --reference-doc "$SP/datasec_ref.docx"
python3 -I "$O/tools/tables.py" "$O/$N.docx"
python3 -I "$O/tools/subst.py" "$O/$N.md" "$SP/$N.md" pdf "$O/"
python3 -I - "$SP/$N.md" <<'PY'
import re,sys;p=sys.argv[1];s=open(p).read()
s,n=re.subn(r'^!\[(.*?)\]\((.*?)\)$',lambda m:f'<p><img src="{m.group(2)}" alt="{m.group(1)}" style="width:100%;height:auto;page-break-inside:avoid"></p>',s,flags=re.M)
print(n,'images');open(p,'w').write(s)
PY
bash /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tools/md2pdf/md2pdf.sh "$SP/$N.md" "$O/$N.pdf"
