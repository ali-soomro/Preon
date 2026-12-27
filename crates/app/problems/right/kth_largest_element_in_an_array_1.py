# Kth Largest Element in an Array
#
# Return the k-th biggest number, where 1 means the biggest. Equal numbers each count.
# Try it without putting the whole list in order.
#
# [3, 2, 1, 5, 6, 4] and 2 -> 5
#
# https://leetcode.com/problems/kth-largest-element-in-an-array
# Press Cmd+B to run the tests, which are in tests/test_kth_largest_element_in_an_array.py.


def kth_largest(a,k):
    a=a[:]; k=len(a)-k; lo,hi=0,len(a)-1
    while True:
        p=a[hi]; s=lo
        for i in range(lo,hi):
            if a[i]<p: a[i],a[s]=a[s],a[i]; s+=1
        a[s],a[hi]=a[hi],a[s]
        if s==k: return p
        if s<k: lo=s+1
        else: hi=s-1
