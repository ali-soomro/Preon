// Word Search II
//
// The board is a list of texts, one per row. Return the words that you can spell by
// going from letter to letter, up, down, left or right, without using a cell twice in
// the same word. Each word is returned once, in any order. Can you look for all the
// words at the same time?
//
// https://leetcode.com/problems/word-search-ii
// Press Cmd+B to run the tests, which are in tests/test_word_search_ii.cpp.

#include <algorithm>
#include <climits>
#include <queue>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;

struct Letter {
    unordered_map<char, Letter> next;
    string word;
};

void walk(vector<vector<char>>& board, int r, int c, Letter& before, vector<string>& found) {
    if (r < 0 || c < 0 || r >= board.size() || c >= board[0].size()) return;
    char letter = board[r][c];
    auto next = before.next.find(letter);
    if (next == before.next.end()) return;
    Letter& now = next->second;
    if (!now.word.empty()) {
        found.push_back(now.word);
        now.word.clear();
    }
    board[r][c] = '#';
    walk(board, r + 1, c, now, found);
    walk(board, r - 1, c, now, found);
    walk(board, r, c + 1, now, found);
    walk(board, r, c - 1, now, found);
    board[r][c] = letter;
}

vector<string> find_words(vector<vector<char>>& board, vector<string>& words) {
    Letter root;
    for (string& word : words) {
        Letter* node = &root;
        for (char c : word) node = &node->next[c];
        node->word = word;
    }
    vector<string> found;
    for (int r = 0; r < board.size(); r++)
        for (int c = 0; c < board[0].size(); c++) walk(board, r, c, root, found);
    return found;
}
