// Unique Paths II
//
// Go from the top left to the bottom right of the grid, moving only right or down. A
// cell with 1 is blocked, and one with 0 is free. Return the number of different ways,
// which is 0 if the first or last cell is blocked. The number always fits in a long
// long.
//
// https://leetcode.com/problems/unique-paths-ii
// Press Cmd+B to run the tests, which are in tests/test_unique_paths_ii.cpp.

#include <algorithm>
#include <climits>
#include <queue>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;

unordered_map<int, long long> known;

long long count_from(vector<vector<int>>& grid, int r, int c) {
    if (r == grid.size() || c == grid[0].size() || grid[r][c]) return 0;
    if (r == grid.size() - 1 && c == grid[0].size() - 1) return 1;
    int place = r * 1000 + c;
    if (known.count(place)) return known[place];
    return known[place] = count_from(grid, r + 1, c) + count_from(grid, r, c + 1);
}

long long count_paths(vector<vector<int>>& grid) {
    return count_from(grid, 0, 0);
}
