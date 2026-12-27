// Snakes and Ladders
//
// The squares of the board are numbered from 1, starting at the bottom left. The
// bottom row goes right, the next one left, and so on, switching every time. You start
// on 1, and each roll of a die moves you 1 to 6 squares on, but never past the last
// one.
//
// If the square you land on isn't -1, you must go to the square that it names, up a
// ladder or down a snake. If that one has a ladder or snake too, it doesn't count
// until you land there with a roll. Return the fewest rolls that get you to the last
// square, or -1 if you can't get there.
//
// https://leetcode.com/problems/snakes-and-ladders
// Press Cmd+B to run the tests, which are in tests/test_snakes_and_ladders.cpp.

#include <algorithm>
#include <climits>
#include <queue>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;

int fewest_rolls(vector<vector<int>>& board) {
    int size = board.size(), goal = size * size;
    auto leads_to = [&](int square) {
        int row = (square - 1) / size, column = (square - 1) % size;
        if (row % 2) column = size - 1 - column;
        int there = board[size - 1 - row][column];
        return there == -1 ? square : there;
    };
    vector<int> rolls(goal + 1, -1), waiting = {1};
    rolls[1] = 0;
    for (int i = 0; i < waiting.size(); i++) {
        int square = waiting[i];
        for (int next = square + 1; next <= min(square + 6, goal); next++) {
            int there = leads_to(next);
            if (rolls[there] >= 0) continue;
            rolls[there] = rolls[square] + 1;
            waiting.push_back(there);
        }
    }
    return rolls[goal];
}
