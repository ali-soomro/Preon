// Sqrt(x)
//
// Return the square root of the number, rounded down. Work it out yourself, without **
// or the math module. It must be quick for very big numbers too. The number can be as
// big as a long long allows.
//
// 8 -> 2, because 2 * 2 is 4 and 3 * 3 is already 9
//
// https://leetcode.com/problems/sqrtx
// Press Cmd+B to run the tests, which are in tests/test_sqrtx.cpp.

#include <algorithm>
#include <climits>
#include <queue>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;

long long whole_root(long long number) {
    // The biggest root of a long long is a little over three billion.
    long long low = 0, high = 3'037'000'500;
    while (high - low > 1) {
        long long middle = low + (high - low) / 2;
        if (middle * middle <= number) low = middle;
        else high = middle;
    }
    return low;
}
