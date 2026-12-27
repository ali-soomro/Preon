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

vector<vector<int>> subsets(vector<int>& numbers) {
    vector<vector<int>> answer = {{}};
    for (int n : numbers)
        for (int i = answer.size() - 1; i >= 0; i--) {
            answer.push_back(answer[i]);
            answer.back().push_back(n);
        }
    return answer;
}
