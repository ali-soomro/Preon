// Valid Sudoku
//
// The board is nine rows of nine characters, where "." is an empty cell. Return true
// if no digit is in the same row, column or 3 by 3 block twice. It doesn't matter
// whether the puzzle can be solved.
//
// https://leetcode.com/problems/valid-sudoku
// Press Cmd+B to run the tests, which are in tests/test_valid_sudoku.cpp.

#include <algorithm>
#include <climits>
#include <queue>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;

bool is_valid(vector<vector<char>>& board) {
    bool rows[9][9] = {}, columns[9][9] = {}, blocks[9][9] = {};
    for (int r = 0; r < 9; r++)
        for (int c = 0; c < 9; c++) {
            if (board[r][c] == '.') continue;
            int digit = board[r][c] - '1', block = r / 3 * 3 + c / 3;
            if (rows[r][digit] || columns[c][digit] || blocks[block][digit]) return false;
            rows[r][digit] = columns[c][digit] = blocks[block][digit] = true;
        }
    return true;
}
