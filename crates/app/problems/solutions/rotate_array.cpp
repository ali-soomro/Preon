// Rotate Array
//
// Move every number k places to the right. Numbers that fall off the end come back at
// the start. Change the list itself, without returning anything. k can be more than
// the length of the list.
//
// [1, 2, 3, 4, 5, 6, 7] and 3 becomes [5, 6, 7, 1, 2, 3, 4]
//
// https://leetcode.com/problems/rotate-array
// Press Cmd+B to run the tests, which are in tests/test_rotate_array.cpp.

#include <algorithm>
#include <climits>
#include <queue>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;

void rotate(vector<int>& numbers, int k) {
    k %= numbers.size();
    reverse(numbers.begin(), numbers.end());
    reverse(numbers.begin(), numbers.begin() + k);
    reverse(numbers.begin() + k, numbers.end());
}
