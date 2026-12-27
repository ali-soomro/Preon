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

int cheapest_path(vector<vector<int>>& grid) {
    for (int r = 0; r < grid.size(); r++)
        for (int c = 0; c < grid[0].size(); c++) {
            if (r && c) grid[r][c] += min(grid[r - 1][c], grid[r][c - 1]);
            else if (r) grid[r][c] += grid[r - 1][c];
            else if (c) grid[r][c] += grid[r][c - 1];
        }
    return grid.back().back();
}
