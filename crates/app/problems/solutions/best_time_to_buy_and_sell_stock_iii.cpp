// Best Time to Buy and Sell Stock III
//
// Each number is a share's price on one day. You can buy and sell at most twice, and
// must sell the first share before you buy the second. Return the biggest total
// profit, or 0 if there's none.
//
// [3, 3, 5, 0, 0, 3, 1, 4] -> 6, from 0 to 3 and from 1 to 4
//
// https://leetcode.com/problems/best-time-to-buy-and-sell-stock-iii
// Press Cmd+B to run the tests, which are in tests/test_best_time_to_buy_and_sell_stock_iii.cpp.

#include <algorithm>
#include <climits>
#include <queue>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;

int max_profit(vector<int>& prices) {
    // What you have after buying or selling the first and the second share.
    int buy1 = INT_MIN, sell1 = 0, buy2 = INT_MIN, sell2 = 0;
    for (int price : prices) {
        buy1 = max(buy1, -price);
        sell1 = max(sell1, buy1 + price);
        buy2 = max(buy2, sell1 - price);
        sell2 = max(sell2, buy2 + price);
    }
    return sell2;
}
