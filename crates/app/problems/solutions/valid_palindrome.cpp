// Valid Palindrome
//
// Return true if the text reads the same forwards and backwards. Only letters and
// digits count, and capitals don't matter.
//
// "A man, a plan, a canal: Panama" -> true
//
// https://leetcode.com/problems/valid-palindrome
// Press Cmd+B to run the tests, which are in tests/test_valid_palindrome.cpp.

#include <algorithm>
#include <climits>
#include <queue>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;

bool is_palindrome(string text) {
    int left = 0, right = text.size() - 1;
    while (left < right) {
        if (!isalnum(text[left])) left++;
        else if (!isalnum(text[right])) right--;
        else if (tolower(text[left++]) != tolower(text[right--])) return false;
    }
    return true;
}
