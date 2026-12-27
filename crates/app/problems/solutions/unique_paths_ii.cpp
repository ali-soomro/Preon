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

long long count_paths(vector<vector<int>>& grid) {
    vector<long long> ways(grid[0].size());
    ways[0] = 1;
    for (auto& row : grid)
        for (int c = 0; c < row.size(); c++) {
            if (row[c]) ways[c] = 0;
            else if (c) ways[c] += ways[c - 1];
        }
    return ways.back();
}
