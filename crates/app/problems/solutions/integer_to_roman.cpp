// Integer to Roman
//
// Turn a number from 1 to 3999 into a Roman one. I is 1, V 5, X 10, L 50, C 100, D 500
// and M 1000. Write the biggest parts first. Fours and nines take one away from the
// next letter up: 4 is IV, 9 is IX, 40 is XL, 90 is XC, 400 is CD and 900 is CM.
//
// 3749 -> "MMMDCCXLIX"
//
// https://leetcode.com/problems/integer-to-roman
// Press Cmd+B to run the tests, which are in tests/test_integer_to_roman.cpp.

#include <algorithm>
#include <climits>
#include <queue>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;

string to_roman(int number) {
    vector<pair<int, string>> parts = {{1000, "M"}, {900, "CM"}, {500, "D"}, {400, "CD"}, {100, "C"}, {90, "XC"}, {50, "L"},
                                       {40, "XL"}, {10, "X"}, {9, "IX"}, {5, "V"}, {4, "IV"}, {1, "I"}};
    string text;
    for (auto& [worth, letters] : parts)
        for (; number >= worth; number -= worth) text += letters;
    return text;
}
