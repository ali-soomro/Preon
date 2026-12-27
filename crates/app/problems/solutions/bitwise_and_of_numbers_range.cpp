// Bitwise AND of Numbers Range
//
// Combine all the numbers from left to right, both included, with & (bitwise and): a
// binary digit of the answer is only 1 if it's 1 in every one of them. Return the
// result. There can be billions of numbers. Some numbers are nearly as big as their
// type allows, so mind overflow along the way. The result always fits.
//
// 5 and 7 -> 4, because 101 & 110 & 111 is 100
//
// https://leetcode.com/problems/bitwise-and-of-numbers-range
// Press Cmd+B to run the tests, which are in tests/test_bitwise_and_of_numbers_range.cpp.

#include <algorithm>
#include <climits>
#include <queue>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;

int and_range(int left, int right) {
    // Taking away the last one of the bigger number gives the next one that matters.
    while (right > left) right &= right - 1;
    return right;
}
