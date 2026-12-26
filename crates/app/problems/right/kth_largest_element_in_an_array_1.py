# Kth Largest Element in an Array
#
# Return the k-th biggest number, where 1 means the biggest. Equal numbers each count.
# Try it without putting the whole list in order.
#
# [3, 2, 1, 5, 6, 4] and 2 -> 5
#
# https://leetcode.com/problems/kth-largest-element-in-an-array
# Press Cmd+B to run the tests.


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


# ---- Tests ----


def test_example():
    assert kth_largest([3, 2, 1, 5, 6, 4], 2) == 5


def test_equal_numbers_count():
    assert kth_largest([3, 2, 3, 1, 2, 4, 5, 5, 6], 4) == 4


def test_one_number():
    assert kth_largest([1], 1) == 1


def test_the_smallest():
    assert kth_largest([7, 3, 9], 3) == 3


def test_negative_numbers():
    assert kth_largest([-1, -5, -3], 2) == -3


def test_all_equal():
    assert kth_largest([2, 2, 2], 2) == 2


def test_many_numbers():
    assert kth_largest([i * 7_919 % 100_003 for i in range(100_003)], 1_000) == 99_003
