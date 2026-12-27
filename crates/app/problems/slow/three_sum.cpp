// 3Sum
//
// Find every group of three numbers from the list that add up to 0. Each position can
// be used once per group. Return each different group once. The order of the groups,
// and of the numbers in them, doesn't matter. It must be quick for long lists too.
//
// [-1, 0, 1, 2, -1, -4] -> [[-1, -1, 2], [-1, 0, 1]]
//
// https://leetcode.com/problems/3sum
// Press Cmd+B to run the tests, which are in tests/test_three_sum.cpp.

#include <algorithm>
#include <climits>
#include <queue>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;

vector<vector<int>> three_sum(vector<int>& numbers) {
    vector<vector<int>> found;
    int n = numbers.size();
    for (int i = 0; i < n; i++)
        for (int j = i + 1; j < n; j++)
            for (int k = j + 1; k < n; k++)
                if (numbers[i] + numbers[j] + numbers[k] == 0) {
                    vector<int> group = {numbers[i], numbers[j], numbers[k]};
                    sort(group.begin(), group.end());
                    if (find(found.begin(), found.end(), group) == found.end()) found.push_back(group);
                }
    return found;
}
