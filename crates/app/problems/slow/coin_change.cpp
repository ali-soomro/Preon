// Coin Change
//
// You have as many of each coin as you like. Return the smallest number of coins that
// make exactly the amount, or -1 if it can't be done. It must be quick for big amounts
// too.
//
// [1, 2, 5] and 11 -> 3, from 5 + 5 + 1
//
// https://leetcode.com/problems/coin-change
// Press Cmd+B to run the tests, which are in tests/test_coin_change.cpp.

#include <algorithm>
#include <climits>
#include <queue>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;

int coin_change(vector<int>& coins, int amount) {
    if (amount == 0) return 0;
    int best = -1;
    for (int coin : coins)
        if (coin <= amount) {
            int rest = coin_change(coins, amount - coin);
            if (rest >= 0 && (best < 0 || rest + 1 < best)) best = rest + 1;
        }
    return best;
}
