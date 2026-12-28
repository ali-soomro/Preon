// Tests for serialize_and_deserialize_binary_tree.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../serialize_and_deserialize_binary_tree.cpp"
#include <cassert>
#include <optional>
#include <cstdio>

// A gap in a tree.
#define null nullopt

namespace preon_test {

// range(2, 5) is {2, 3, 4}.
vector<int> range(int start, int end, int step = 1) {
    vector<int> items;
    for (int i = start; step > 0 ? i < end : i > end; i += step) items.push_back(i);
    return items;
}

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

// The opposite of tree(...).
vector<optional<int>> level_order(TreeNode* root) {
    vector<optional<int>> found;
    vector<TreeNode*> waiting = {root};
    for (size_t i = 0; i < waiting.size(); i++) {
        TreeNode* node = waiting[i];
        found.push_back(node ? optional(node->val) : nullopt);
        if (node) waiting.insert(waiting.end(), {node->left, node->right});
        assert(waiting.size() < 1'000'000 && "the tree goes round in a loop");
    }
    while (!found.empty() && !found.back()) found.pop_back();
    return found;
}

void round_trip(const vector<optional<int>>& items) {
    string text = serialize(preon_test::tree(items)), other = serialize(preon_test::tree({3, null, 5}));
    assert(preon_test::level_order(deserialize(text)) == items);
    assert((preon_test::level_order(deserialize(other)) == vector<optional<int>>{3, null, 5}));
    // The same text again gives the same tree.
    assert(preon_test::level_order(deserialize(text)) == items);
}

// Not from a header, because an answer can have a variable with a name that's in there. And not
// with int, because an answer can change what that means.
extern "C" signed fork(), waitpid(signed, signed*, signed);

// The text comes from another program, so nothing else that you keep is there.
string serialized_elsewhere(const vector<optional<int>>& items) {
    FILE* file = tmpfile();
    int child = fork();
    if (child == 0) {
        string text = serialize(preon_test::tree(items));
        fwrite(text.data(), 1, text.size(), file);
        fflush(file);
        _Exit(0);
    }
    waitpid(child, nullptr, 0);
    rewind(file);
    string text;
    for (int letter; (letter = fgetc(file)) != EOF;) text += char(letter);
    fclose(file);
    return text;
}

}  // namespace preon_test

void test_example() {
    preon_test::round_trip({1, 2, 3, null, null, 4, 5});
}

void test_empty() {
    preon_test::round_trip({});
}

void test_one_node() {
    preon_test::round_trip({7});
}

void test_negative_and_long() {
    preon_test::round_trip({-10, 200, -3000});
}

void test_one_side() {
    preon_test::round_trip({1, 2, null, 3, null, 4});
}

void test_equal_values() {
    preon_test::round_trip({1, 1, 1, null, 1});
}

void test_zero_and_minus_one() {
    preon_test::round_trip({0, -1, 0});
}

void test_text_is_enough() {
    string text = preon_test::serialized_elsewhere({123'456, -234'567, null, 345'678});
    assert((preon_test::level_order(deserialize(text)) == vector<optional<int>>{123'456, -234'567, null, 345'678}));
}

void test_biggest_and_smallest_numbers() {
    preon_test::round_trip({0, 2147483647, INT_MIN});
}

void test_only_right() {
    preon_test::round_trip({1, null, 2, null, 3, null, 4});
}

void test_zigzag() {
    preon_test::round_trip({1, 2, null, null, 3, 4, null, null, 5});
}

void test_gap_in_the_middle() {
    preon_test::round_trip({1, 2, 3, 4, null, null, 5});
}

void test_digits_that_could_run_together() {
    preon_test::round_trip({1, 11, 111, 1111, 11, 1});
}

void test_many_nodes() {
    vector<int> items = preon_test::range(0, 1'000);
    preon_test::round_trip(vector<optional<int>>(items.begin(), items.end()));
}

void test_random_1() {
    preon_test::round_trip({0, 106, 24, 85, null, null, -92, null, -51, 119, -69, null, null, -46});
}

void test_random_2() {
    preon_test::round_trip({-25, -81, -108, null, -55, null, -116, -94, null, null, null, null, 23});
}

void test_random_3() {
    preon_test::round_trip({-29, -96, null, 21, 41, 46, 0, null, 115, null, null, null, -5});
}

void test_random_4() {
    preon_test::round_trip({-109, 105, 24, -91, 15});
}

void test_random_5() {
    preon_test::round_trip({117, 44, 110, 3, 118, 53, null, null, -82, 11, 7, null, null, null, null, null, 41});
}

void test_random_6() {
    preon_test::round_trip({118, null, -14, 41, 102, 81, null, null, null, null, -23});
}

void test_random_7() {
    preon_test::round_trip({-41, 41, null, 49});
}

void test_random_8() {
    preon_test::round_trip({52, -80, 32, null, 15, 49, 22, null, null, null, 35, -65, -45, null, -19});
}

void test_random_9() {
    preon_test::round_trip({-118, 3, -52, 57, null, -45, -82, null, null, null, null, -3, -23});
}

void test_random_10() {
    preon_test::round_trip({71, 105, -40, 62});
}

void test_random_11() {
    preon_test::round_trip({-101, -7, 8});
}

void test_random_12() {
    preon_test::round_trip({-37, 7});
}

void test_random_13() {
    preon_test::round_trip({12, null, 72, null, 42});
}

void test_random_14() {
    preon_test::round_trip({-85, -11, -118, null, -6, -102, -90, null, 43, null, 118, 34});
}

void test_random_15() {
    preon_test::round_trip({-103, 76, -34, 63, null, null, 53});
}

void test_random_16() {
    preon_test::round_trip({38, -96, null, -67, null, null, 79, -91});
}

void test_random_17() {
    preon_test::round_trip({26, 92, -42, 75, -119, 85, null, 31, -13, null, 39});
}

void test_random_18() {
    preon_test::round_trip({-107, 88, null, -29});
}

void test_random_19() {
    preon_test::round_trip({-85, 53, null, 84, null, null, -100});
}

void test_random_20() {
    preon_test::round_trip({-61, 113});
}

void test_random_21() {
    preon_test::round_trip({-37, 45, 49, null, null, -31, 87, null, -29, 53, -92, null, null, null, -73, 64});
}

void test_random_22() {
    preon_test::round_trip({-1, null, -65, null, -14, 31, null, 37});
}

void test_random_23() {
    preon_test::round_trip({-91, 4, 0, null, -56, 5, null, null, 10, null, null, -29});
}

void test_random_24() {
    preon_test::round_trip({107, 89, -72, null, -11, null, null, -95, null, 70});
}

void test_random_25() {
    preon_test::round_trip({12, -112, -51, -94, -90, -82, null, null, null, -84, 29, null, null, null, null, 93, null, null, -118});
}

void test_every_call_starts_fresh() {
    // All in one go. An answer that still remembers something from another call fails here.
    void (*preon_tests[])() = {test_example, test_empty, test_one_node, test_negative_and_long,
                               test_one_side, test_equal_values, test_zero_and_minus_one,
                               test_biggest_and_smallest_numbers, test_only_right, test_zigzag,
                               test_gap_in_the_middle, test_digits_that_could_run_together,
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
