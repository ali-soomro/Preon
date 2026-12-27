// Tests for remove_element.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../remove_element.cpp"
#include <cassert>

namespace test {

vector<int> after(vector<int> numbers, int value) {
    int count = remove_element(numbers, value);
    assert(count >= 0 && count <= numbers.size() && "that's more than there were");
    numbers.resize(count);
    sort(numbers.begin(), numbers.end());
    return numbers;
}

}  // namespace test

void test_example() {
    assert(test::after({3, 2, 2, 3}, 3) == vector<int>{2, 2});
}

void test_in_between() {
    assert(test::after({0, 1, 2, 2, 3, 0, 4, 2}, 2) == vector<int>{0, 0, 1, 3, 4});
}

void test_not_there() {
    assert(test::after({1, 2}, 5) == vector<int>{1, 2});
}

void test_all_of_them() {
    assert(test::after({7, 7, 7}, 7) == vector<int>{});
}

void test_at_the_end() {
    assert(test::after({4, 5}, 5) == vector<int>{4});
}

void test_empty_list() {
    assert(test::after({}, 1) == vector<int>{});
}

void test_only_that_number() {
    assert(test::after({3}, 3) == vector<int>{});
}

void test_one_other_number() {
    assert(test::after({3}, 2) == vector<int>{3});
}

void test_next_to_each_other() {
    assert(test::after({2, 2, 3, 2, 2, 2}, 2) == vector<int>{3});
}

void test_removing_zeros() {
    assert(test::after({0, 1, 0, 2, 0}, 0) == vector<int>{1, 2});
}

void test_at_both_ends() {
    assert(test::after({6, 1, 2, 6}, 6) == vector<int>{1, 2});
}

void test_others_stay_twice() {
    assert(test::after({5, -1, 5, 8}, -1) == vector<int>{5, 5, 8});
}

void test_random_1() {
    assert(test::after({1, 4, 4}, 0) == vector<int>{1, 4, 4});
}

void test_random_2() {
    assert(test::after({3, 4, 4, 3, 4}, 1) == vector<int>{3, 3, 4, 4, 4});
}

void test_random_3() {
    assert(test::after({0, 0, 0, 2, 0}, 2) == vector<int>{0, 0, 0, 0});
}

void test_random_4() {
    assert(test::after({2, 2, 1, 4, 3, 3}, 0) == vector<int>{1, 2, 2, 3, 3, 4});
}

void test_random_5() {
    assert(test::after({0, 4, 2, 4, 2, 3, 1, 0}, 3) == vector<int>{0, 0, 1, 2, 2, 4, 4});
}

void test_random_6() {
    assert(test::after({1, 2, 3, 3, 3, 4, 3, 2}, 3) == vector<int>{1, 2, 2, 4});
}

void test_random_7() {
    assert(test::after({0, 4, 4}, 0) == vector<int>{4, 4});
}

void test_random_8() {
    assert(test::after({0, 3, 1, 0, 2, 4}, 4) == vector<int>{0, 0, 1, 2, 3});
}

void test_random_9() {
    assert(test::after({0, 3, 2}, 3) == vector<int>{0, 2});
}

void test_random_10() {
    assert(test::after({4, 0, 0, 2}, 2) == vector<int>{0, 0, 4});
}

void test_random_11() {
    assert(test::after({1, 0, 2, 3, 2}, 2) == vector<int>{0, 1, 3});
}

void test_random_12() {
    assert(test::after({0, 1, 2}, 2) == vector<int>{0, 1});
}

void test_random_13() {
    assert(test::after({2, 0, 0, 3}, 1) == vector<int>{0, 0, 2, 3});
}

void test_random_14() {
    assert(test::after({3, 0, 2}, 4) == vector<int>{0, 2, 3});
}

void test_random_15() {
    assert(test::after({0, 2, 1, 4, 2, 0}, 1) == vector<int>{0, 0, 2, 2, 4});
}

void test_random_16() {
    assert(test::after({2, 3, 2, 3}, 1) == vector<int>{2, 2, 3, 3});
}

void test_random_17() {
    assert(test::after({1, 3, 4, 1}, 4) == vector<int>{1, 1, 3});
}

void test_random_18() {
    assert(test::after({4, 2, 3, 1, 3, 4, 3, 1}, 3) == vector<int>{1, 1, 2, 4, 4});
}

void test_random_19() {
    assert(test::after({0, 0, 1, 3, 4, 2}, 3) == vector<int>{0, 0, 1, 2, 4});
}

void test_random_20() {
    assert(test::after({2, 2, 0, 0}, 3) == vector<int>{0, 0, 2, 2});
}

void test_random_21() {
    assert(test::after({1, 2, 2, 0, 2, 1, 4, 1}, 4) == vector<int>{0, 1, 1, 1, 2, 2, 2});
}

void test_random_22() {
    assert(test::after({4, 3, 3, 3, 1, 1, 3}, 1) == vector<int>{3, 3, 3, 3, 4});
}

void test_random_23() {
    assert(test::after({1, 0, 4, 0, 2, 1, 4, 2}, 1) == vector<int>{0, 0, 2, 2, 4, 4});
}

void test_random_24() {
    assert(test::after({1, 2, 4}, 3) == vector<int>{1, 2, 4});
}

void test_random_25() {
    assert(test::after({4, 4, 0, 3, 0, 1, 0, 1, 1}, 3) == vector<int>{0, 0, 0, 1, 1, 1, 4, 4});
}

void test_every_call_starts_fresh() {
    assert(test::after({7, 7, 7}, 7) == vector<int>{});
    assert(test::after({4, 4, 0, 3, 0, 1, 0, 1, 1}, 3) == vector<int>{0, 0, 0, 1, 1, 1, 4, 4});
    assert(test::after({4, 5}, 5) == vector<int>{4});
    assert(test::after({1, 2, 2, 0, 2, 1, 4, 1}, 4) == vector<int>{0, 1, 1, 1, 2, 2, 2});
    assert(test::after({3}, 2) == vector<int>{3});
    assert(test::after({7, 7, 7}, 7) == vector<int>{});
    assert(test::after({4, 4, 0, 3, 0, 1, 0, 1, 1}, 3) == vector<int>{0, 0, 0, 1, 1, 1, 4, 4});
}
