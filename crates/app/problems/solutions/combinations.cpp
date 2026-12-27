// Combinations
//
// Return every way to choose k different numbers from 1 to n. The order doesn't
// matter: [1, 2] and [2, 1] are the same choice, so return only one of them.
//
// 4 and 2 -> [1, 2], [1, 3], [1, 4], [2, 3], [2, 4], [3, 4]
//
// https://leetcode.com/problems/combinations
// Press Cmd+B to run the tests, which are in tests/test_combinations.cpp.

#include <algorithm>
#include <climits>
#include <queue>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;

void choose(int n, int k, int from, vector<int>& chosen, vector<vector<int>>& found) {
    if (chosen.size() == k) {
        found.push_back(chosen);
        return;
    }
    for (int i = from; i <= n; i++) {
        chosen.push_back(i);
        choose(n, k, i + 1, chosen, found);
        chosen.pop_back();
    }
}

vector<vector<int>> combinations(int n, int k) {
    vector<vector<int>> found;
    vector<int> chosen;
    choose(n, k, 1, chosen, found);
    return found;
}
