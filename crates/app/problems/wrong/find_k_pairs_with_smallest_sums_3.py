# Find K Pairs with Smallest Sums
#
# Both lists are in order. A pair is one number from the first list and one from the
# second. Return the k pairs with the smallest sums, or all of them if there are fewer
# than k. Any order is fine, and so is any choice between equal sums.
#
# [1, 7, 11] and [2, 4, 6] with k = 3 -> [1, 2], [1, 4], [1, 6]
#
# https://leetcode.com/problems/find-k-pairs-with-smallest-sums
# Press Cmd+B to run the tests.


def smallest_pairs(a,b,k):
    i=j=0; out=[]
    while len(out)<k and i<len(a) and j<len(b):
        out.append((a[i],b[j]))
        if j+1<len(b) and (i+1==len(a) or b[j+1]<=a[i+1]): j+=1
        else: i+=1
    return out


# ---- Tests ----


def check(first, second, k, sums):
    pairs = [tuple(pair) for pair in smallest_pairs(first, second, k)]
    for a, b in pairs:
        assert pairs.count((a, b)) <= first.count(a) * second.count(b), f"{a} and {b} can't be paired that often"
    assert sorted(a + b for a, b in pairs) == sums


def test_example():
    check([1, 7, 11], [2, 4, 6], 3, [3, 5, 7])


def test_equal_numbers():
    check([1, 1, 2], [1, 2, 3], 2, [2, 2])


def test_fewer_than_k():
    check([1, 2], [3], 3, [4, 5])


def test_only_one():
    check([5], [6], 1, [11])


def test_negative_numbers():
    check([-5, 0], [1, 2], 3, [-4, -3, 1])


def test_from_both_lists():
    check([1, 2, 3], [1, 2, 3], 6, [2, 3, 3, 4, 4, 4])


def test_long_lists():
    check(list(range(1_500)), list(range(1_500)), 6, [0, 1, 1, 2, 2, 2])


def test_all_equal():
    check([1, 1], [1, 1], 4, [2, 2, 2, 2])
