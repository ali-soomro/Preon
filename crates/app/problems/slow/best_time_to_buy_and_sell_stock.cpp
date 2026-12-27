// Best Time to Buy and Sell Stock
//
// Each number is a share's price on one day. Buy on one day and sell on a later day.
// Return the biggest profit you can make, or 0 if you can't make any. It must be quick
// for long lists too.
//
// [7, 1, 5, 3, 6, 4] -> 5, buying at 1 and selling at 6
//
// https://leetcode.com/problems/best-time-to-buy-and-sell-stock
// Press Cmd+B to run the tests, which are in tests/test_best_time_to_buy_and_sell_stock.cpp.

#include <algorithm>
#include <climits>
#include <queue>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;

int max_profit(vector<int>& prices) {
    int best = 0;
    for (int i = 0; i < prices.size(); i++)
        for (int j = i + 1; j < prices.size(); j++) best = max(best, prices[j] - prices[i]);
    return best;
}
