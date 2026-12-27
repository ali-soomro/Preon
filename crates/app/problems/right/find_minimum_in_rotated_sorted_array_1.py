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
    lo,hi=0,len(a)-1
    if a[lo]<=a[hi]: return a[lo]
    while lo<=hi:
        m=(lo+hi)//2
        if a[m]>a[m+1]: return a[m+1]
        if a[m-1]>a[m]: return a[m]
        if a[m]>a[0]: lo=m+1
        else: hi=m-1
