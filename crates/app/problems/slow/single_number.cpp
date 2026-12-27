// Single Number
//
// Every number is in the list exactly twice, except for one that's there once. Return
// that one. Can you do it without storing the numbers you've seen? The list can be
// very long, so counting each number separately is too slow. Some numbers are nearly
// as big as their type allows, so mind overflow along the way. The result always fits.
//
// [4, 1, 2, 1, 2] -> 4
//
// https://leetcode.com/problems/single-number
// Press Cmd+B to run the tests, which are in tests/test_single_number.cpp.

#include <algorithm>
#include <climits>
#include <queue>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;

int find_single(vector<int>& numbers) {
    for (int n : numbers)
        if (count(numbers.begin(), numbers.end(), n) == 1) return n;
    return 0;
}
