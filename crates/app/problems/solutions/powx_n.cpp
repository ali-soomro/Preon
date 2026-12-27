// Pow(x, n)
//
// Return x to the power of n, without ** or pow. n is a whole number, and can be
// negative. It must be quick even when n is in the billions, so multiplying n times
// isn't enough. Some numbers are nearly as big as their type allows, so mind overflow
// along the way. The result always fits.
//
// 2 and 10 -> 1024, and 2 and -2 -> 0.25
//
// https://leetcode.com/problems/powx-n
// Press Cmd+B to run the tests, which are in tests/test_powx_n.cpp.

#include <algorithm>
#include <climits>
#include <queue>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;

double power(double x, int n) {
    // The smallest int has no positive counterpart.
    long long left = abs((long long)n);
    double answer = 1;
    for (; left; left /= 2) {
        if (left % 2) answer *= x;
        x *= x;
    }
    return n < 0 ? 1 / answer : answer;
}
