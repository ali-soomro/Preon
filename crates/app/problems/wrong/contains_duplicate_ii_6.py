# Contains Duplicate II
#
# Return True if the same number is at two different positions that are at most k
# apart. The list can be very long, so comparing every pair is too slow.
#
# [1, 2, 3, 1] and 3 -> True
#
# https://leetcode.com/problems/contains-duplicate-ii
# Press Cmd+B to run the tests.


def nearby_duplicate(a,k):
    w=set()
    for i,x in enumerate(a):
        if x in w: return True
        w.add(x)
        if len(w)>k+1: w.remove(a[i-k-1])
    return False


# ---- Tests ----


def test_example():
    assert nearby_duplicate([1, 2, 3, 1], 3) == True


def test_next_to_each_other():
    assert nearby_duplicate([1, 0, 1, 1], 1) == True


def test_too_far():
    assert nearby_duplicate([1, 2, 3, 1, 2, 3], 2) == False


def test_first_far_and_then_near():
    assert nearby_duplicate([4, 1, 2, 3, 4, 4], 1) == True


def test_one_too_far():
    assert nearby_duplicate([5, 6, 5], 1) == False


def test_zero_apart():
    assert nearby_duplicate([1, 1], 0) == False


def test_one_number():
    assert nearby_duplicate([1], 5) == False


def test_long_list():
    assert nearby_duplicate(list(range(40_000)), 40_000) == False
