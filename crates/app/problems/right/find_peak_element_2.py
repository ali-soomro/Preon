# Find Peak Element
#
# A peak is a number that's bigger than those next to it. The first and last number
# only need to be bigger than their one neighbour. Neighbours are never equal. Return
# the position of a peak. If there are several, any one is fine. Don't look at every
# number. Taking a slice counts as looking at everything in it.
#
# [1, 2, 3, 1] -> 2
#
# https://leetcode.com/problems/find-peak-element
# Press Cmd+B to run the tests, which are in tests/test_find_peak_element.py.


def find_peak(a):
    n=len(a)
    if n==1: return 0
    if a[0]>a[1]: return 0
    if a[n-1]>a[n-2]: return n-1
    lo,hi=1,n-2
    while lo<=hi:
        m=(lo+hi)//2
        if a[m]>a[m-1] and a[m]>a[m+1]: return m
        elif a[m]<a[m+1]: lo=m+1
        else: hi=m-1
