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
    lo,hi=0,len(a)-1
    while lo<=hi:
        m=(lo+hi)//2
        l=m==0 or a[m]>a[m-1]
        r=m==len(a)-1 or a[m]>a[m+1]
        if l and r: return m
        if m<len(a)-1 and a[m+1]>a[m]: lo=m+1
        else: hi=m-1
