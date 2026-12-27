// Time Based Key-Value Store
//
// Build a store that remembers old values. set saves a value with a time. get returns
// the value that was set at that time, or the latest one before it, or "" if there's
// none. For each key, the times you're given in set only go up. get must be quick,
// however many values there are.
//
// https://leetcode.com/problems/time-based-key-value-store
// Press Cmd+B to run the tests, which are in tests/test_time_based_key_value_store.cpp.

#include <algorithm>
#include <climits>
#include <queue>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;

class TimeMap {
public:
    void set(string key, string value, int time) { items[key].push_back({time, value}); }
    string get(string key, int time) {
        auto found = items.find(key);
        if (found == items.end()) return "";
        auto& values = found->second;
        auto after = upper_bound(values.begin(), values.end(), time, [](int time, auto& item) { return time < item.first; });
        return after == values.begin() ? "" : prev(after)->second;
    }
private:
    unordered_map<string, vector<pair<int, string>>> items;
};
