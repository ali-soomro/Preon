# Minimum Genetic Mutation
#
# A gene is eight letters, each A, C, G or T. One change replaces one letter, and the
# result must be in the bank. Return the fewest changes that turn start into end, or
# -1 if there's no way. The start needn't be in the bank.
#
# https://leetcode.com/problems/minimum-genetic-mutation
# Press Cmd+B to run the tests, which are in tests/test_minimum_genetic_mutation.py.


def fewest_changes(s,e,bank):
    seen=set(); best=[99]
    def go(g,d):
        if g==e: best[0]=min(best[0],d); return
        seen.add(g)
        for b in bank:
            if b not in seen and sum(x!=y for x,y in zip(g,b))==1: go(b,d+1)
    go(s,0); return best[0] if best[0]<99 else -1
