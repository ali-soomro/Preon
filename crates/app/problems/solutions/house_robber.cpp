// House Robber
//
// Each number is the money in one house along a street. You can't take from two houses
// next to each other, because that sets off the alarm. Return the most you can take.
//
// [1, 2, 3, 1] -> 4, from the first and the third
//
// https://leetcode.com/problems/house-robber
// Press Cmd+B to run the tests, which are in tests/test_house_robber.cpp.

#include <algorithm>
#include <climits>
#include <queue>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;

int best_loot(vector<int>& houses) {
    // The most without the house before, and the most so far.
    int before = 0, best = 0;
    for (int n : houses) {
        int next = max(best, before + n);
        before = best;
        best = next;
    }
    return best;
}
