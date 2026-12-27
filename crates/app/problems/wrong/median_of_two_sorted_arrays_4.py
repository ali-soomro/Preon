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
    m,n=len(a),len(b); half=(m+n+1)//2; lo,hi=0,m; inf=float('inf')
    while lo<=hi:
        i=(lo+hi)//2; j=half-i
        al=a[i-1] if i>0 else -inf; ar=a[i] if i<m else inf
        bl=b[j-1] if j>0 else -inf; br=b[j] if j<n else inf
        if al<=br and bl<=ar:
            if (m+n)%2: return max(al,bl)
            return (max(al,bl)+min(ar,br))/2
        if al>br: hi=i-1
        else: lo=i+1
