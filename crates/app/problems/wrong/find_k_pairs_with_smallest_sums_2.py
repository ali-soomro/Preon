# Find K Pairs with Smallest Sums
#
# Both lists are in order. A pair is one number from the first list and one from the
# second. Return the k pairs with the smallest sums, or all of them if there are fewer
# than k. Any order is fine, and so is any choice between equal sums.
#
# [1, 7, 11] and [2, 4, 6] with k = 3 -> [1, 2], [1, 4], [1, 6]
#
# https://leetcode.com/problems/find-k-pairs-with-smallest-sums
# Press Cmd+B to run the tests, which are in tests/test_find_k_pairs_with_smallest_sums.py.


def smallest_pairs(first, second, k):
    i = j = 0; answer = []
    while len(answer) < k:
        answer.append([first[i], second[j]])
        if i + 1 == len(first) and j + 1 == len(second): break
        if j + 1 == len(second) or i + 1 < len(first) and first[i + 1] + second[j] < first[i] + second[j + 1]: i += 1
        else: j += 1
    return answer
