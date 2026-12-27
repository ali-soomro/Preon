# Median of Two Sorted Arrays
#
# Both lists are in order, and one of them can be empty. Return the median of all the
# numbers together: the one in the middle, or the average of the two in the middle.
# Don't look at every number. Taking a slice counts as looking at everything in it.
#
# [1, 3] and [2] -> 2, and [1, 2] and [3, 4] -> 2.5
#
# https://leetcode.com/problems/median-of-two-sorted-arrays
# Press Cmd+B to run the tests, which are in tests/test_median_of_two_sorted_arrays.py.


def median(a,b):
    from bisect import bisect_left,bisect_right
    def kth(k):
        for x,y,f in((a,b,bisect_left),(b,a,bisect_right)):
            lo,hi=0,len(x)-1
            while lo<=hi:
                i=(lo+hi)//2; v=x[i]; r=i+f(y,v)
                if r==k: return v
                if r<k: lo=i+1
                else: hi=i-1
    n=len(a)+len(b)
    return (kth((n-1)//2)+kth(n//2))/2
