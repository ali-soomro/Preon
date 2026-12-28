// Tests for remove_element.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../remove_element.cpp"
#include <cassert>

namespace preon_test {

vector<int> after(vector<int> numbers, int value) {
    int count = remove_element(numbers, value);
    assert(count >= 0 && count <= numbers.size() && "that's more than there were");
    numbers.resize(count);
    sort(numbers.begin(), numbers.end());
    return numbers;
}

}  // namespace preon_test

void test_example() {
    assert(preon_test::after({3, 2, 2, 3}, 3) == vector<int>{2, 2});
}

void test_in_between() {
    assert(preon_test::after({0, 1, 2, 2, 3, 0, 4, 2}, 2) == vector<int>{0, 0, 1, 3, 4});
}

void test_not_there() {
    assert(preon_test::after({1, 2}, 5) == vector<int>{1, 2});
}

void test_all_of_them() {
    assert(preon_test::after({7, 7, 7}, 7) == vector<int>{});
}

void test_at_the_end() {
    assert(preon_test::after({4, 5}, 5) == vector<int>{4});
}

void test_empty_list() {
    assert(preon_test::after({}, 1) == vector<int>{});
}

void test_only_that_number() {
    assert(preon_test::after({3}, 3) == vector<int>{});
}

void test_one_other_number() {
    assert(preon_test::after({3}, 2) == vector<int>{3});
}

void test_next_to_each_other() {
    assert(preon_test::after({2, 2, 3, 2, 2, 2}, 2) == vector<int>{3});
}

void test_removing_zeros() {
    assert(preon_test::after({0, 1, 0, 2, 0}, 0) == vector<int>{1, 2});
}

void test_at_both_ends() {
    assert(preon_test::after({6, 1, 2, 6}, 6) == vector<int>{1, 2});
}

void test_others_stay_twice() {
    assert(preon_test::after({5, -1, 5, 8}, -1) == vector<int>{5, 5, 8});
}

void test_random_1() {
    assert(preon_test::after({1, 4, 4}, 0) == vector<int>{1, 4, 4});
}

void test_random_2() {
    assert(preon_test::after({3, 4, 4, 3, 4}, 1) == vector<int>{3, 3, 4, 4, 4});
}

void test_random_3() {
    assert(preon_test::after({0, 0, 0, 2, 0}, 2) == vector<int>{0, 0, 0, 0});
}

void test_random_4() {
    assert(preon_test::after({2, 2, 1, 4, 3, 3}, 0) == vector<int>{1, 2, 2, 3, 3, 4});
}

void test_random_5() {
    assert(preon_test::after({0, 4, 2, 4, 2, 3, 1, 0}, 3) == vector<int>{0, 0, 1, 2, 2, 4, 4});
}

void test_random_6() {
    assert(preon_test::after({1, 2, 3, 3, 3, 4, 3, 2}, 3) == vector<int>{1, 2, 2, 4});
}

void test_random_7() {
    assert(preon_test::after({0, 4, 4}, 0) == vector<int>{4, 4});
}

void test_random_8() {
    assert(preon_test::after({0, 3, 1, 0, 2, 4}, 4) == vector<int>{0, 0, 1, 2, 3});
}

void test_random_9() {
    assert(preon_test::after({0, 3, 2}, 3) == vector<int>{0, 2});
}

void test_random_10() {
    assert(preon_test::after({4, 0, 0, 2}, 2) == vector<int>{0, 0, 4});
}

void test_random_11() {
    assert(preon_test::after({1, 0, 2, 3, 2}, 2) == vector<int>{0, 1, 3});
}

void test_random_12() {
    assert(preon_test::after({0, 1, 2}, 2) == vector<int>{0, 1});
}

void test_random_13() {
    assert(preon_test::after({2, 0, 0, 3}, 1) == vector<int>{0, 0, 2, 3});
}

void test_random_14() {
    assert(preon_test::after({3, 0, 2}, 4) == vector<int>{0, 2, 3});
}

void test_random_15() {
    assert(preon_test::after({0, 2, 1, 4, 2, 0}, 1) == vector<int>{0, 0, 2, 2, 4});
}

void test_random_16() {
    assert(preon_test::after({2, 3, 2, 3}, 1) == vector<int>{2, 2, 3, 3});
}

void test_random_17() {
    assert(preon_test::after({1, 3, 4, 1}, 4) == vector<int>{1, 1, 3});
}

void test_random_18() {
    assert(preon_test::after({4, 2, 3, 1, 3, 4, 3, 1}, 3) == vector<int>{1, 1, 2, 4, 4});
}

void test_random_19() {
    assert(preon_test::after({0, 0, 1, 3, 4, 2}, 3) == vector<int>{0, 0, 1, 2, 4});
}

void test_random_20() {
    assert(preon_test::after({2, 2, 0, 0}, 3) == vector<int>{0, 0, 2, 2});
}

void test_random_21() {
    assert(preon_test::after({1, 2, 2, 0, 2, 1, 4, 1}, 4) == vector<int>{0, 1, 1, 1, 2, 2, 2});
}

void test_random_22() {
    assert(preon_test::after({4, 3, 3, 3, 1, 1, 3}, 1) == vector<int>{3, 3, 3, 3, 4});
}

void test_random_23() {
    assert(preon_test::after({1, 0, 4, 0, 2, 1, 4, 2}, 1) == vector<int>{0, 0, 2, 2, 4, 4});
}

void test_random_24() {
    assert(preon_test::after({1, 2, 4}, 3) == vector<int>{1, 2, 4});
}

void test_random_25() {
    assert(preon_test::after({4, 4, 0, 3, 0, 1, 0, 1, 1}, 3) == vector<int>{0, 0, 0, 1, 1, 1, 4, 4});
}

void test_every_call_starts_fresh() {
    // All in one go. An answer that still remembers something from another call fails here.
    void (*preon_tests[])() = {test_example, test_in_between, test_not_there, test_all_of_them,
                               test_at_the_end, test_empty_list, test_only_that_number,
                               test_one_other_number, test_next_to_each_other, test_removing_zeros,
                               test_at_both_ends, test_others_stay_twice, test_random_1, test_random_2,
                               test_random_3, test_random_4, test_random_5, test_random_6,
                               test_random_7, test_random_8, test_random_9, test_random_10,
                               test_random_11, test_random_12, test_random_13, test_random_14,
                               test_random_15, test_random_16, test_random_17, test_random_18,
                               test_random_19, test_random_20, test_random_21, test_random_22,
                               test_random_23, test_random_24, test_random_25};
    const int count = sizeof(preon_tests) / sizeof(preon_tests[0]);
    for (int i = 0; i < count; i++) preon_tests[i]();
    for (int i = count; i--;) preon_tests[i]();
}
