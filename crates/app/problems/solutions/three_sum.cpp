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
    sort(numbers.begin(), numbers.end());
    vector<vector<int>> found;
    for (int i = 0; i < numbers.size(); i++) {
        if (i && numbers[i] == numbers[i - 1]) continue;
        int low = i + 1, high = numbers.size() - 1;
        while (low < high) {
            int total = numbers[i] + numbers[low] + numbers[high];
            if (total < 0) low++;
            else if (total > 0) high--;
            else {
                found.push_back({numbers[i], numbers[low++], numbers[high]});
                while (low < high && numbers[low] == numbers[low - 1]) low++;
            }
        }
    }
    return found;
}
