// LRU Cache
//
// Build a store with limited space. When it's full and a new key is added, the one
// that hasn't been used for the longest time is removed. Both get and put count as
// using a key. get returns -1 for a key that isn't there. Both must be quick, however
// much is stored.
//
// https://leetcode.com/problems/lru-cache
// Press Cmd+B to run the tests, which are in tests/test_lru_cache.cpp.

#include <algorithm>
#include <climits>
#include <queue>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;

class LRUCache {
public:
    LRUCache(int size) { capacity = size; }
    int get(int key) {
        auto found = items.find(key);
        if (found == items.end()) return -1;
        use(found->second);
        return found->second.value;
    }
    void put(int key, int value) {
        Item& item = items[key];
        item.key = key;
        item.value = value;
        use(item);
        if (items.size() > capacity) {
            Item* oldest = ends.after;
            remove(*oldest);
            items.erase(oldest->key);
        }
    }
private:
    // They're linked in a circle: after ends comes the oldest, and before it is the newest.
    struct Item {
        int key = 0, value = 0;
        Item *before = this, *after = this;
    } ends;
    inline static int capacity;
    unordered_map<int, Item> items;

    void remove(Item& item) {
        item.before->after = item.after;
        item.after->before = item.before;
    }
    void use(Item& item) {
        remove(item);
        item.before = ends.before;
        item.after = &ends;
        item.before->after = ends.before = &item;
    }
};
