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
    p=a[0]; big=[x for x in a if x>p]; eq=a.count(p)
    if k<=len(big): return kth_largest(big,k)
    if k<=len(big)+eq: return p
    return kth_largest([x for x in a if x<p],k-len(big)-eq)
