# sum every `test result` line of a cargo test log; count `Running` targets; list test names
import re, sys
t = open(sys.argv[1]).read()
P = F = I = 0
for m in re.finditer(r'test result: \w+\. (\d+) passed; (\d+) failed; (\d+) ignored', t):
    P += int(m[1]); F += int(m[2]); I += int(m[3])
run = len(re.findall(r'^\s+Running ', t, re.M)); doc = len(re.findall(r'^\s+Doc-tests ', t, re.M))
names = sorted(set(re.findall(r'^test (\S+) \.\.\. ', t, re.M)))
print(f'{sys.argv[1].split("/")[-1]}: passed {P} failed {F} ignored {I}; Running targets {run}; Doc-tests {doc}; test names {len(names)}')
if len(sys.argv) > 2: open(sys.argv[2], 'w').write('\n'.join(names) + '\n')
