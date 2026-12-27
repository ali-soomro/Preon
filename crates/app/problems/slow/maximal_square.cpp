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

bool all_ones(vector<vector<char>>& grid, int row, int column, int size) {
    if (row + size > grid.size() || column + size > grid[0].size()) return false;
    for (int r = row; r < row + size; r++)
        for (int c = column; c < column + size; c++)
            if (grid[r][c] != '1') return false;
    return true;
}

int biggest_square(vector<vector<char>>& grid) {
    int best = 0;
    for (int r = 0; r < grid.size(); r++)
        for (int c = 0; c < grid[0].size(); c++) {
            int size = 0;
            while (all_ones(grid, r, c, size + 1)) size++;
            best = max(best, size);
        }
    return best * best;
}
