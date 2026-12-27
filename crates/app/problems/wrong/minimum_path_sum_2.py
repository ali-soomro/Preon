# Minimum Path Sum
#
# Go from the top left to the bottom right of the grid, moving only right or down.
# Return the smallest sum of the numbers on the way, including the first and the last.
#
# [[1, 3, 1], [1, 5, 1], [4, 2, 1]] -> 7, along 1, 3, 1, 1, 1
#
# https://leetcode.com/problems/minimum-path-sum
# Press Cmd+B to run the tests, which are in tests/test_minimum_path_sum.py.


def cheapest_path(g):
    import heapq
    R,C=len(g),len(g[0]); h=[(g[0][0],0,0)]; seen=set()
    while h:
        d,r,c=heapq.heappop(h)
        if (r,c)==(R-1,C-1): return d
        if (r,c) in seen: continue
        seen.add((r,c))
        for a,b in((r+1,c),(r-1,c),(r,c+1),(r,c-1)):
            if 0<=a<R and 0<=b<C: heapq.heappush(h,(d+g[a][b],a,b))
