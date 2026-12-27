// Set Matrix Zeroes
//
// Wherever there's a 0 in the grid, make its whole row and column 0. Only the zeros
// that were there from the start count. Change the grid itself, without returning
// anything.
//
// [[1, 0], [1, 1]] becomes [[0, 0], [1, 0]]
//
// https://leetcode.com/problems/set-matrix-zeroes
// Press Cmd+B to run the tests, which are in tests/test_set_matrix_zeroes.cpp.

#include <algorithm>
#include <climits>
#include <queue>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;

void spread_zeros(vector<vector<int>>& grid) {
    int height = grid.size(), width = grid[0].size();
    vector<bool> rows(height), columns(width);
    for (int r = 0; r < height; r++)
        for (int c = 0; c < width; c++)
            if (grid[r][c] == 0) rows[r] = columns[c] = true;
    for (int r = 0; r < height; r++)
        for (int c = 0; c < width; c++)
            if (rows[r] || columns[c]) grid[r][c] = 0;
}
