p='/private/tmp/qn2/prog/verdict_body.md'; s=open(p).read()
for o,n in [
 ('pass every test of the files that test it (NO GO, N2):','pass every test of the whole audit crate (NO GO, N2):'),
 ('- **What is protected today.** Everything that was hidden before this round is still hidden: we compared about 142,000 samples and found no difference. All the project\'s tests pass.','- **What is protected today.** As far as we can tell, everything that was hidden before this round is still hidden: we compared about 142,000 samples and found no difference. Every test we ran on this version passes.'),
 ('would be lost (made again in two minutes from the inputs\' programs, which are in the evidence folder).','would be lost (made again in two minutes from the inputs\' programs, which are in the evidence folder), and so would the 216 single row logs of the red script (18 MB, `Q/redlogs`; `r/red.log` and the green run\'s log are kept).'),
]:
    assert s.count(o)==1,o; s=s.replace(o,n)
open(p,'w').write(s)
