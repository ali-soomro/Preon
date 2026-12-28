// Tests for find_k_pairs_with_smallest_sums.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../find_k_pairs_with_smallest_sums.cpp"
#include <cassert>

namespace preon_test {

// range(2, 5) is {2, 3, 4}.
vector<int> range(int start, int end, int step = 1) {
    vector<int> items;
    for (int i = start; step > 0 ? i < end : i > end; i += step) items.push_back(i);
    return items;
}

void check(const vector<int>& first, const vector<int>& second, int k, const vector<int>& sums) {
    vector<int> one = first, two = second, found;
    auto pairs = smallest_pairs(one, two, k);
    for (auto& pair : pairs) {
        assert(pair.size() == 2);
        int a = pair[0], b = pair[1];
        assert(count(pairs.begin(), pairs.end(), pair) <= count(first.begin(), first.end(), a) * count(second.begin(), second.end(), b) && "a pair is there too often");
        found.push_back(a + b);
    }
    sort(found.begin(), found.end());
    assert(found == sums);
}

}  // namespace preon_test

void test_example() {
    preon_test::check({1, 7, 11}, {2, 4, 6}, 3, {3, 5, 7});
}

void test_equal_numbers() {
    preon_test::check({1, 1, 2}, {1, 2, 3}, 2, {2, 2});
}

void test_fewer_than_k() {
    preon_test::check({1, 2}, {3}, 3, {4, 5});
}

void test_only_one() {
    preon_test::check({5}, {6}, 1, {11});
}

void test_negative_numbers() {
    preon_test::check({-5, 0}, {1, 2}, 3, {-4, -3, 1});
}

void test_from_both_lists() {
    preon_test::check({1, 2, 3}, {1, 2, 3}, 6, {2, 3, 3, 4, 4, 4});
}

void test_long_lists() {
    preon_test::check(preon_test::range(0, 1500), preon_test::range(0, 1500), 6, {0, 1, 1, 2, 2, 2});
}

void test_all_equal() {
    preon_test::check({1, 1}, {1, 1}, 4, {2, 2, 2, 2});
}

void test_one_long_list() {
    preon_test::check({1}, {1, 2, 3, 4}, 3, {2, 3, 4});
}

void test_the_other_long_list() {
    preon_test::check({1, 2, 3, 4}, {1}, 3, {2, 3, 4});
}

void test_exactly_all() {
    preon_test::check({1, 2}, {10, 20}, 4, {11, 12, 21, 22});
}

void test_second_list_changes_slowly() {
    preon_test::check({1, 100}, {1, 2, 3}, 4, {2, 3, 4, 101});
}

void test_first_list_changes_slowly() {
    preon_test::check({1, 2, 3}, {1, 100}, 4, {2, 3, 4, 101});
}

void test_only_negative_numbers() {
    preon_test::check({-3, -2}, {-5, -1}, 2, {-8, -7});
}

void test_random_1() {
    preon_test::check({-6, -6, -5, 4, 12}, {-2, 4, 5, 7}, 1, {-8});
}

void test_random_2() {
    preon_test::check({1}, {-2, -1, 0, 3, 9}, 3, {-1, 0, 1});
}

void test_random_3() {
    preon_test::check({-1, 1, 8, 12}, {1}, 6, {0, 2, 9, 13});
}

void test_random_4() {
    preon_test::check({-8, -6, 6, 10, 11}, {7}, 7, {-1, 1, 13, 17, 18});
}

void test_random_5() {
    preon_test::check({1}, {-5, -2, 7}, 5, {-4, -1, 8});
}

void test_random_6() {
    preon_test::check({1, 1, 2, 3, 5}, {0, 2}, 1, {1});
}

void test_random_7() {
    preon_test::check({-9, -5, 10}, {-8, -5}, 4, {-17, -14, -13, -10});
}

void test_random_8() {
    preon_test::check({-5, 9, 9}, {-2, -2, 0, 1, 5}, 1, {-7});
}

void test_random_9() {
    preon_test::check({-9, 1}, {-1, 4, 7, 9}, 1, {-10});
}

void test_random_10() {
    preon_test::check({1, 9}, {-4, -3, 0, 4, 8}, 2, {-3, -2});
}

void test_random_11() {
    preon_test::check({-7, -1, 4, 5}, {-9, -2, 2, 2, 12}, 6, {-16, -10, -9, -5, -5, -5});
}

void test_random_12() {
    preon_test::check({2, 12}, {-1}, 1, {1});
}

void test_random_13() {
    preon_test::check({2, 10}, {-3, 3, 6}, 5, {-1, 5, 7, 8, 13});
}

void test_random_14() {
    preon_test::check({10, 12}, {-6, 2, 2, 8, 10}, 5, {4, 6, 12, 12, 14});
}

void test_random_15() {
    preon_test::check({-8, -4, -1, 1, 1}, {-2, 1}, 2, {-10, -7});
}

void test_random_16() {
    preon_test::check({-4, 1, 2, 9, 9}, {-7, -6, 0, 1, 9}, 6, {-11, -10, -6, -5, -5, -4});
}

void test_random_17() {
    preon_test::check({-8, -3, 1, 8}, {-1, 2}, 1, {-9});
}

void test_random_18() {
    preon_test::check({-9, -4}, {-9, 0, 6, 11}, 1, {-18});
}

void test_random_19() {
    preon_test::check({-4, 8}, {8}, 2, {4, 16});
}

void test_random_20() {
    preon_test::check({-1, 0, 1, 5}, {-8, -3}, 2, {-9, -8});
}

void test_random_21() {
    preon_test::check({-9, 9, 10}, {11}, 1, {2});
}

void test_random_22() {
    preon_test::check({1}, {-9, -7, -6, -1, 1}, 7, {-8, -6, -5, 0, 2});
}

void test_random_23() {
    preon_test::check({2, 2}, {-4, 4, 11}, 2, {-2, -2});
}

void test_random_24() {
    preon_test::check({-6, 0, 4, 8}, {-9, 3}, 6, {-15, -9, -5, -3, -1, 3});
}

void test_random_25() {
    preon_test::check({5, 7, 8}, {-8, 11}, 3, {-3, -1, 0});
}

void test_every_call_starts_fresh() {
    // All in one go. An answer that still remembers something from another call fails here.
    void (*preon_tests[])() = {test_example, test_equal_numbers, test_fewer_than_k, test_only_one,
                               test_negative_numbers, test_from_both_lists, test_long_lists,
                               test_all_equal, test_one_long_list, test_the_other_long_list,
                               test_exactly_all, test_second_list_changes_slowly,
                               test_first_list_changes_slowly, test_only_negative_numbers,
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
