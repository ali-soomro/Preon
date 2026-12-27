// Find K Pairs with Smallest Sums
//
// Both lists are in order. A pair is one number from the first list and one from the
// second. Return the k pairs with the smallest sums, or all of them if there are fewer
// than k. Any order is fine, and so is any choice between equal sums.
//
// [1, 7, 11] and [2, 4, 6] with k = 3 -> [1, 2], [1, 4], [1, 6]
//
// https://leetcode.com/problems/find-k-pairs-with-smallest-sums
// Press Cmd+B to run the tests, which are in tests/test_find_k_pairs_with_smallest_sums.cpp.

#include <algorithm>
#include <climits>
#include <queue>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;

vector<vector<int>> smallest_pairs(vector<int>& first, vector<int>& second, int k) {
    // Each one is a sum, a position in the first list and one in the second.
    priority_queue<vector<int>, vector<vector<int>>, greater<vector<int>>> waiting;
    for (int i = 0; i < first.size(); i++) waiting.push({first[i] + second[0], i, 0});
    vector<vector<int>> answer;
    while (!waiting.empty() && answer.size() < k) {
        int i = waiting.top()[1], j = waiting.top()[2];
        waiting.pop();
        answer.push_back({first[i], second[j]});
        if (j + 1 < second.size()) waiting.push({first[i] + second[j + 1], i, j + 1});
    }
    return answer;
}
