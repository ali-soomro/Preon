// Factorial Trailing Zeroes
//
// Multiply all the numbers from 1 to n. How many zeros does the result end with? The
// result itself quickly gets far too big to work out. Some numbers are nearly as big
// as their type allows, so mind overflow along the way. The result always fits.
//
// 5 -> 1, because 1 * 2 * 3 * 4 * 5 = 120
//
// https://leetcode.com/problems/factorial-trailing-zeroes
// Press Cmd+B to run the tests, which are in tests/test_factorial_trailing_zeroes.cpp.

#include <algorithm>
#include <climits>
#include <queue>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;

int trailing_zeros(int n) {
    int count = 0;
    for (long long i = 1; i <= n; i++)
        for (long long left = i; left % 5 == 0; left /= 5) count++;
    return count;
}
