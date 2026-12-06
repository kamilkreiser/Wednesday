import re,datetime
p=re.compile(r'^-?[0-9]{1,15}(\.[0-9]{1,15})?\Z')
for t in ('123456789012345','123456789012345.123456789012345','1234567890123456','0.1234567890123456','12345678.12345678'):
    print(t,'admitted',bool(p.match(t)),'double',repr(float(t)) if p.match(t) else '-')
