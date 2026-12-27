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

int fewest_edits(string first, string second) {
    int a = first.size(), b = second.size();
    // fewest[i][j] is for the first i letters of one and the first j of the other.
    vector<vector<int>> fewest(a + 1, vector<int>(b + 1));
    for (int i = 0; i <= a; i++)
        for (int j = 0; j <= b; j++) {
            if (i == 0 || j == 0) fewest[i][j] = i + j;
            else fewest[i][j] = min({fewest[i - 1][j - 1] + (first[i - 1] != second[j - 1]), fewest[i - 1][j] + 1, fewest[i][j - 1] + 1});
        }
    return fewest[a][b];
}
