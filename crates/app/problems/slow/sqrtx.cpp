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
    long long root = 0;
    while ((root + 1) * (root + 1) <= number) root++;
    return root;
}
