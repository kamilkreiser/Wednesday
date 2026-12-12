import sys
for blk in open(sys.argv[1], encoding='utf-8').read().split('\n%%\n'):
    print([len(l) for l in blk.split('\n') if l])
