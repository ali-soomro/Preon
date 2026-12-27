// Contains Duplicate
//
// Return true if any number is in the list more than once. It must be quick for long
// lists too. Some numbers are nearly as big as their type allows, so mind overflow
// along the way. The result always fits.
//
// [1, 2, 3, 1] -> true
//
// https://leetcode.com/problems/contains-duplicate
// Press Cmd+B to run the tests, which are in tests/test_contains_duplicate.cpp.

#include <algorithm>
#include <climits>
#include <queue>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;

bool has_duplicate(vector<int>& numbers) {
    for (int i = 0; i < numbers.size(); i++)
        for (int j = i + 1; j < numbers.size(); j++)
            if (numbers[i] == numbers[j]) return true;
    return false;
}
