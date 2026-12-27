// Happy Number
//
// Square each digit of the number and add up the squares. Do the same with the result,
// again and again. Return true if you reach 1, and false if it goes round in circles
// forever. Some numbers are nearly as big as their type allows, so mind overflow along
// the way. The result always fits.
//
// 19 -> true: 1 + 81 = 82, 64 + 4 = 68, 36 + 64 = 100, 1
//
// https://leetcode.com/problems/happy-number
// Press Cmd+B to run the tests, which are in tests/test_happy_number.cpp.

#include <algorithm>
#include <climits>
#include <queue>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;

bool is_happy(int number) {
    unordered_set<int> seen;
    while (number != 1 && seen.insert(number).second) {
        int total = 0;
        for (; number; number /= 10) total += (number % 10) * (number % 10);
        number = total;
    }
    return number == 1;
}
