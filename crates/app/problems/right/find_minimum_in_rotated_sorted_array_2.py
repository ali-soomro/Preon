# Find Minimum in Rotated Sorted Array
#
# A list of different numbers was in order, and then some of them were moved from the
# start to the end, or none. Return the smallest number. Halve what's left to search
# each time, instead of looking at every number. Taking a slice counts as looking at
# everything in it.
#
# [3, 4, 5, 1, 2] -> 1
#
# https://leetcode.com/problems/find-minimum-in-rotated-sorted-array
# Press Cmd+B to run the tests, which are in tests/test_find_minimum_in_rotated_sorted_array.py.


def smallest(a):
    lo,hi=0,len(a)-1; best=a[0]
    while lo<=hi:
        if a[lo]<a[hi]: return min(best,a[lo])
        m=(lo+hi)//2; best=min(best,a[m])
        if a[m]>=a[lo]: lo=m+1
        else: hi=m-1
    return best
