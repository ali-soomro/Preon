// Remove Element
//
// Remove every copy of the value from the list, and return how many numbers are left.
// The ones that are left must be at the start of the same list, in any order. What
// comes after them doesn't matter.
//
// [3, 2, 2, 3] without 3 -> 2, and the list starts with [2, 2]
//
// https://leetcode.com/problems/remove-element
// Press Cmd+B to run the tests, which are in tests/test_remove_element.cpp.

#include <algorithm>
#include <climits>
#include <queue>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;

int remove_element(vector<int>& numbers, int value) {
    int kept = 0;
    for (int n : numbers)
        if (n != value) numbers[kept++] = n;
    return kept;
}
