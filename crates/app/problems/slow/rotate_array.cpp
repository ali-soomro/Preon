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
    for (k %= numbers.size(); k > 0; k--) {
        int last = numbers.back();
        for (int i = numbers.size() - 1; i > 0; i--) numbers[i] = numbers[i - 1];
        numbers[0] = last;
    }
}
