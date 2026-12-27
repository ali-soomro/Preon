// Surrounded Regions
//
// The board is a grid of "X" and "O". Cells with O that touch at a side, not just at a
// corner, form an area. Change every area to X, unless one of its cells is on the edge
// of the board. Change the board itself, without returning anything.
//
// https://leetcode.com/problems/surrounded-regions
// Press Cmd+B to run the tests, which are in tests/test_surrounded_regions.cpp.

#include <algorithm>
#include <climits>
#include <queue>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;

void capture(vector<vector<char>>& board) {
    int rows = board.size(), columns = board[0].size();
    vector<pair<int, int>> waiting;
    for (int r = 0; r < rows; r++)
        for (int c = 0; c < columns; c++)
            if (r == 0 || c == 0 || r == rows - 1 || c == columns - 1) waiting.push_back({r, c});
    // First mark every O that's connected to the edge.
    while (!waiting.empty()) {
        auto [r, c] = waiting.back();
        waiting.pop_back();
        if (r < 0 || c < 0 || r >= rows || c >= columns || board[r][c] != 'O') continue;
        board[r][c] = 'S';
        for (auto [a, b] : {pair{r + 1, c}, {r - 1, c}, {r, c + 1}, {r, c - 1}}) waiting.push_back({a, b});
    }
    for (auto& row : board)
        for (char& cell : row) cell = cell == 'S' ? 'O' : 'X';
}
