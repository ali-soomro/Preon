// Game of Life
//
// Each cell is alive (1) or dead (0), and has up to eight neighbours, also diagonally.
// All cells change at the same moment: a live cell stays alive with two or three live
// neighbours, a dead one comes alive with exactly three, and every other cell is dead.
// Change the grid itself to the next step, without returning anything.
//
// https://leetcode.com/problems/game-of-life
// Press Cmd+B to run the tests, which are in tests/test_game_of_life.cpp.

#include <algorithm>
#include <climits>
#include <queue>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;

void next_step(vector<vector<int>>& grid) {
    int rows = grid.size(), columns = grid[0].size();
    vector<vector<int>> old = grid;
    for (int r = 0; r < rows; r++)
        for (int c = 0; c < columns; c++) {
            int near = -old[r][c];
            for (int a = max(0, r - 1); a < min(rows, r + 2); a++)
                for (int b = max(0, c - 1); b < min(columns, c + 2); b++) near += old[a][b];
            grid[r][c] = near == 3 || (near == 2 && old[r][c]);
        }
}
