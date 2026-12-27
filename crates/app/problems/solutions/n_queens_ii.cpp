// N-Queens II
//
// A queen on a chessboard attacks everything in her row, her column and both
// diagonals. In how many ways can you put n queens on an n by n board so that no two
// attack each other?
//
// 4 -> 2
//
// https://leetcode.com/problems/n-queens-ii
// Press Cmd+B to run the tests, which are in tests/test_n_queens_ii.cpp.

#include <algorithm>
#include <climits>
#include <queue>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;

int place(int n, int row, vector<bool>& columns, vector<bool>& down, vector<bool>& up) {
    if (row == n) return 1;
    int count = 0;
    for (int c = 0; c < n; c++) {
        if (columns[c] || down[row - c + n] || up[row + c]) continue;
        columns[c] = down[row - c + n] = up[row + c] = true;
        count += place(n, row + 1, columns, down, up);
        columns[c] = down[row - c + n] = up[row + c] = false;
    }
    return count;
}

int count_queens(int n) {
    vector<bool> columns(n), down(2 * n), up(2 * n);
    return place(n, 0, columns, down, up);
}
