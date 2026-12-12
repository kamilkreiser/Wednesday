import sys
B = '/Volumes/Laptop-DEV/FRIDAY/2_Project_Files/friday/briefs_drafts/'
src = open(B + '_scratch_KT4_verify.py', encoding='utf-8').read()
src = src.replace("2026-12-12_coagent_KT4-fixorder_candidate_UNREAD-BY-FRIDAY.md", sys.argv[1])
src = src.replace("'_scratch_KT4_'", "'_scratch_KT4-reader_'").replace("_scratch_KT4_swaptest", "_scratch_KT4-reader_swaptest").replace("_scratch_KT4_p1_", "_scratch_KT4-reader_p1_")
src += "\nfor k in ('p1_new','p2_new','p3_new','p4_new'):\n    print('widths', k, [len(l) for l in one[k].decode().split('\\n') if l])\nprint('blockB text', blkB.decode()[:120])\n"
sys.argv = ['v']
exec(compile(src, 'v', 'exec'), {'__name__': '__main__'})
