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
    import heapq
    h=[(a[0]+b[0],0,0)]; seen=set(); out=[]
    while h and len(out)<k:
        s,i,j=heapq.heappop(h); out.append((a[i],b[j]))
        for x,y in((i+1,j),(i,j+1)):
            if x<len(a) and y<len(b) and (a[x],b[y]) not in seen: seen.add((a[x],b[y])); heapq.heappush(h,(a[x]+b[y],x,y))
    return out
