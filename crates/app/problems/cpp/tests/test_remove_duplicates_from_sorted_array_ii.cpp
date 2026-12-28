// Tests for remove_duplicates_from_sorted_array_ii.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../remove_duplicates_from_sorted_array_ii.cpp"
#include <cassert>

namespace preon_test {

template <class T> T joined(T first, const T& second) {
    first.insert(first.end(), second.begin(), second.end());
    return first;
}

// repeated({1, 2}, 3) is {1, 2, 1, 2, 1, 2}.
template <class T> T repeated(const T& items, int times) {
    T all;
    while (times--) all.insert(all.end(), items.begin(), items.end());
    return all;
}

vector<int> after(vector<int> numbers) {
    int count = remove_extras(numbers);
    assert(count >= 0 && count <= numbers.size() && "that's more than there were");
    numbers.resize(count);
    return numbers;
}

}  // namespace preon_test

void test_example() {
    assert(preon_test::after({1, 1, 1, 2, 2, 3}) == vector<int>{1, 1, 2, 2, 3});
}

void test_four_times() {
    assert(preon_test::after({0, 0, 1, 1, 1, 1, 2, 3, 3}) == vector<int>{0, 0, 1, 1, 2, 3, 3});
}

void test_all_equal() {
    assert(preon_test::after({4, 4, 4, 4, 4}) == vector<int>{4, 4});
}

void test_one_number() {
    assert(preon_test::after({1}) == vector<int>{1});
}

void test_just_two() {
    assert(preon_test::after({6, 6}) == vector<int>{6, 6});
}

void test_nothing_twice() {
    assert(preon_test::after({1, 2, 3, 4}) == vector<int>{1, 2, 3, 4});
}

void test_three_at_the_end() {
    assert(preon_test::after({1, 2, 3, 3, 3}) == vector<int>{1, 2, 3, 3});
}

void test_three_of_each() {
    assert(preon_test::after({1, 1, 1, 2, 2, 2, 3, 3, 3}) == vector<int>{1, 1, 2, 2, 3, 3});
}

void test_two_of_each() {
    assert(preon_test::after({1, 1, 2, 2, 3, 3}) == vector<int>{1, 1, 2, 2, 3, 3});
}

void test_negative_numbers() {
    assert(preon_test::after({-2, -2, -2, -1, 0, 0, 0}) == vector<int>{-2, -2, -1, 0, 0});
}

void test_long_list() {
    assert(preon_test::after(preon_test::joined(preon_test::repeated(vector<int>{0}, 200), preon_test::repeated(vector<int>{1}, 200))) == vector<int>{0, 0, 1, 1});
}

void test_random_1() {
    assert(preon_test::after({0, 0, 1}) == vector<int>{0, 0, 1});
}

void test_random_2() {
    assert(preon_test::after({0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1}) == vector<int>{0, 0, 1, 1});
}

void test_random_3() {
    assert(preon_test::after({0, 0, 3}) == vector<int>{0, 0, 3});
}

void test_random_4() {
    assert(preon_test::after({0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1}) == vector<int>{0, 0, 1, 1});
}

void test_random_5() {
    assert(preon_test::after({0, 0, 0, 1, 1, 1, 1, 1, 1, 1}) == vector<int>{0, 0, 1, 1});
}

void test_random_6() {
    assert(preon_test::after({0, 0, 0, 0, 1, 1, 1, 1, 1}) == vector<int>{0, 0, 1, 1});
}

void test_random_7() {
    assert(preon_test::after({0, 1, 1, 2, 3, 3, 3, 3}) == vector<int>{0, 1, 1, 2, 3, 3});
}

void test_random_8() {
    assert(preon_test::after({0, 2, 2, 4, 4, 4, 4, 4}) == vector<int>{0, 2, 2, 4, 4});
}

void test_random_9() {
    assert(preon_test::after({0, 1, 2, 2, 2, 2}) == vector<int>{0, 1, 2, 2});
}

void test_random_10() {
    assert(preon_test::after({0, 2, 4}) == vector<int>{0, 2, 4});
}

void test_random_11() {
    assert(preon_test::after({1, 2, 2, 3, 3, 3, 3}) == vector<int>{1, 2, 2, 3, 3});
}

void test_random_12() {
    assert(preon_test::after({0, 1, 1, 1, 2, 3, 3, 3, 3, 3, 4, 4}) == vector<int>{0, 1, 1, 2, 3, 3, 4, 4});
}

void test_random_13() {
    assert(preon_test::after({0, 1, 1, 1, 1}) == vector<int>{0, 1, 1});
}

void test_random_14() {
    assert(preon_test::after({0, 0, 0, 1, 1, 2, 3, 3}) == vector<int>{0, 0, 1, 1, 2, 3, 3});
}

void test_random_15() {
    assert(preon_test::after({0, 0, 0, 1, 1, 1, 1, 2, 2}) == vector<int>{0, 0, 1, 1, 2, 2});
}

void test_random_16() {
    assert(preon_test::after({0, 0, 0, 0, 0, 0, 0, 1, 1, 2, 2, 2}) == vector<int>{0, 0, 1, 1, 2, 2});
}

void test_random_17() {
    assert(preon_test::after({1, 1, 2, 3, 3}) == vector<int>{1, 1, 2, 3, 3});
}

void test_random_18() {
    assert(preon_test::after({0, 0, 2, 3}) == vector<int>{0, 0, 2, 3});
}

void test_random_19() {
    assert(preon_test::after({0, 0, 0, 0, 1}) == vector<int>{0, 0, 1});
}

void test_random_20() {
    assert(preon_test::after({0, 0, 0, 1, 1, 2, 2, 2, 2, 2, 2}) == vector<int>{0, 0, 1, 1, 2, 2});
}

void test_random_21() {
    assert(preon_test::after({1, 1, 1, 1, 2, 2, 2, 2, 2}) == vector<int>{1, 1, 2, 2});
}

void test_random_22() {
    assert(preon_test::after({0, 0, 0, 0, 1, 3, 3, 4, 4, 4}) == vector<int>{0, 0, 1, 3, 3, 4, 4});
}

void test_random_23() {
    assert(preon_test::after({0, 0, 1, 2, 3, 3, 3, 3, 4}) == vector<int>{0, 0, 1, 2, 3, 3, 4});
}

void test_random_24() {
    assert(preon_test::after({0, 1, 1, 2, 2, 2, 2}) == vector<int>{0, 1, 1, 2, 2});
}

void test_random_25() {
    assert(preon_test::after({0, 0, 0, 0, 0, 1, 2, 2, 2}) == vector<int>{0, 0, 1, 2, 2});
}

void test_every_call_starts_fresh() {
    // All in one go. An answer that still remembers something from another call fails here.
    void (*preon_tests[])() = {test_example, test_four_times, test_all_equal, test_one_number,
                               test_just_two, test_nothing_twice, test_three_at_the_end,
                               test_three_of_each, test_two_of_each, test_negative_numbers,
                               test_random_1, test_random_2, test_random_3, test_random_4,
                               test_random_5, test_random_6, test_random_7, test_random_8,
                               test_random_9, test_random_10, test_random_11, test_random_12,
                               test_random_13, test_random_14, test_random_15, test_random_16,
                               test_random_17, test_random_18, test_random_19, test_random_20,
                               test_random_21, test_random_22, test_random_23, test_random_24,
                               test_random_25};
    const int count = sizeof(preon_tests) / sizeof(preon_tests[0]);
    for (int i = 0; i < count; i++) preon_tests[i]();
    for (int i = count; i--;) preon_tests[i]();
}
