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
    vector<int> best(amount + 1, amount + 1);
    best[0] = 0;
    for (int a = 1; a <= amount; a++)
        for (int coin : coins)
            if (coin <= a) best[a] = min(best[a], best[a - coin] + 1);
    return best[amount] > amount ? -1 : best[amount];
}
