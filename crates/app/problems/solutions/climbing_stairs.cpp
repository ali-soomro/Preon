// Climbing Stairs
//
// You climb a staircase, taking 1 or 2 steps at a time. Return how many different ways
// there are to get exactly to the top. It must be quick for many steps too. Some
// numbers are nearly as big as their type allows, so mind overflow along the way. The
// result always fits.
//
// 3 steps -> 3 ways: 1+1+1, 1+2 and 2+1
//
// https://leetcode.com/problems/climbing-stairs
// Press Cmd+B to run the tests, which are in tests/test_climbing_stairs.cpp.

#include <algorithm>
#include <climits>
#include <queue>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;

int ways(int steps) {
    int now = 1, next = 1;
    while (steps--) {
        int sum = now + next;
        now = next;
        next = sum;
    }
    return now;
}
