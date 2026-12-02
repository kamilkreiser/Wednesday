import json,sys,re,base64,gzip,hashlib
msg=json.load(open(sys.argv[1]))["value"][0]["message"]
b=re.search(r"== H gz-b64 begin\n(.*?)\n== H gz-b64 end",msg,re.S).group(1)
t=gzip.decompress(base64.b64decode(b.replace("\n","")))
print(len(t),hashlib.sha256(t).hexdigest()[:16],file=sys.stderr)
sys.stdout.write(t.decode())
