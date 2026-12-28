// Tests for insert_delete_getrandom_o1.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../insert_delete_getrandom_o1.cpp"
#include <cassert>

void test_example() {
    RandomSet items;
    assert(items.add(1) == true);
    assert(items.remove(2) == false);
    assert(items.add(2) == true);
    int picked = items.pick();
    assert(picked == 1 || picked == 2);
    assert(items.remove(1) == true);
    assert(items.add(2) == false);
    assert(items.pick() == 2);
}

void test_removed_ones_stay_away() {
    RandomSet items;
    for (int x = 0; x < 10; x++) items.add(x);
    for (int x = 0; x < 10; x += 2) assert(items.remove(x) == true);
    unordered_set<int> picked;
    for (int i = 0; i < 500; i++) picked.insert(items.pick());
    assert(picked == unordered_set<int>{1, 3, 5, 7, 9});
}

void test_removing_one_after_another() {
    RandomSet items;
    for (int x : vector<int>{1, 2, 3}) {
        items.add(x);
    }
    assert(items.remove(1) == true);
    assert(items.remove(3) == true);
    assert(items.remove(3) == false);
    assert(items.pick() == 2);
}

void test_back_again() {
    RandomSet items;
    items.add(5);
    assert(items.remove(5) == true);
    assert(items.add(5) == true);
    assert(items.pick() == 5);
}

void test_equal_chances() {
    RandomSet items;
    for (int x = 0; x < 4; x++) items.add(x);
    vector<int> times(4);
    for (int i = 0; i < 8'000; i++) {
        int x = items.pick();
        assert(x >= 0 && x < 4);
        times[x]++;
    }
    for (int count : times) assert(count > 1'600 && count < 2'400 && "some are picked much more often");
}

void test_quick() {
    RandomSet items;
    for (int x = 0; x < 400'000; x++) {
        assert(items.add(x) == true);
        int picked = items.pick();
        assert(picked >= 0 && picked <= x);
    }
    for (int x = 399'999; x >= 0; x--) assert(items.remove(x) == true);
}

void test_only_one_to_pick() {
    RandomSet items;
    assert(items.add(-7) == true);
    assert(items.pick() == -7);
    assert(items.pick() == -7);
}

void test_remove_from_an_empty_one() {
    RandomSet items;
    assert(items.remove(0) == false);
    assert(items.add(0) == true);
    assert(items.remove(0) == true);
    assert(items.remove(0) == false);
}

void test_adding_twice_keeps_one() {
    RandomSet items;
    assert(items.add(3) == true);
    assert(items.add(3) == false);
    assert(items.remove(3) == true);
    assert(items.remove(3) == false);
}

void test_the_moved_one_can_be_removed() {
    RandomSet items;
    for (int x : vector<int>{1, 2, 3, 4}) {
        items.add(x);
    }
    assert(items.remove(2) == true);
    assert(items.remove(4) == true);
    assert(items.remove(1) == true);
    assert(items.pick() == 3);
}

void test_two_separate_sets() {
    RandomSet one;
    RandomSet other;
    assert(one.add(1) == true);
    assert(other.add(1) == true);
    assert(one.remove(1) == true);
    assert(other.pick() == 1);
}

void test_random_1() {
    RandomSet items;
    assert(items.add(4) == true);
    assert(items.pick() == 4);
    assert(items.pick() == 4);
    assert(items.add(3) == true);
    assert(items.remove(4) == true);
    assert(items.pick() == 3);
    assert(items.add(1) == true);
    assert(items.remove(3) == true);
    assert(items.remove(1) == true);
    assert(items.add(5) == true);
    assert(items.pick() == 5);
}

void test_random_2() {
    RandomSet items;
    assert(items.add(4) == true);
    assert(items.add(5) == true);
    assert(items.remove(3) == false);
    assert(items.remove(5) == true);
    assert(items.pick() == 4);
    assert(items.pick() == 4);
    assert(items.add(5) == true);
    assert(items.remove(3) == false);
    assert(items.remove(4) == true);
    assert(items.remove(1) == false);
    assert(items.pick() == 5);
    assert(items.remove(4) == false);
    assert(items.pick() == 5);
    assert(items.remove(3) == false);
}

void test_random_3() {
    RandomSet items;
    assert(items.add(5) == true);
    assert(items.remove(1) == false);
    assert(items.pick() == 5);
    assert(items.pick() == 5);
    assert(items.remove(2) == false);
    assert(items.add(1) == true);
    assert(items.add(3) == true);
    assert(items.add(2) == true);
    assert(items.add(1) == false);
    assert(items.remove(2) == true);
}

void test_random_4() {
    RandomSet items;
    assert(items.add(4) == true);
    assert(items.pick() == 4);
    assert(items.pick() == 4);
    assert(items.pick() == 4);
    assert(items.remove(1) == false);
    assert(items.pick() == 4);
    assert(items.pick() == 4);
    assert(items.add(5) == true);
    assert(items.add(1) == true);
    assert(items.add(5) == false);
    assert(items.remove(5) == true);
    assert(items.add(2) == true);
    assert(items.add(1) == false);
}

void test_random_5() {
    RandomSet items;
    assert(items.add(2) == true);
    assert(items.remove(2) == true);
    assert(items.add(3) == true);
    assert(items.pick() == 3);
    assert(items.pick() == 3);
    assert(items.pick() == 3);
    assert(items.pick() == 3);
    assert(items.pick() == 3);
    assert(items.add(3) == false);
}

void test_random_6() {
    RandomSet items;
    assert(items.add(3) == true);
    assert(items.pick() == 3);
    assert(items.pick() == 3);
    assert(items.remove(4) == false);
    assert(items.pick() == 3);
    assert(items.pick() == 3);
    assert(items.add(5) == true);
    assert(items.add(5) == false);
    assert(items.remove(3) == true);
    assert(items.pick() == 5);
    assert(items.pick() == 5);
    assert(items.pick() == 5);
    assert(items.pick() == 5);
    assert(items.pick() == 5);
    assert(items.pick() == 5);
}

void test_random_7() {
    RandomSet items;
    assert(items.add(4) == true);
    assert(items.remove(4) == true);
    assert(items.add(2) == true);
    assert(items.pick() == 2);
    assert(items.remove(3) == false);
    assert(items.remove(3) == false);
    assert(items.add(1) == true);
    assert(items.remove(2) == true);
    assert(items.pick() == 1);
    assert(items.pick() == 1);
}

void test_random_8() {
    RandomSet items;
    assert(items.add(5) == true);
    assert(items.pick() == 5);
    assert(items.pick() == 5);
    assert(items.remove(5) == true);
    assert(items.add(3) == true);
    assert(items.remove(3) == true);
    assert(items.add(1) == true);
    assert(items.pick() == 1);
    assert(items.pick() == 1);
}

void test_random_9() {
    RandomSet items;
    assert(items.add(2) == true);
    assert(items.remove(1) == false);
    assert(items.pick() == 2);
    assert(items.pick() == 2);
    assert(items.pick() == 2);
    assert(items.remove(2) == true);
    assert(items.add(3) == true);
    assert(items.pick() == 3);
    assert(items.pick() == 3);
    assert(items.pick() == 3);
    assert(items.add(3) == false);
    assert(items.pick() == 3);
    assert(items.pick() == 3);
    assert(items.pick() == 3);
    assert(items.remove(5) == false);
}

void test_random_10() {
    RandomSet items;
    assert(items.add(2) == true);
    assert(items.remove(5) == false);
    assert(items.add(3) == true);
    assert(items.remove(3) == true);
    assert(items.pick() == 2);
    assert(items.pick() == 2);
    assert(items.add(5) == true);
    assert(items.add(4) == true);
    assert(items.add(4) == false);
    assert(items.remove(5) == true);
    assert(items.add(2) == false);
}

void test_random_11() {
    RandomSet items;
    assert(items.add(5) == true);
    assert(items.pick() == 5);
    assert(items.add(4) == true);
    assert(items.remove(4) == true);
    assert(items.pick() == 5);
    assert(items.pick() == 5);
    assert(items.remove(5) == true);
    assert(items.add(1) == true);
    assert(items.pick() == 1);
    assert(items.add(3) == true);
    assert(items.add(2) == true);
    assert(items.remove(3) == true);
    assert(items.remove(1) == true);
}

void test_random_12() {
    RandomSet items;
    assert(items.add(1) == true);
    assert(items.remove(4) == false);
    assert(items.remove(2) == false);
    assert(items.pick() == 1);
    assert(items.pick() == 1);
    assert(items.remove(1) == true);
    assert(items.add(5) == true);
    assert(items.add(5) == false);
    assert(items.pick() == 5);
    assert(items.pick() == 5);
    assert(items.pick() == 5);
    assert(items.pick() == 5);
}

void test_two_of_them_share_nothing() {
    RandomSet items;
    assert(items.add(4) == true);
    assert(items.pick() == 4);
    assert(items.pick() == 4);
    assert(items.add(3) == true);
    assert(items.remove(4) == true);
    RandomSet other_items;
    assert(other_items.add(4) == true);
    assert(other_items.add(5) == true);
    assert(other_items.remove(3) == false);
    assert(other_items.remove(5) == true);
    assert(other_items.pick() == 4);
    assert(other_items.pick() == 4);
    assert(other_items.add(5) == true);
    assert(other_items.remove(3) == false);
    assert(other_items.remove(4) == true);
    assert(other_items.remove(1) == false);
    assert(other_items.pick() == 5);
    assert(other_items.remove(4) == false);
    assert(other_items.pick() == 5);
    assert(other_items.remove(3) == false);
    assert(items.pick() == 3);
    assert(items.add(1) == true);
    assert(items.remove(3) == true);
    assert(items.remove(1) == true);
    assert(items.add(5) == true);
    assert(items.pick() == 5);
}
