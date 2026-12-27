# Summary Ranges
#
# The numbers are in order and all different. Describe them as briefly as you can:
# write "2->5" for numbers that follow each other, from the first to the last, and
# just "7" for one on its own. Return the texts in order. The numbers can be as small
# and as big as fits in 32 bits.
#
# [0, 1, 2, 4, 5, 7] -> ["0->2", "4->5", "7"]
#
# https://leetcode.com/problems/summary-ranges
# Press Cmd+B to run the tests, which are in tests/test_summary_ranges.py.


def describe(n):
    out=[]; s=None
    for i,x in enumerate(n):
        if not s: s=x
        if i+1==len(n) or n[i+1]!=x+1: out.append(str(x) if s==x else f"{s}->{x}"); s=None
    return out
