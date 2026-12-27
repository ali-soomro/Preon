// Roman to Integer
//
// Turn a Roman number into an ordinary one. I is 1, V 5, X 10, L 50, C 100, D 500 and
// M 1000. Letters are added up, but a smaller letter just before a bigger one is taken
// away instead: IV is 4 and CM is 900.
//
// "MCMXCIV" -> 1994
//
// https://leetcode.com/problems/roman-to-integer
// Press Cmd+B to run the tests, which are in tests/test_roman_to_integer.cpp.

#include <algorithm>
#include <climits>
#include <queue>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;

int from_roman(string text) {
    unordered_map<char, int> worth = {{'I', 1}, {'V', 5}, {'X', 10}, {'L', 50}, {'C', 100}, {'D', 500}, {'M', 1000}};
    int total = 0;
    for (int i = 0; i < text.size(); i++) {
        int here = worth[text[i]];
        bool before_bigger = i + 1 < text.size() && here < worth[text[i + 1]];
        total += before_bigger ? -here : here;
    }
    return total;
}
