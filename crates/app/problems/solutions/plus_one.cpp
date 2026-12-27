// Plus One
//
// The list holds the digits of a number. Return the digits of the number that's one
// bigger.
//
// [1, 2, 9] -> [1, 3, 0]
//
// https://leetcode.com/problems/plus-one
// Press Cmd+B to run the tests, which are in tests/test_plus_one.cpp.

#include <algorithm>
#include <climits>
#include <queue>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;

vector<int> add_one(vector<int>& digits) {
    for (int i = digits.size() - 1; i >= 0; i--) {
        if (digits[i] < 9) {
            digits[i]++;
            return digits;
        }
        digits[i] = 0;
    }
    digits.insert(digits.begin(), 1);
    return digits;
}
