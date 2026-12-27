// Subsets
//
// Return every group you can make by leaving out any of the numbers, including the
// empty group and all of them. The numbers are all different. Any order is fine.
//
// [1, 2] -> [], [1], [2], [1, 2]
//
// https://leetcode.com/problems/subsets
// Press Cmd+B to run the tests, which are in tests/test_subsets.cpp.

#include <algorithm>
#include <climits>
#include <queue>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;

vector<vector<int>> answer;
vector<int> chosen;

void choose(vector<int>& numbers, int i) {
    if (i == numbers.size()) {
        answer.push_back(chosen);
        return;
    }
    choose(numbers, i + 1);
    chosen.push_back(numbers[i]);
    choose(numbers, i + 1);
    chosen.pop_back();
}

vector<vector<int>> subsets(vector<int>& numbers) {
    choose(numbers, 0);
    return answer;
}
