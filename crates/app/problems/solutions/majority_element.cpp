// Majority Element
//
// One number appears more often than all the others put together. Return it. Some
// numbers are nearly as big as their type allows, so mind overflow along the way. The
// result always fits.
//
// [3, 2, 3] -> 3
//
// https://leetcode.com/problems/majority-element
// Press Cmd+B to run the tests, which are in tests/test_majority_element.cpp.

#include <algorithm>
#include <climits>
#include <queue>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;

int majority(vector<int>& numbers) {
    int candidate = 0, votes = 0;
    for (int n : numbers) {
        if (votes == 0) candidate = n;
        votes += n == candidate ? 1 : -1;
    }
    return candidate;
}
