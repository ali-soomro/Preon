// Letter Combinations of a Phone Number
//
// On an old phone, each digit stands for letters: 2 abc, 3 def, 4 ghi, 5 jkl, 6 mno, 7
// pqrs, 8 tuv, 9 wxyz. Return every text that the digits could stand for, in any
// order. No digits give an empty list.
//
// "23" -> "ad", "ae", "af", "bd" and five more
//
// https://leetcode.com/problems/letter-combinations-of-a-phone-number
// Press Cmd+B to run the tests, which are in tests/test_letter_combinations_of_a_phone_number.cpp.

#include <algorithm>
#include <climits>
#include <queue>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;

vector<string> combinations(string digits) {
    const string keys[] = {"abc", "def", "ghi", "jkl", "mno", "pqrs", "tuv", "wxyz"};
    vector<string> answer;
    if (!digits.empty()) answer.push_back("");
    for (char digit : digits) {
        vector<string> longer;
        for (string& text : answer)
            for (char letter : keys[digit - '2']) longer.push_back(text + letter);
        answer = longer;
    }
    return answer;
}
