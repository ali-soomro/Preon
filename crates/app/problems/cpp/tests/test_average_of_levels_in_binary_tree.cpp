// Tests for average_of_levels_in_binary_tree.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../average_of_levels_in_binary_tree.cpp"
#include <cassert>
#include <optional>

// A gap in a tree.
#define null nullopt

namespace preon_test {

// Builds a tree level by level, from left to right. null leaves a gap.
TreeNode* tree(const vector<optional<int>>& items) {
    vector<TreeNode*> nodes;
    for (auto item : items) nodes.push_back(item ? new TreeNode(*item) : nullptr);
    size_t child = 1;
    for (auto node : nodes) {
        if (node && child < nodes.size()) node->left = nodes[child++];
        if (node && child < nodes.size()) node->right = nodes[child++];
    }
    return nodes.empty() ? nullptr : nodes[0];
}

vector<double> rounded(vector<double> answer) {
    // Tiny differences from rounding are fine.
    for (double& number : answer) number = (long long)(number * 100'000 + (number < 0 ? -0.5 : 0.5)) / 100'000.0;
    return answer;
}

}  // namespace preon_test

void test_example() {
    assert(preon_test::rounded(averages(preon_test::tree({3, 9, 20, null, null, 15, 7}))) == vector<double>{3.0, 14.5, 11.0});
}

void test_lower_level_on_the_left() {
    assert(preon_test::rounded(averages(preon_test::tree({3, 9, 20, 15, 7}))) == vector<double>{3.0, 14.5, 11.0});
}

void test_one_node() {
    assert(preon_test::rounded(averages(preon_test::tree({5}))) == vector<double>{5.0});
}

void test_negative_numbers() {
    assert(preon_test::rounded(averages(preon_test::tree({0, -1, -2}))) == vector<double>{0.0, -1.5});
}

void test_one_per_level() {
    assert(preon_test::rounded(averages(preon_test::tree({1, 2, null, 3}))) == vector<double>{1.0, 2.0, 3.0});
}

void test_three_on_a_level() {
    assert(preon_test::rounded(averages(preon_test::tree({1, 2, 3, 4, 5, null, 9}))) == vector<double>{1.0, 2.5, 6.0});
}

void test_with_a_zero() {
    assert(preon_test::rounded(averages(preon_test::tree({1, 0, 4}))) == vector<double>{1.0, 2.0});
}

void test_four_on_a_level() {
    assert(preon_test::rounded(averages(preon_test::tree({0, 1, 2, 3, 3, 3, 4}))) == vector<double>{0.0, 1.5, 3.25});
}

void test_two_nodes() {
    assert(preon_test::rounded(averages(preon_test::tree({4, 8}))) == vector<double>{4.0, 8.0});
}

void test_adds_up_to_zero() {
    assert(preon_test::rounded(averages(preon_test::tree({1, -5, 5}))) == vector<double>{1.0, 0.0});
}

void test_sum_is_too_big_for_an_int() {
    assert(preon_test::rounded(averages(preon_test::tree({1, 2147483647, 2147483647}))) == vector<double>{1.0, 2147483647.0});
}

void test_between_two_negative_numbers() {
    assert(preon_test::rounded(averages(preon_test::tree({-3, -4, -7}))) == vector<double>{-3.0, -5.5});
}

void test_gap_doesnt_count() {
    assert(preon_test::rounded(averages(preon_test::tree({1, 2, 3, 4, null, null, 6}))) == vector<double>{1.0, 2.5, 5.0});
}

void test_random_1() {
    assert(preon_test::rounded(averages(preon_test::tree({16, 15, null, 3, -1, 15, -7, -6, 13, null, -4}))) == vector<double>{16.0, 15.0, 1.0, 3.75, -4.0});
}

void test_random_2() {
    assert(preon_test::rounded(averages(preon_test::tree({15, 15}))) == vector<double>{15.0, 15.0});
}

void test_random_3() {
    assert(preon_test::rounded(averages(preon_test::tree({8, -1, 20, null, null, -7, 9}))) == vector<double>{8.0, 9.5, 1.0});
}

void test_random_4() {
    assert(preon_test::rounded(averages(preon_test::tree({14, 12}))) == vector<double>{14.0, 12.0});
}

void test_random_5() {
    assert(preon_test::rounded(averages(preon_test::tree({-2, -4, 8, null, null, 1, -9, null, null, null, 0}))) == vector<double>{-2.0, 2.0, -4.0, 0.0});
}

void test_random_6() {
    assert(preon_test::rounded(averages(preon_test::tree({-3, -7, 20, null, null, 0, 6, null, 2}))) == vector<double>{-3.0, 6.5, 3.0, 2.0});
}

void test_random_7() {
    assert(preon_test::rounded(averages(preon_test::tree({15, null, 11, null, 17, null, 19, 12}))) == vector<double>{15.0, 11.0, 17.0, 19.0, 12.0});
}

void test_random_8() {
    assert(preon_test::rounded(averages(preon_test::tree({-7, -4, 10, null, null, null, 3, 19, 9}))) == vector<double>{-7.0, 3.0, 3.0, 14.0});
}

void test_random_9() {
    assert(preon_test::rounded(averages(preon_test::tree({-8, 7, -2, 13, -6, null, 8, null, null, -2, null, null, null, 12, null, 19, 7}))) == vector<double>{-8.0, 2.5, 5.0, -2.0, 12.0, 13.0});
}

void test_random_10() {
    assert(preon_test::rounded(averages(preon_test::tree({-3, 7, null, 3, null, -4}))) == vector<double>{-3.0, 7.0, 3.0, -4.0});
}

void test_random_11() {
    assert(preon_test::rounded(averages(preon_test::tree({8, 19, -9}))) == vector<double>{8.0, 5.0});
}

void test_random_12() {
    assert(preon_test::rounded(averages(preon_test::tree({6, -7, null, null, 8}))) == vector<double>{6.0, -7.0, 8.0});
}

void test_random_13() {
    assert(preon_test::rounded(averages(preon_test::tree({19, 15, 1, 12, null, -3, null, null, null, 14, -1, 16, 6}))) == vector<double>{19.0, 8.0, 4.5, 6.5, 11.0});
}

void test_random_14() {
    assert(preon_test::rounded(averages(preon_test::tree({16, -8, 5, 13, 20, null, null, null, 2, null, null, null, 18, null, 9}))) == vector<double>{16.0, -1.5, 16.5, 2.0, 18.0, 9.0});
}

void test_random_15() {
    assert(preon_test::rounded(averages(preon_test::tree({6, null, 3, null, 18}))) == vector<double>{6.0, 3.0, 18.0});
}

void test_random_16() {
    assert(preon_test::rounded(averages(preon_test::tree({-4, 12, null, 9, null, null, 7, 5, null, null, -2}))) == vector<double>{-4.0, 12.0, 9.0, 7.0, 5.0, -2.0});
}

void test_random_17() {
    assert(preon_test::rounded(averages(preon_test::tree({-7, null, -1, -4}))) == vector<double>{-7.0, -1.0, -4.0});
}

void test_random_18() {
    assert(preon_test::rounded(averages(preon_test::tree({19, 12}))) == vector<double>{19.0, 12.0});
}

void test_random_19() {
    assert(preon_test::rounded(averages(preon_test::tree({7, 11, null, null, 6}))) == vector<double>{7.0, 11.0, 6.0});
}

void test_random_20() {
    assert(preon_test::rounded(averages(preon_test::tree({-5, -4}))) == vector<double>{-5.0, -4.0});
}

void test_random_21() {
    assert(preon_test::rounded(averages(preon_test::tree({-2, 2, -9}))) == vector<double>{-2.0, -3.5});
}

void test_random_22() {
    assert(preon_test::rounded(averages(preon_test::tree({7, -3, 9, -5, null, null, 2}))) == vector<double>{7.0, 3.0, -1.5});
}

void test_random_23() {
    assert(preon_test::rounded(averages(preon_test::tree({13, null, 5, null, 14, 3}))) == vector<double>{13.0, 5.0, 14.0, 3.0});
}

void test_random_24() {
    assert(preon_test::rounded(averages(preon_test::tree({18, 7, -7, null, null, -3, null, -3, 0, null, null, null, -4}))) == vector<double>{18.0, 0.0, -3.0, -1.5, -4.0});
}

void test_random_25() {
    assert(preon_test::rounded(averages(preon_test::tree({-2, -1, null, 2, 17, null, null, null, 0, -3, -2, 12, null, null, 3, null, 3}))) == vector<double>{-2.0, -1.0, 9.5, 0.0, -2.5, 7.5, 3.0});
}

void test_every_call_starts_fresh() {
    // All in one go. An answer that still remembers something from another call fails here.
    void (*preon_tests[])() = {test_example, test_lower_level_on_the_left, test_one_node,
                               test_negative_numbers, test_one_per_level, test_three_on_a_level,
                               test_with_a_zero, test_four_on_a_level, test_two_nodes,
                               test_adds_up_to_zero, test_sum_is_too_big_for_an_int,
                               test_between_two_negative_numbers, test_gap_doesnt_count, test_random_1,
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
