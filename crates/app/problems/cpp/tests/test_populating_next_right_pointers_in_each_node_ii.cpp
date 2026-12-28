// Tests for populating_next_right_pointers_in_each_node_ii.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../populating_next_right_pointers_in_each_node_ii.cpp"
#include <cassert>
#include <optional>

// A gap in a tree.
#define null nullopt

namespace preon_test {

// Builds a tree level by level, from left to right. null leaves a gap.
Node* build(const vector<optional<int>>& items) {
    vector<Node*> nodes;
    for (auto item : items) nodes.push_back(item ? new Node(*item) : nullptr);
    size_t child = 1;
    for (auto node : nodes) {
        if (node && child < nodes.size()) node->left = nodes[child++];
        if (node && child < nodes.size()) node->right = nodes[child++];
    }
    return nodes[0];
}

// What you find on every level by following next from its first node.
vector<vector<int>> levels(Node* root) {
    vector<vector<int>> found;
    vector<Node*> row = {root};
    while (!row.empty()) {
        vector<int> line;
        for (Node* node = row[0]; node; node = node->next) {
            line.push_back(node->val);
            assert(line.size() <= row.size() && "next leads to too many nodes");
        }
        found.push_back(line);
        vector<Node*> below;
        for (Node* node : row)
            for (Node* child : {node->left, node->right})
                if (child) below.push_back(child);
        row = below;
    }
    return found;
}

}  // namespace preon_test

void test_example() {
    assert(preon_test::levels(connect(preon_test::build({1, 2, 3, 4, 5, null, 7}))) == vector<vector<int>>{{1}, {2, 3}, {4, 5, 7}});
}

void test_one_node() {
    assert(preon_test::levels(connect(preon_test::build({1}))) == vector<vector<int>>{{1}});
}

void test_gap_in_the_middle() {
    assert(preon_test::levels(connect(preon_test::build({1, 2, 3, 4, null, null, 5}))) == vector<vector<int>>{{1}, {2, 3}, {4, 5}});
}

void test_only_right() {
    assert(preon_test::levels(connect(preon_test::build({1, null, 2, null, 3}))) == vector<vector<int>>{{1}, {2}, {3}});
}

void test_big_gap() {
    assert(preon_test::levels(connect(preon_test::build({1, 2, 3, 4, 5, null, 6, 7, null, null, null, null, 8}))) == vector<vector<int>>{{1}, {2, 3}, {4, 5, 6}, {7, 8}});
}

void test_empty_or_not() {
    assert(connect(nullptr) == nullptr);
    assert(preon_test::levels(connect(preon_test::build({1, 2}))) == vector<vector<int>>{{1}, {2}});
}

void test_far_apart_on_the_last_level() {
    assert(preon_test::levels(connect(preon_test::build({1, 2, 3, 4, 5, 6, 7, 8, null, null, null, null, null, null, 9}))) == vector<vector<int>>{{1}, {2, 3}, {4, 5, 6, 7}, {8, 9}});
}

void test_completely_full() {
    assert(preon_test::levels(connect(preon_test::build({1, 2, 3, 4, 5, 6, 7}))) == vector<vector<int>>{{1}, {2, 3}, {4, 5, 6, 7}});
}

void test_only_left() {
    assert(preon_test::levels(connect(preon_test::build({1, 2, null, 3}))) == vector<vector<int>>{{1}, {2}, {3}});
}

void test_children_of_the_right_one_only() {
    assert(preon_test::levels(connect(preon_test::build({1, 2, 3, null, null, 4, 5}))) == vector<vector<int>>{{1}, {2, 3}, {4, 5}});
}

void test_over_two_gaps() {
    assert(preon_test::levels(connect(preon_test::build({1, 2, 3, 4, 5, 6, 7, 8, null, null, null, null, null, 9}))) == vector<vector<int>>{{1}, {2, 3}, {4, 5, 6, 7}, {8, 9}});
}

void test_equal_values() {
    assert(preon_test::levels(connect(preon_test::build({1, 1, 1, 1, null, null, 1}))) == vector<vector<int>>{{1}, {1, 1}, {1, 1}});
}

void test_random_1() {
    assert(preon_test::levels(connect(preon_test::build({1, 2, 5, 3, 4}))) == vector<vector<int>>{{1}, {2, 5}, {3, 4}});
}

void test_random_2() {
    assert(preon_test::levels(connect(preon_test::build({1, 2, 3, null, 4, null, null, 5, null, 6, null, 7}))) == vector<vector<int>>{{1}, {2, 3}, {4}, {5}, {6}, {7}});
}

void test_random_3() {
    assert(preon_test::levels(connect(preon_test::build({1, 2, null, null, 3}))) == vector<vector<int>>{{1}, {2}, {3}});
}

void test_random_4() {
    assert(preon_test::levels(connect(preon_test::build({1, 2, 3, 4}))) == vector<vector<int>>{{1}, {2, 3}, {4}});
}

void test_random_5() {
    assert(preon_test::levels(connect(preon_test::build({1, 2, 5, 3, null, null, null, null, 4, 6, 7}))) == vector<vector<int>>{{1}, {2, 5}, {3}, {4}, {6, 7}});
}

void test_random_6() {
    assert(preon_test::levels(connect(preon_test::build({1, 2, null, 3, null, 4}))) == vector<vector<int>>{{1}, {2}, {3}, {4}});
}

void test_random_7() {
    assert(preon_test::levels(connect(preon_test::build({1, 2, 3, 4, null, null, null, 5}))) == vector<vector<int>>{{1}, {2, 3}, {4}, {5}});
}

void test_random_8() {
    assert(preon_test::levels(connect(preon_test::build({1, 2, 3, null, null, null, 4, null, 5}))) == vector<vector<int>>{{1}, {2, 3}, {4}, {5}});
}

void test_random_9() {
    assert(preon_test::levels(connect(preon_test::build({1, 2, 3, 4, null, null, 5, null, null, null, 6, 7}))) == vector<vector<int>>{{1}, {2, 3}, {4, 5}, {6}, {7}});
}

void test_random_10() {
    assert(preon_test::levels(connect(preon_test::build({1, 3, 2, 7, 6, 4, null, null, 8, null, 9, null, 5}))) == vector<vector<int>>{{1}, {3, 2}, {7, 6, 4}, {8, 9, 5}});
}

void test_random_11() {
    assert(preon_test::levels(connect(preon_test::build({1, null, 2}))) == vector<vector<int>>{{1}, {2}});
}

void test_random_12() {
    assert(preon_test::levels(connect(preon_test::build({1, 2, 3, 4, 5}))) == vector<vector<int>>{{1}, {2, 3}, {4, 5}});
}

void test_random_13() {
    assert(preon_test::levels(connect(preon_test::build({1, 2, 4, 3, null, null, 7, 5, null, null, null, 6}))) == vector<vector<int>>{{1}, {2, 4}, {3, 7}, {5}, {6}});
}

void test_random_14() {
    assert(preon_test::levels(connect(preon_test::build({1, 2, 3, null, null, 4, null, 5}))) == vector<vector<int>>{{1}, {2, 3}, {4}, {5}});
}

void test_random_15() {
    assert(preon_test::levels(connect(preon_test::build({1, 2}))) == vector<vector<int>>{{1}, {2}});
}

void test_random_16() {
    assert(preon_test::levels(connect(preon_test::build({1, 3, 2, 5, null, 4, null, 6, null, null, null, 7}))) == vector<vector<int>>{{1}, {3, 2}, {5, 4}, {6}, {7}});
}

void test_random_17() {
    assert(preon_test::levels(connect(preon_test::build({1, 2, null, null, 3, null, 4}))) == vector<vector<int>>{{1}, {2}, {3}, {4}});
}

void test_random_18() {
    assert(preon_test::levels(connect(preon_test::build({1, null, 2, 4, 3, 7, 9, 5, null, null, null, null, null, null, 6, 8}))) == vector<vector<int>>{{1}, {2}, {4, 3}, {7, 9, 5}, {6}, {8}});
}

void test_random_19() {
    assert(preon_test::levels(connect(preon_test::build({1, 3, 2}))) == vector<vector<int>>{{1}, {3, 2}});
}

void test_random_20() {
    assert(preon_test::levels(connect(preon_test::build({1, 3, 2, 5, 4, 8, null, null, null, 6, null, null, null, 7}))) == vector<vector<int>>{{1}, {3, 2}, {5, 4, 8}, {6}, {7}});
}

void test_random_21() {
    assert(preon_test::levels(connect(preon_test::build({1, 3, 2, 6, 4, 5, null, null, 7, 8}))) == vector<vector<int>>{{1}, {3, 2}, {6, 4, 5}, {7, 8}});
}

void test_random_22() {
    assert(preon_test::levels(connect(preon_test::build({1, 4, 2, 8, 6, 3, null, null, null, null, 7, null, 5}))) == vector<vector<int>>{{1}, {4, 2}, {8, 6, 3}, {7, 5}});
}

void test_random_23() {
    assert(preon_test::levels(connect(preon_test::build({1, 2, null, 3, null, 7, 4, null, 10, 5, 8, null, null, 6, null, null, null, 9}))) == vector<vector<int>>{{1}, {2}, {3}, {7, 4}, {10, 5, 8}, {6}, {9}});
}

void test_random_24() {
    assert(preon_test::levels(connect(preon_test::build({1, null, 2, 3, 4}))) == vector<vector<int>>{{1}, {2}, {3, 4}});
}

void test_random_25() {
    assert(preon_test::levels(connect(preon_test::build({1, 3, 2, null, null, null, 4, 5, null, null, 6}))) == vector<vector<int>>{{1}, {3, 2}, {4}, {5}, {6}});
}

void test_every_call_starts_fresh() {
    // All in one go. An answer that still remembers something from another call fails here.
    void (*preon_tests[])() = {test_example, test_one_node, test_gap_in_the_middle, test_only_right,
                               test_big_gap, test_empty_or_not, test_far_apart_on_the_last_level,
                               test_completely_full, test_only_left,
                               test_children_of_the_right_one_only, test_over_two_gaps,
                               test_equal_values, test_random_1, test_random_2, test_random_3,
                               test_random_4, test_random_5, test_random_6, test_random_7,
                               test_random_8, test_random_9, test_random_10, test_random_11,
                               test_random_12, test_random_13, test_random_14, test_random_15,
                               test_random_16, test_random_17, test_random_18, test_random_19,
                               test_random_20, test_random_21, test_random_22, test_random_23,
                               test_random_24, test_random_25};
    const int count = sizeof(preon_tests) / sizeof(preon_tests[0]);
    for (int i = 0; i < count; i++) preon_tests[i]();
    for (int i = count; i--;) preon_tests[i]();
}
