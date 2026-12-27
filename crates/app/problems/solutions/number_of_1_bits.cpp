// Number of 1 Bits
//
// Return how many ones the number has when it's written in binary. Some numbers are
// nearly as big as their type allows, so mind overflow along the way. The result
// always fits.
//
// 11 -> 3, because it's 1011
//
// https://leetcode.com/problems/number-of-1-bits
// Press Cmd+B to run the tests, which are in tests/test_number_of_1_bits.cpp.

#include <algorithm>
#include <climits>
#include <queue>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;

int count_ones(long long number) {
    int count = 0;
    while (number) {
        // This takes away the last one.
        number &= number - 1;
        count++;
    }
    return count;
}
