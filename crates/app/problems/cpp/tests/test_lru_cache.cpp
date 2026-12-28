// Tests for lru_cache.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../lru_cache.cpp"
#include <cassert>

void test_example() {
    LRUCache cache(2);
    cache.put(1, 1);
    cache.put(2, 2);
    assert(cache.get(1) == 1);
    cache.put(3, 3);
    assert(cache.get(2) == -1);
    cache.put(4, 4);
    assert(cache.get(1) == -1);
    assert(cache.get(3) == 3);
    assert(cache.get(4) == 4);
}

void test_new_value() {
    LRUCache cache(2);
    cache.put(1, 1);
    cache.put(2, 2);
    cache.put(1, 10);
    cache.put(3, 3);
    assert(cache.get(1) == 10);
    assert(cache.get(2) == -1);
    assert(cache.get(3) == 3);
}

void test_space_for_one() {
    LRUCache cache(1);
    cache.put(1, 1);
    cache.put(2, 2);
    assert(cache.get(1) == -1);
    assert(cache.get(2) == 2);
}

void test_missing() {
    assert(LRUCache(3).get(7) == -1);
}

void test_quick() {
    LRUCache cache(200'000);
    for (int i = 0; i < 200'000; i++) cache.put(i, i);
    for (int i = 0; i < 200'000; i++) assert(cache.get(199'999 - i) == 199'999 - i);
}

void test_new_value_when_full() {
    LRUCache cache(2);
    cache.put(1, 1);
    cache.put(2, 2);
    cache.put(2, 20);
    assert(cache.get(1) == 1);
    assert(cache.get(2) == 20);
}

void test_quick_when_full() {
    LRUCache cache(200'000);
    for (int i = 0; i < 400'000; i++) cache.put(i, i);
    assert(cache.get(199'999) == -1);
    assert(cache.get(200'000) == 200'000);
}

void test_each_has_its_own_space() {
    LRUCache large(2);
    LRUCache small(1);
    large.put(1, 10);
    large.put(2, 20);
    small.put(1, 30);
    small.put(2, 40);
    assert(large.get(1) == 10);
    assert(large.get(2) == 20);
    assert(small.get(1) == -1);
    assert(small.get(2) == 40);
}

void test_getting_keeps_it() {
    LRUCache cache(2);
    cache.put(1, 10);
    cache.put(2, 20);
    assert(cache.get(1) == 10);
    assert(cache.get(1) == 10);
    cache.put(3, 30);
    assert(cache.get(1) == 10);
    assert(cache.get(2) == -1);
}

void test_a_failed_get_changes_nothing() {
    LRUCache cache(2);
    cache.put(1, 10);
    cache.put(2, 20);
    assert(cache.get(9) == -1);
    cache.put(3, 30);
    assert(cache.get(1) == -1);
    assert(cache.get(2) == 20);
    assert(cache.get(3) == 30);
}

void test_removed_and_put_again() {
    LRUCache cache(1);
    cache.put(1, 10);
    cache.put(2, 20);
    cache.put(1, 11);
    assert(cache.get(2) == -1);
    assert(cache.get(1) == 11);
}

void test_key_and_value_zero() {
    LRUCache cache(2);
    cache.put(0, 0);
    assert(cache.get(0) == 0);
    assert(cache.get(1) == -1);
}

void test_random_1() {
    LRUCache cache(3);
    cache.put(3, 39);
    cache.put(5, 97);
    cache.put(1, 16);
    assert(cache.get(5) == 97);
    assert(cache.get(1) == 16);
    assert(cache.get(5) == 97);
    assert(cache.get(3) == 39);
    assert(cache.get(1) == 16);
    cache.put(2, 60);
    assert(cache.get(3) == 39);
    cache.put(3, 19);
    cache.put(3, 23);
}

void test_random_2() {
    LRUCache cache(2);
    cache.put(2, 34);
    cache.put(3, 8);
    assert(cache.get(2) == 34);
    cache.put(2, 91);
    assert(cache.get(3) == 8);
    assert(cache.get(3) == 8);
    assert(cache.get(2) == 91);
    assert(cache.get(2) == 91);
    cache.put(1, 70);
    cache.put(5, 41);
    assert(cache.get(2) == -1);
    cache.put(3, 36);
}

void test_random_3() {
    LRUCache cache(1);
    cache.put(4, 13);
    assert(cache.get(4) == 13);
    assert(cache.get(4) == 13);
    assert(cache.get(4) == 13);
    assert(cache.get(4) == 13);
    cache.put(1, 87);
    cache.put(2, 5);
    cache.put(5, 90);
    cache.put(2, 66);
}

void test_random_4() {
    LRUCache cache(2);
    cache.put(1, 35);
    cache.put(3, 33);
    cache.put(2, 63);
    assert(cache.get(3) == 33);
    assert(cache.get(2) == 63);
    cache.put(4, 76);
    assert(cache.get(2) == 63);
    assert(cache.get(2) == 63);
    assert(cache.get(2) == 63);
    assert(cache.get(1) == -1);
    cache.put(1, 70);
    cache.put(3, 12);
    cache.put(4, 39);
    cache.put(3, 73);
}

void test_random_5() {
    LRUCache cache(1);
    cache.put(1, 5);
    assert(cache.get(1) == 5);
    assert(cache.get(1) == 5);
    cache.put(1, 80);
    cache.put(3, 50);
    assert(cache.get(1) == -1);
    assert(cache.get(1) == -1);
    assert(cache.get(3) == 50);
    assert(cache.get(1) == -1);
}

void test_random_6() {
    LRUCache cache(3);
    cache.put(1, 67);
    cache.put(5, 47);
    assert(cache.get(1) == 67);
    cache.put(3, 79);
    cache.put(2, 39);
    assert(cache.get(1) == 67);
    cache.put(2, 59);
    assert(cache.get(1) == 67);
    assert(cache.get(2) == 59);
    assert(cache.get(2) == 59);
}

void test_random_7() {
    LRUCache cache(2);
    cache.put(3, 98);
    assert(cache.get(3) == 98);
    assert(cache.get(3) == 98);
    cache.put(2, 75);
    assert(cache.get(2) == 75);
    assert(cache.get(3) == 98);
    assert(cache.get(3) == 98);
    cache.put(1, 65);
    cache.put(3, 69);
    cache.put(1, 32);
    assert(cache.get(2) == -1);
    assert(cache.get(1) == 32);
}

void test_random_8() {
    LRUCache cache(2);
    cache.put(2, 90);
    cache.put(2, 69);
    assert(cache.get(2) == 69);
    assert(cache.get(2) == 69);
    cache.put(5, 69);
    assert(cache.get(2) == 69);
    cache.put(1, 23);
    assert(cache.get(1) == 23);
    cache.put(1, 16);
    assert(cache.get(1) == 16);
    assert(cache.get(1) == 16);
}

void test_random_9() {
    LRUCache cache(3);
    cache.put(3, 40);
    cache.put(5, 71);
    cache.put(2, 17);
    cache.put(2, 39);
    assert(cache.get(5) == 71);
    assert(cache.get(5) == 71);
    cache.put(5, 68);
    assert(cache.get(3) == 40);
    cache.put(3, 27);
    assert(cache.get(3) == 27);
    cache.put(2, 80);
}

void test_random_10() {
    LRUCache cache(1);
    cache.put(4, 11);
    cache.put(1, 48);
    assert(cache.get(4) == -1);
    cache.put(5, 26);
    cache.put(5, 22);
    assert(cache.get(4) == -1);
    assert(cache.get(4) == -1);
    assert(cache.get(4) == -1);
    cache.put(2, 39);
    cache.put(4, 91);
}

void test_random_11() {
    LRUCache cache(2);
    cache.put(5, 9);
    assert(cache.get(5) == 9);
    cache.put(3, 57);
    cache.put(1, 49);
    assert(cache.get(1) == 49);
    cache.put(3, 22);
    assert(cache.get(1) == 49);
    assert(cache.get(1) == 49);
    assert(cache.get(3) == 22);
    assert(cache.get(5) == -1);
}

void test_random_12() {
    LRUCache cache(2);
    cache.put(4, 94);
    assert(cache.get(4) == 94);
    assert(cache.get(4) == 94);
    cache.put(4, 72);
    cache.put(2, 28);
    assert(cache.get(2) == 28);
    cache.put(5, 3);
    assert(cache.get(5) == 3);
    cache.put(5, 34);
}

void test_two_of_them_share_nothing() {
    LRUCache cache(3);
    cache.put(3, 39);
    cache.put(5, 97);
    cache.put(1, 16);
    assert(cache.get(5) == 97);
    assert(cache.get(1) == 16);
    LRUCache other_cache(2);
    other_cache.put(2, 34);
    other_cache.put(3, 8);
    assert(other_cache.get(2) == 34);
    other_cache.put(2, 91);
    assert(other_cache.get(3) == 8);
    assert(other_cache.get(3) == 8);
    assert(other_cache.get(2) == 91);
    assert(other_cache.get(2) == 91);
    other_cache.put(1, 70);
    other_cache.put(5, 41);
    assert(other_cache.get(2) == -1);
    other_cache.put(3, 36);
    assert(cache.get(5) == 97);
    assert(cache.get(3) == 39);
    assert(cache.get(1) == 16);
    cache.put(2, 60);
    assert(cache.get(3) == 39);
    cache.put(3, 19);
    cache.put(3, 23);
}
