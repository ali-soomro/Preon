// Tests for convert_sorted_array_to_binary_search_tree.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../convert_sorted_array_to_binary_search_tree.cpp"
#include <cassert>

namespace preon_test {

// range(2, 5) is {2, 3, 4}.
vector<int> range(int start, int end, int step = 1) {
    vector<int> items;
    for (int i = start; step > 0 ? i < end : i > end; i += step) items.push_back(i);
    return items;
}

int height(TreeNode* node, vector<int>& found) {
    if (!node) return 0;
    int left = preon_test::height(node->left, found);
    found.push_back(node->val);
    int right = preon_test::height(node->right, found);
    assert(abs(left - right) <= 1 && "the two sides of a node differ too much in height");
    return max(left, right) + 1;
}

void check(const vector<int>& numbers) {
    vector<int> given = numbers, found;
    preon_test::height(build_tree(given), found);
    assert(found == numbers && "going through the tree from left to right doesn't give the numbers");
}

}  // namespace preon_test

void test_example() {
    preon_test::check({-10, -3, 0, 5, 9});
}

void test_two_numbers() {
    preon_test::check({1, 3});
}

void test_one_number() {
    preon_test::check({1});
}

void test_seven_numbers() {
    preon_test::check({1, 2, 3, 4, 5, 6, 7});
}

void test_a_thousand_numbers() {
    preon_test::check(preon_test::range(0, 1000));
}

void test_three_numbers() {
    preon_test::check({1, 2, 3});
}

void test_four_numbers() {
    preon_test::check({1, 2, 3, 4});
}

void test_six_numbers() {
    preon_test::check({-3, -2, -1, 1, 2, 3});
}

void test_eight_numbers() {
    preon_test::check({1, 2, 3, 4, 5, 6, 7, 8});
}

void test_biggest_and_smallest_numbers() {
    preon_test::check({INT_MIN, 0, 2147483647});
}

void test_random_1() {
    preon_test::check({-22, -21, -14, -11, 4, 17, 31, 38});
}

void test_random_2() {
    preon_test::check({-36, -34, -29, -25, -21, -17, 0, 3, 4, 16, 21, 23, 25});
}

void test_random_3() {
    preon_test::check({-40});
}

void test_random_4() {
    preon_test::check({-30, -29, -19, 0, 5, 15, 22, 25, 27, 36});
}

void test_random_5() {
    preon_test::check({-37, -34, -30, -25, -24, -16, -13, -11, -10, 16, 27, 31, 32, 38});
}

void test_random_6() {
    preon_test::check({-37, -35, -24, -7, 8, 10, 15, 17, 18, 25, 28, 33});
}

void test_random_7() {
    preon_test::check({-38, -34, -30, -27, -19, -17, -2, -1, 4, 6, 22, 35, 37, 38});
}

void test_random_8() {
    preon_test::check({-37, -31, -14, 3, 8, 10, 13, 33, 37, 38});
}

void test_random_9() {
    preon_test::check({-26, -21, -18, -3, -1, 6, 9, 11, 17, 18, 25, 30, 38, 40});
}

void test_random_10() {
    preon_test::check({-33});
}

void test_random_11() {
    preon_test::check({10});
}

void test_random_12() {
    preon_test::check({-31, -30, -28, -25, -21, -18, -11, -9, -7, -6, -3, 1});
}

void test_random_13() {
    preon_test::check({-39, -33, -31, -18, -17, -13, 0, 2, 10, 20, 37});
}

void test_random_14() {
    preon_test::check({-20, 1});
}

void test_random_15() {
    preon_test::check({-37, -29, -27, -26, -21, -14, -3, -1, 3, 5, 6, 7, 38, 39});
}

void test_random_16() {
    preon_test::check({-30, -26, -20, -6, 6, 20, 30, 31, 33, 35});
}

void test_random_17() {
    preon_test::check({-38, -32, -31, 18, 37, 38, 39});
}

void test_random_18() {
    preon_test::check({-27, -25, -22, -21, -15, -1, 5, 6, 8, 10, 13, 14, 25, 33, 39});
}

void test_random_19() {
    preon_test::check({-21, -14, -6});
}

void test_random_20() {
    preon_test::check({-37, -34, -30, -29, -12, -9, -6, 10, 15, 26, 30, 31, 33});
}

void test_random_21() {
    preon_test::check({-24, -15, -11, 14, 28, 32, 33});
}

void test_random_22() {
    preon_test::check({-39, -13, -11, 7, 9, 10, 16, 36});
}

void test_random_23() {
    preon_test::check({-19, 13, 22});
}

void test_random_24() {
    preon_test::check({-35, -25, -12, -10, 1, 14, 19, 23, 35, 36, 38});
}

void test_random_25() {
    preon_test::check({-39, -38, -36, -33, -21, -20, -14, 2, 3, 10, 14, 15, 22, 24, 31});
}

void test_every_call_starts_fresh() {
    // All in one go. An answer that still remembers something from another call fails here.
    void (*preon_tests[])() = {test_example, test_two_numbers, test_one_number, test_seven_numbers,
                               test_three_numbers, test_four_numbers, test_six_numbers,
                               test_eight_numbers, test_biggest_and_smallest_numbers, test_random_1,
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
