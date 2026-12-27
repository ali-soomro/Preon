// Isomorphic Strings
//
// Both texts have the same length. Return true if you can get the second by swapping
// each letter of the first for another one: the same letter always becomes the same
// letter, and two different letters never become the same. A letter may stay as it is.
//
// "egg" and "add" -> true, but "foo" and "bar" -> false
//
// https://leetcode.com/problems/isomorphic-strings
// Press Cmd+B to run the tests, which are in tests/test_isomorphic_strings.cpp.

#include <algorithm>
#include <climits>
#include <queue>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;

bool same_shape(string first, string second) {
    unordered_map<char, char> there, back;
    for (int i = 0; i < first.size(); i++) {
        char a = first[i], b = second[i];
        if (there.count(a) && there[a] != b) return false;
        if (back.count(b) && back[b] != a) return false;
        there[a] = b;
        back[b] = a;
    }
    return true;
}
