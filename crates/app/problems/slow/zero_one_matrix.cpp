// 01 Matrix
//
// The grid contains only 0 and 1, with at least one 0. Return a grid of the same size
// that says how many steps each cell is from the nearest 0. A step goes up, down, left
// or right. The grid can be big, so searching from every cell is too slow.
//
// [[0, 0, 0], [0, 1, 0], [1, 1, 1]] -> [[0, 0, 0], [0, 1, 0], [1, 2, 1]]
//
// https://leetcode.com/problems/01-matrix
// Press Cmd+B to run the tests, which are in tests/test_zero_one_matrix.cpp.

#include <algorithm>
#include <climits>
#include <queue>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;

vector<vector<int>> distances(vector<vector<int>>& grid) {
    int rows = grid.size(), columns = grid[0].size();
    vector<vector<int>> answer(rows, vector<int>(columns, INT_MAX));
    for (int r = 0; r < rows; r++)
        for (int c = 0; c < columns; c++) {
            vector<vector<bool>> seen(rows, vector<bool>(columns));
            vector<vector<int>> waiting = {{r, c, 0}};
            seen[r][c] = true;
            for (int i = 0; i < waiting.size(); i++) {
                int x = waiting[i][0], y = waiting[i][1], d = waiting[i][2];
                if (grid[x][y] == 0) { answer[r][c] = d; break; }
                for (auto [a, b] : {pair{x + 1, y}, {x - 1, y}, {x, y + 1}, {x, y - 1}})
                    if (a >= 0 && b >= 0 && a < rows && b < columns && !seen[a][b]) {
                        seen[a][b] = true;
                        waiting.push_back({a, b, d + 1});
                    }
            }
        }
    return answer;
}
