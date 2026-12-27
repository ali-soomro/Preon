// Edit Distance
//
// An edit adds a letter, removes one, or replaces one with another. Return the fewest
// edits that turn the first text into the second.
//
// "horse" and "ros" -> 3: horse, rorse, rose, ros
//
// https://leetcode.com/problems/edit-distance
// Press Cmd+B to run the tests, which are in tests/test_edit_distance.cpp.

#include <algorithm>
#include <climits>
#include <queue>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;

int fewest_from(const string& first, const string& second, int i, int j) {
    if (i == first.size()) return second.size() - j;
    if (j == second.size()) return first.size() - i;
    if (first[i] == second[j]) return fewest_from(first, second, i + 1, j + 1);
    return 1 + min({fewest_from(first, second, i + 1, j + 1), fewest_from(first, second, i + 1, j), fewest_from(first, second, i, j + 1)});
}

int fewest_edits(string first, string second) {
    return fewest_from(first, second, 0, 0);
}
