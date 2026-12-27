// Add Binary
//
// Both texts are numbers written with only 0 and 1. Return their sum, written the same
// way. Try it without turning them into ordinary numbers.
//
// "11" and "1" -> "100", because 3 + 1 = 4
//
// https://leetcode.com/problems/add-binary
// Press Cmd+B to run the tests, which are in tests/test_add_binary.cpp.

#include <algorithm>
#include <climits>
#include <queue>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;

string add_binary(string first, string second) {
    string answer;
    int carry = 0;
    for (int i = first.size() - 1, j = second.size() - 1; i >= 0 || j >= 0 || carry; i--, j--) {
        if (i >= 0) carry += first[i] - '0';
        if (j >= 0) carry += second[j] - '0';
        answer += '0' + carry % 2;
        carry /= 2;
    }
    reverse(answer.begin(), answer.end());
    return answer;
}
