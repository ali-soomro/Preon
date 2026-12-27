# Minimum Size Subarray Sum
#
# Find the shortest run of neighbouring numbers that adds up to the target or more.
# Return its length, or 0 if there isn't one. All the numbers are above zero. The list
# can be very long, so trying every start and end is too slow.
#
# 7 and [2, 3, 1, 2, 4, 3] -> 2, for 4 + 3
#
# https://leetcode.com/problems/minimum-size-subarray-sum
# Press Cmd+B to run the tests, which are in tests/test_minimum_size_subarray_sum.py.


def shortest_run(t,n):
    i,j=0,len(n)-1; s=sum(n)
    if s<t: return 0
    while True:
        if n[i]<=n[j]:
            if s-n[i]<t: break
            s-=n[i]; i+=1
        else:
            if s-n[j]<t: break
            s-=n[j]; j-=1
    return j-i+1
