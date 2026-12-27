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
        string found;
        for (auto& [t, value] : items[key])
            if (t <= time) found = value;
        return found;
    }
private:
    unordered_map<string, vector<pair<int, string>>> items;
};
