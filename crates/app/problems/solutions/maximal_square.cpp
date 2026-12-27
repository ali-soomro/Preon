// Maximal Square
//
// The grid is a list of texts that hold only "0" and "1". Find the biggest square with
// nothing but ones, and return how many cells it has.
//
// ["111", "111", "011"] -> 4
//
// https://leetcode.com/problems/maximal-square
// Press Cmd+B to run the tests, which are in tests/test_maximal_square.cpp.

#include <algorithm>
#include <climits>
#include <queue>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;

int biggest_square(vector<vector<char>>& grid) {
    // sizes[c + 1] is the size of the biggest square whose last cell is in this row and column c.
    int best = 0;
    vector<int> above(grid[0].size() + 1);
    for (auto& line : grid) {
        vector<int> sizes(above.size());
        for (int c = 0; c < line.size(); c++)
            if (line[c] == '1') {
                sizes[c + 1] = min({above[c], above[c + 1], sizes[c]}) + 1;
                best = max(best, sizes[c + 1]);
            }
        above = sizes;
    }
    return best * best;
}
