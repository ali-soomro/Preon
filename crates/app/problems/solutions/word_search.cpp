// Word Search
//
// Return true if you can find the word in the grid by moving from letter to letter:
// up, down, left or right. A cell can only be used once.
//
// https://leetcode.com/problems/word-search
// Press Cmd+B to run the tests, which are in tests/test_word_search.cpp.

#include <algorithm>
#include <climits>
#include <queue>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;

bool walk(vector<vector<char>>& board, const string& word, int row, int column, int i) {
    if (i == word.size()) return true;
    if (row < 0 || column < 0 || row >= board.size() || column >= board[0].size() || board[row][column] != word[i]) return false;
    board[row][column] = 0;
    bool found = walk(board, word, row + 1, column, i + 1) || walk(board, word, row - 1, column, i + 1) ||
                 walk(board, word, row, column + 1, i + 1) || walk(board, word, row, column - 1, i + 1);
    board[row][column] = word[i];
    return found;
}

bool exists(vector<vector<char>>& board, string word) {
    for (int row = 0; row < board.size(); row++)
        for (int column = 0; column < board[0].size(); column++)
            if (walk(board, word, row, column, 0)) return true;
    return false;
}
