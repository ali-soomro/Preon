// Tests for three_sum.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../three_sum.cpp"
#include <cassert>

namespace preon_test {

// range(2, 5) is {2, 3, 4}.
vector<int> range(int start, int end, int step = 1) {
    vector<int> items;
    for (int i = start; step > 0 ? i < end : i > end; i += step) items.push_back(i);
    return items;
}

template <class T> T joined(T first, const T& second) {
    first.insert(first.end(), second.begin(), second.end());
    return first;
}

// Puts them in order, so that any order of yours is fine.
template <class T> T groups(T answer) {
    for (auto& group : answer) sort(group.begin(), group.end());
    sort(answer.begin(), answer.end());
    return answer;
}

}  // namespace preon_test

void test_example() {
    vector<int> numbers = {-1, 0, 1, 2, -1, -4};
    assert(preon_test::groups(three_sum(numbers)) == vector<vector<int>>{{-1, -1, 2}, {-1, 0, 1}});
}

void test_none() {
    vector<int> numbers = {0, 1, 1};
    assert(preon_test::groups(three_sum(numbers)) == vector<vector<int>>{});
}

void test_zeros() {
    vector<int> numbers = {0, 0, 0, 0};
    assert(preon_test::groups(three_sum(numbers)) == vector<vector<int>>{{0, 0, 0}});
}

void test_no_repeats() {
    vector<int> numbers = {-2, 0, 0, 2, 2};
    assert(preon_test::groups(three_sum(numbers)) == vector<vector<int>>{{-2, 0, 2}});
}

void test_several() {
    vector<int> numbers = {-4, -2, -2, 0, 2, 2, 4};
    assert(preon_test::groups(three_sum(numbers)) == vector<vector<int>>{{-4, 0, 4}, {-4, 2, 2}, {-2, -2, 4}, {-2, 0, 2}});
}

void test_long_list() {
    vector<int> numbers = preon_test::joined(preon_test::range(1, 6'000), {-3});
    assert(preon_test::groups(three_sum(numbers)) == vector<vector<int>>{{-3, 1, 2}});
}

void test_many_repeats() {
    vector<int> numbers = {-2, 0, 0, 0, 2, 2, 2};
    assert(preon_test::groups(three_sum(numbers)) == vector<vector<int>>{{-2, 0, 2}, {0, 0, 0}});
}

void test_only_positive() {
    vector<int> numbers = {1, 2, 3};
    assert(preon_test::groups(three_sum(numbers)) == vector<vector<int>>{});
}

void test_only_negative() {
    vector<int> numbers = {-1, -2, -3};
    assert(preon_test::groups(three_sum(numbers)) == vector<vector<int>>{});
}

void test_exactly_three() {
    vector<int> numbers = {3, -1, -2};
    assert(preon_test::groups(three_sum(numbers)) == vector<vector<int>>{{-2, -1, 3}});
}

void test_two_groups_share_a_number() {
    vector<int> numbers = {-3, 1, 2, 0, 3};
    assert(preon_test::groups(three_sum(numbers)) == vector<vector<int>>{{-3, 0, 3}, {-3, 1, 2}});
}

void test_random_1() {
    vector<int> numbers = {-3, -2, -2, 2, -1, 1, -2, -5, -4};
    assert(preon_test::groups(three_sum(numbers)) == vector<vector<int>>{{-3, 1, 2}});
}

void test_random_2() {
    vector<int> numbers = {2, -4, -6, 0, -3, 4, -2, -6, -3};
    assert(preon_test::groups(three_sum(numbers)) == vector<vector<int>>{{-6, 2, 4}, {-4, 0, 4}, {-2, 0, 2}});
}

void test_random_3() {
    vector<int> numbers = {4, 6, -4, 6, -2};
    assert(preon_test::groups(three_sum(numbers)) == vector<vector<int>>{{-4, -2, 6}});
}

void test_random_4() {
    vector<int> numbers = {-6, -5, 4, -4, 0, 5, -4, -3, 1};
    assert(preon_test::groups(three_sum(numbers)) == vector<vector<int>>{{-6, 1, 5}, {-5, 0, 5}, {-5, 1, 4}, {-4, 0, 4}});
}

void test_random_5() {
    vector<int> numbers = {4, 4, 6, 6, 2, -1, -3, 5, -5};
    assert(preon_test::groups(three_sum(numbers)) == vector<vector<int>>{{-5, -1, 6}, {-3, -1, 4}});
}

void test_random_6() {
    vector<int> numbers = {-5, 5, -6, -1, -4, -4, -4, 2};
    assert(preon_test::groups(three_sum(numbers)) == vector<vector<int>>{{-4, -1, 5}});
}

void test_random_7() {
    vector<int> numbers = {3, 5, 3, -1, -2};
    assert(preon_test::groups(three_sum(numbers)) == vector<vector<int>>{{-2, -1, 3}});
}

void test_random_8() {
    vector<int> numbers = {-1, 3, 3, -3, 6, 4, 4};
    assert(preon_test::groups(three_sum(numbers)) == vector<vector<int>>{{-3, -1, 4}});
}

void test_random_9() {
    vector<int> numbers = {-3, -5, -4, -3, -3, 3, 6};
    assert(preon_test::groups(three_sum(numbers)) == vector<vector<int>>{{-3, -3, 6}});
}

void test_random_10() {
    vector<int> numbers = {4, -4, 1, -4, 2, -4, -3};
    assert(preon_test::groups(three_sum(numbers)) == vector<vector<int>>{{-3, 1, 2}});
}

void test_random_11() {
    vector<int> numbers = {1, -2, 2, 6, 2, -4};
    assert(preon_test::groups(three_sum(numbers)) == vector<vector<int>>{{-4, -2, 6}, {-4, 2, 2}});
}

void test_random_12() {
    vector<int> numbers = {-6, -5, -2, -6, -2, 6, 4, 1, 3};
    assert(preon_test::groups(three_sum(numbers)) == vector<vector<int>>{{-5, 1, 4}, {-2, -2, 4}});
}

void test_random_13() {
    vector<int> numbers = {-4, 0, 5, 1, 2, 4, -4};
    assert(preon_test::groups(three_sum(numbers)) == vector<vector<int>>{{-4, 0, 4}});
}

void test_random_14() {
    vector<int> numbers = {5, 1, 4, -1, -6, 1, -3, 6, 0};
    assert(preon_test::groups(three_sum(numbers)) == vector<vector<int>>{{-6, 0, 6}, {-6, 1, 5}, {-3, -1, 4}, {-1, 0, 1}});
}

void test_random_15() {
    vector<int> numbers = {-5, -6, 3, 5, -5};
    assert(preon_test::groups(three_sum(numbers)) == vector<vector<int>>{});
}

void test_random_16() {
    vector<int> numbers = {6, -2, 3, 5, 3, 0, -5};
    assert(preon_test::groups(three_sum(numbers)) == vector<vector<int>>{{-5, 0, 5}});
}

void test_random_17() {
    vector<int> numbers = {-5, -4, 2, -1};
    assert(preon_test::groups(three_sum(numbers)) == vector<vector<int>>{});
}

void test_random_18() {
    vector<int> numbers = {-6, 2, 3, -2, 4, -5};
    assert(preon_test::groups(three_sum(numbers)) == vector<vector<int>>{{-6, 2, 4}, {-5, 2, 3}});
}

void test_random_19() {
    vector<int> numbers = {0, -4, 2, -6};
    assert(preon_test::groups(three_sum(numbers)) == vector<vector<int>>{});
}

void test_random_20() {
    vector<int> numbers = {-3, -5, 3, -5};
    assert(preon_test::groups(three_sum(numbers)) == vector<vector<int>>{});
}

void test_random_21() {
    vector<int> numbers = {-5, 1, -5, 4, 3, -1};
    assert(preon_test::groups(three_sum(numbers)) == vector<vector<int>>{{-5, 1, 4}});
}

void test_random_22() {
    vector<int> numbers = {3, -4, -4, 1, -5, -2, 5, 5};
    assert(preon_test::groups(three_sum(numbers)) == vector<vector<int>>{{-4, 1, 3}});
}

void test_random_23() {
    vector<int> numbers = {6, 3, 2, -3, 3, 3, 0, 3};
    assert(preon_test::groups(three_sum(numbers)) == vector<vector<int>>{{-3, 0, 3}});
}

void test_random_24() {
    vector<int> numbers = {-3, -6, -5, 3, -5, -4, 6, -3};
    assert(preon_test::groups(three_sum(numbers)) == vector<vector<int>>{{-3, -3, 6}});
}

void test_random_25() {
    vector<int> numbers = {6, 2, 5, -5};
    assert(preon_test::groups(three_sum(numbers)) == vector<vector<int>>{});
}

void test_every_call_starts_fresh() {
    // All in one go. An answer that still remembers something from another call fails here.
    void (*preon_tests[])() = {test_example, test_none, test_zeros, test_no_repeats, test_several,
                               test_many_repeats, test_only_positive, test_only_negative,
                               test_exactly_three, test_two_groups_share_a_number, test_random_1,
                               test_random_2, test_random_3, test_random_4, test_random_5,
                               test_random_6, test_random_7, test_random_8, test_random_9,
                               test_random_10, test_random_11, test_random_12, test_random_13,
                               test_random_14, test_random_15, test_random_16, test_random_17,
                               test_random_18, test_random_19, test_random_20, test_random_21,
                               test_random_22, test_random_23, test_random_24, test_random_25};
    const int count = sizeof(preon_tests) / sizeof(preon_tests[0]);
    for (int i = 0; i < count; i++) preon_tests[i]();
    for (int i = count; i--;) preon_tests[i]();
}
