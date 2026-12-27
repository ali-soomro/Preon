// Number of Islands
//
// In the grid, "1" is land and "0" is water. Land that connects up, down, left or
// right belongs to the same island. Return the number of islands.
//
// https://leetcode.com/problems/number-of-islands
// Press Cmd+B to run the tests, which are in tests/test_number_of_islands.cpp.

#include <algorithm>
#include <climits>
#include <queue>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;

int count_islands(vector<vector<char>>& grid) {
    int rows = grid.size(), columns = grid[0].size(), count = 0;
    for (int r = 0; r < rows; r++)
        for (int c = 0; c < columns; c++) {
            if (grid[r][c] == '0') continue;
            count++;
            vector<pair<int, int>> waiting = {{r, c}};
            while (!waiting.empty()) {
                auto [a, b] = waiting.back();
                waiting.pop_back();
                if (a < 0 || b < 0 || a >= rows || b >= columns || grid[a][b] == '0') continue;
                grid[a][b] = '0';
                for (auto [x, y] : {pair{a + 1, b}, {a - 1, b}, {a, b + 1}, {a, b - 1}}) waiting.push_back({x, y});
            }
        }
    return count;
}
