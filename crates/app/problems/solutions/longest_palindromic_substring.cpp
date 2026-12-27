// Longest Palindromic Substring
//
// Find the longest unbroken piece of the text that reads the same in both directions.
// If several are equally long, any of them is fine.
//
// "babad" -> "bab" or "aba"
//
// https://leetcode.com/problems/longest-palindromic-substring
// Press Cmd+B to run the tests, which are in tests/test_longest_palindromic_substring.cpp.

#include <algorithm>
#include <climits>
#include <queue>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;

string longest_palindrome(string text) {
    int start = 0, size = 0;
    for (int middle = 0; middle < text.size(); middle++)
        for (int right : {middle, middle + 1}) {
            int left = middle, end = right;
            while (left >= 0 && end < text.size() && text[left] == text[end]) {
                left--;
                end++;
            }
            if (end - left - 1 > size) {
                start = left + 1;
                size = end - left - 1;
            }
        }
    return text.substr(start, size);
}
