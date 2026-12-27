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
    vector<vector<int>> answer(rows, vector<int>(columns, -1));
    vector<pair<int, int>> waiting;
    for (int r = 0; r < rows; r++)
        for (int c = 0; c < columns; c++)
            if (grid[r][c] == 0) {
                answer[r][c] = 0;
                waiting.push_back({r, c});
            }
    for (int i = 0; i < waiting.size(); i++) {
        auto [r, c] = waiting[i];
        for (auto [a, b] : {pair{r + 1, c}, {r - 1, c}, {r, c + 1}, {r, c - 1}})
            if (a >= 0 && b >= 0 && a < rows && b < columns && answer[a][b] < 0) {
                answer[a][b] = answer[r][c] + 1;
                waiting.push_back({a, b});
            }
    }
    return answer;
}
