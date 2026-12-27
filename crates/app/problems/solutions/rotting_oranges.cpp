// Rotting Oranges
//
// In the grid, 0 is empty, 1 is a fresh orange and 2 is a rotten one. Every minute,
// fresh oranges directly above, below, left or right of a rotten one go rotten too.
// Return how many minutes it takes until none are fresh, or -1 if that never happens.
//
// https://leetcode.com/problems/rotting-oranges
// Press Cmd+B to run the tests, which are in tests/test_rotting_oranges.cpp.

#include <algorithm>
#include <climits>
#include <queue>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;

int minutes(vector<vector<int>>& grid) {
    int rows = grid.size(), columns = grid[0].size(), fresh = 0, time = 0;
    vector<pair<int, int>> now;
    for (int r = 0; r < rows; r++)
        for (int c = 0; c < columns; c++) {
            if (grid[r][c] == 1) fresh++;
            if (grid[r][c] == 2) now.push_back({r, c});
        }
    while (fresh && !now.empty()) {
        vector<pair<int, int>> next;
        for (auto [r, c] : now)
            for (auto [a, b] : {pair{r + 1, c}, {r - 1, c}, {r, c + 1}, {r, c - 1}})
                if (a >= 0 && b >= 0 && a < rows && b < columns && grid[a][b] == 1) {
                    grid[a][b] = 2;
                    fresh--;
                    next.push_back({a, b});
                }
        now = next;
        time++;
    }
    return fresh ? -1 : time;
}
