// Combination Sum
//
// Find every group of numbers that adds up to the target. The numbers are different
// and positive, and each can be used as often as you like. Return each group once, in
// any order.
//
// [2, 3, 6, 7] and 7 -> [[2, 2, 3], [7]]
//
// https://leetcode.com/problems/combination-sum
// Press Cmd+B to run the tests, which are in tests/test_combination_sum.cpp.

#include <algorithm>
#include <climits>
#include <queue>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;

void choose(vector<int>& numbers, int from, int left, vector<int>& chosen, vector<vector<int>>& found) {
    if (left == 0) found.push_back(chosen);
    for (int i = from; i < numbers.size(); i++) {
        if (numbers[i] > left) continue;
        chosen.push_back(numbers[i]);
        choose(numbers, i, left - numbers[i], chosen, found);
        chosen.pop_back();
    }
}

vector<vector<int>> combinations(vector<int>& numbers, int target) {
    vector<vector<int>> found;
    vector<int> chosen;
    choose(numbers, 0, target, chosen, found);
    return found;
}
