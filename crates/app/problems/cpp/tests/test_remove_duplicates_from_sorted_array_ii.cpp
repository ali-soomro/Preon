// Tests for remove_duplicates_from_sorted_array_ii.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../remove_duplicates_from_sorted_array_ii.cpp"
#include <cassert>

namespace test {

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

}  // namespace test

void test_example() {
    assert(test::after({1, 1, 1, 2, 2, 3}) == vector<int>{1, 1, 2, 2, 3});
}

void test_four_times() {
    assert(test::after({0, 0, 1, 1, 1, 1, 2, 3, 3}) == vector<int>{0, 0, 1, 1, 2, 3, 3});
}

void test_all_equal() {
    assert(test::after({4, 4, 4, 4, 4}) == vector<int>{4, 4});
}

void test_one_number() {
    assert(test::after({1}) == vector<int>{1});
}

void test_just_two() {
    assert(test::after({6, 6}) == vector<int>{6, 6});
}

void test_nothing_twice() {
    assert(test::after({1, 2, 3, 4}) == vector<int>{1, 2, 3, 4});
}

void test_three_at_the_end() {
    assert(test::after({1, 2, 3, 3, 3}) == vector<int>{1, 2, 3, 3});
}

void test_three_of_each() {
    assert(test::after({1, 1, 1, 2, 2, 2, 3, 3, 3}) == vector<int>{1, 1, 2, 2, 3, 3});
}

void test_two_of_each() {
    assert(test::after({1, 1, 2, 2, 3, 3}) == vector<int>{1, 1, 2, 2, 3, 3});
}

void test_negative_numbers() {
    assert(test::after({-2, -2, -2, -1, 0, 0, 0}) == vector<int>{-2, -2, -1, 0, 0});
}

void test_long_list() {
    assert(test::after(test::joined(test::repeated(vector<int>{0}, 200), test::repeated(vector<int>{1}, 200))) == vector<int>{0, 0, 1, 1});
}

void test_random_1() {
    assert(test::after({0, 0, 1}) == vector<int>{0, 0, 1});
}

void test_random_2() {
    assert(test::after({0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1}) == vector<int>{0, 0, 1, 1});
}

void test_random_3() {
    assert(test::after({0, 0, 3}) == vector<int>{0, 0, 3});
}

void test_random_4() {
    assert(test::after({0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1}) == vector<int>{0, 0, 1, 1});
}

void test_random_5() {
    assert(test::after({0, 0, 0, 1, 1, 1, 1, 1, 1, 1}) == vector<int>{0, 0, 1, 1});
}

void test_random_6() {
    assert(test::after({0, 0, 0, 0, 1, 1, 1, 1, 1}) == vector<int>{0, 0, 1, 1});
}

void test_random_7() {
    assert(test::after({0, 1, 1, 2, 3, 3, 3, 3}) == vector<int>{0, 1, 1, 2, 3, 3});
}

void test_random_8() {
    assert(test::after({0, 2, 2, 4, 4, 4, 4, 4}) == vector<int>{0, 2, 2, 4, 4});
}

void test_random_9() {
    assert(test::after({0, 1, 2, 2, 2, 2}) == vector<int>{0, 1, 2, 2});
}

void test_random_10() {
    assert(test::after({0, 2, 4}) == vector<int>{0, 2, 4});
}

void test_random_11() {
    assert(test::after({1, 2, 2, 3, 3, 3, 3}) == vector<int>{1, 2, 2, 3, 3});
}

void test_random_12() {
    assert(test::after({0, 1, 1, 1, 2, 3, 3, 3, 3, 3, 4, 4}) == vector<int>{0, 1, 1, 2, 3, 3, 4, 4});
}

void test_random_13() {
    assert(test::after({0, 1, 1, 1, 1}) == vector<int>{0, 1, 1});
}

void test_random_14() {
    assert(test::after({0, 0, 0, 1, 1, 2, 3, 3}) == vector<int>{0, 0, 1, 1, 2, 3, 3});
}

void test_random_15() {
    assert(test::after({0, 0, 0, 1, 1, 1, 1, 2, 2}) == vector<int>{0, 0, 1, 1, 2, 2});
}

void test_random_16() {
    assert(test::after({0, 0, 0, 0, 0, 0, 0, 1, 1, 2, 2, 2}) == vector<int>{0, 0, 1, 1, 2, 2});
}

void test_random_17() {
    assert(test::after({1, 1, 2, 3, 3}) == vector<int>{1, 1, 2, 3, 3});
}

void test_random_18() {
    assert(test::after({0, 0, 2, 3}) == vector<int>{0, 0, 2, 3});
}

void test_random_19() {
    assert(test::after({0, 0, 0, 0, 1}) == vector<int>{0, 0, 1});
}

void test_random_20() {
    assert(test::after({0, 0, 0, 1, 1, 2, 2, 2, 2, 2, 2}) == vector<int>{0, 0, 1, 1, 2, 2});
}

void test_random_21() {
    assert(test::after({1, 1, 1, 1, 2, 2, 2, 2, 2}) == vector<int>{1, 1, 2, 2});
}

void test_random_22() {
    assert(test::after({0, 0, 0, 0, 1, 3, 3, 4, 4, 4}) == vector<int>{0, 0, 1, 3, 3, 4, 4});
}

void test_random_23() {
    assert(test::after({0, 0, 1, 2, 3, 3, 3, 3, 4}) == vector<int>{0, 0, 1, 2, 3, 3, 4});
}

void test_random_24() {
    assert(test::after({0, 1, 1, 2, 2, 2, 2}) == vector<int>{0, 1, 1, 2, 2});
}

void test_random_25() {
    assert(test::after({0, 0, 0, 0, 0, 1, 2, 2, 2}) == vector<int>{0, 0, 1, 2, 2});
}

void test_every_call_starts_fresh() {
    assert(test::after({1}) == vector<int>{1});
    assert(test::after({0, 1, 1, 1, 2, 3, 3, 3, 3, 3, 4, 4}) == vector<int>{0, 1, 1, 2, 3, 3, 4, 4});
    assert(test::after({4, 4, 4, 4, 4}) == vector<int>{4, 4});
    assert(test::after({0, 0, 1, 2, 3, 3, 3, 3, 4}) == vector<int>{0, 0, 1, 2, 3, 3, 4});
    assert(test::after({6, 6}) == vector<int>{6, 6});
    assert(test::after({1}) == vector<int>{1});
    assert(test::after({0, 1, 1, 1, 2, 3, 3, 3, 3, 3, 4, 4}) == vector<int>{0, 1, 1, 2, 3, 3, 4, 4});
}
