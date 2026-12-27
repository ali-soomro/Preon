// Palindrome Number
//
// Return true if the number reads the same forwards and backwards. A minus sign
// counts, so negative numbers never do. Try it without turning the number into text.
// Some numbers are nearly as big as their type allows, so mind overflow along the way.
// The result always fits.
//
// 121 -> true, but -121 -> false
//
// https://leetcode.com/problems/palindrome-number
// Press Cmd+B to run the tests, which are in tests/test_palindrome_number.cpp.

#include <algorithm>
#include <climits>
#include <queue>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;

bool is_palindrome(int number) {
    long long back = 0;
    for (int left = number; left > 0; left /= 10) back = back * 10 + left % 10;
    return back == number;
}
