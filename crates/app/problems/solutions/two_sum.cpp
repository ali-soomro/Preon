// Two Sum
//
// Find the two numbers in the list that add up to the target. Return their positions,
// in any order. There's always exactly one answer, and one position can't be used
// twice. It must be quick for long lists too. Some numbers are nearly as big as their
// type allows, so mind overflow along the way. The result always fits.
//
// [2, 7, 11, 15] and 9 -> [0, 1], because 2 + 7 = 9
//
// https://leetcode.com/problems/two-sum
// Press Cmd+B to run the tests, which are in tests/test_two_sum.cpp.

#include <algorithm>
#include <climits>
#include <queue>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;

vector<int> two_sum(vector<int>& numbers, int target) {
    unordered_map<int, int> seen;
    for (int i = 0; i < numbers.size(); i++) {
        auto found = seen.find(target - numbers[i]);
        if (found != seen.end()) return {found->second, i};
        seen[numbers[i]] = i;
    }
    return {};
}
