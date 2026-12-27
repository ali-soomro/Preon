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


def smallest_pairs(a,b,k):
    i=j=0; out=[]
    while len(out)<k and i<len(a) and j<len(b):
        out.append((a[i],b[j]))
        if j+1<len(b) and (i+1==len(a) or b[j+1]<=a[i+1]): j+=1
        else: i+=1
    return out
