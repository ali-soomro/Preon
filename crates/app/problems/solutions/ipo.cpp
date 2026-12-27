// IPO
//
// You can do at most k projects, one after another. Project i needs a capital of
// needs[i] before you can start it, and adds profits[i] to your capital. Doing it
// doesn't use up the capital it needs. Each project can be done once. Return the
// biggest capital you can end up with. There can be very many projects, so looking
// through all of them each time is too slow.
//
// k = 2, capital 0, profits [1, 2, 3] and needs [0, 1, 1] -> 4
//
// https://leetcode.com/problems/ipo
// Press Cmd+B to run the tests, which are in tests/test_ipo.cpp.

#include <algorithm>
#include <climits>
#include <queue>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;

int best_capital(int k, int capital, vector<int>& profits, vector<int>& needs) {
    vector<pair<int, int>> waiting;
    for (int i = 0; i < needs.size(); i++) waiting.push_back({needs[i], profits[i]});
    sort(waiting.begin(), waiting.end());
    priority_queue<int> ready;
    int next = 0;
    while (k--) {
        for (; next < waiting.size() && waiting[next].first <= capital; next++) ready.push(waiting[next].second);
        if (ready.empty()) break;
        capital += ready.top();
        ready.pop();
    }
    return capital;
}
