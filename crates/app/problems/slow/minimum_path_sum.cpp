// Minimum Path Sum
//
// Go from the top left to the bottom right of the grid, moving only right or down.
// Return the smallest sum of the numbers on the way, including the first and the last.
//
// [[1, 3, 1], [1, 5, 1], [4, 2, 1]] -> 7, along 1, 3, 1, 1, 1
//
// https://leetcode.com/problems/minimum-path-sum
// Press Cmd+B to run the tests, which are in tests/test_minimum_path_sum.cpp.

#include <algorithm>
#include <climits>
#include <queue>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;

int cheapest_from(vector<vector<int>>& grid, int r, int c) {
    if (r == grid.size() || c == grid[0].size()) return INT_MAX;
    if (r == grid.size() - 1 && c == grid[0].size() - 1) return grid[r][c];
    return grid[r][c] + min(cheapest_from(grid, r + 1, c), cheapest_from(grid, r, c + 1));
}

int cheapest_path(vector<vector<int>>& grid) {
    return cheapest_from(grid, 0, 0);
}
