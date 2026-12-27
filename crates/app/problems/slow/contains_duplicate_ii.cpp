// Contains Duplicate II
//
// Return true if the same number is at two different positions that are at most k
// apart. The list can be very long, so comparing every pair is too slow.
//
// [1, 2, 3, 1] and 3 -> true
//
// https://leetcode.com/problems/contains-duplicate-ii
// Press Cmd+B to run the tests, which are in tests/test_contains_duplicate_ii.cpp.

#include <algorithm>
#include <climits>
#include <queue>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;

bool nearby_duplicate(vector<int>& numbers, int k) {
    for (int i = 0; i < numbers.size(); i++)
        for (int j = i + 1; j < numbers.size() && j <= i + k; j++)
            if (numbers[i] == numbers[j]) return true;
    return false;
}
