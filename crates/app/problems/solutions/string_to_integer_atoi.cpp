// String to Integer (atoi)
//
// Read a whole number from the start of the text, without using int(). Skip spaces
// first. Then there may be one + or -. Then read digits until something else comes.
// Return 0 if there are none. A result below -2147483648 or above 2147483647 becomes
// that limit.
//
// "  -042abc" -> -42
//
// https://leetcode.com/problems/string-to-integer-atoi
// Press Cmd+B to run the tests, which are in tests/test_string_to_integer_atoi.cpp.

#include <algorithm>
#include <climits>
#include <queue>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;

int to_integer(string text) {
    int i = 0, sign = 1;
    long long number = 0;
    while (i < text.size() && text[i] == ' ') i++;
    if (i < text.size() && (text[i] == '+' || text[i] == '-')) sign = text[i++] == '-' ? -1 : 1;
    for (; i < text.size() && isdigit(text[i]); i++) number = min(number * 10 + (text[i] - '0'), 1LL << 31);
    return clamp<long long>(sign * number, INT_MIN, INT_MAX);
}
