// Tests for clone_graph.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../clone_graph.cpp"
#include <cassert>

namespace preon_test {

void check_copy(const vector<vector<int>>& links) {
    // links[0] lists the positions of the first node's neighbours, and so on.
    vector<Node*> nodes;
    for (int i = 0; i < links.size(); i++) nodes.push_back(new Node(i + 1));
    for (int i = 0; i < links.size(); i++)
        for (int other : links[i]) nodes[i]->neighbors.push_back(nodes[other]);
    Node* copy = clone(nodes[0]);
    assert(copy != nullptr && "clone didn't return anything");
    assert(copy->val == 1);
    unordered_map<int, Node*> seen = {{1, copy}};
    vector<Node*> waiting = {copy};
    for (int i = 0; i < waiting.size(); i++) {
        Node* node = waiting[i];
        assert(count(nodes.begin(), nodes.end(), node) == 0 && "a node is an original, not a copy");
        for (Node* other : node->neighbors) {
            assert(other != nullptr);
            assert((!seen.count(other->val) || seen[other->val] == other) && "a node was copied twice");
            if (!seen.count(other->val)) {
                seen[other->val] = other;
                waiting.push_back(other);
            }
        }
    }
    vector<vector<int>> found, original;
    for (int i = 0; i < links.size(); i++) {
        assert(seen.count(i + 1) && "a node is missing from the copy");
        found.push_back({});
        for (Node* other : seen[i + 1]->neighbors) found.back().push_back(other->val - 1);
        original.push_back({});
        for (Node* other : nodes[i]->neighbors) original.back().push_back(other->val - 1);
        sort(found.back().begin(), found.back().end());
    }
    assert(found == links);
    assert(original == links);
    waiting = {clone(nodes[0])};
    for (int i = 0; i < waiting.size(); i++) {
        Node* node = waiting[i];
        assert((!seen.count(node->val) || seen[node->val] != node) && "a second copy of the same graph has nodes of the first one");
        for (Node* other : node->neighbors)
            if (std::count(waiting.begin(), waiting.end(), other) == 0) waiting.push_back(other);
    }
}

}  // namespace preon_test

void test_example() {
    preon_test::check_copy({{1, 3}, {0, 2}, {1, 3}, {0, 2}});
}

void test_one_node() {
    preon_test::check_copy({{}});
}

void test_two_nodes() {
    preon_test::check_copy({{1}, {0}});
}

void test_everyone_connected() {
    preon_test::check_copy({{1, 2, 3}, {0, 2, 3}, {0, 1, 3}, {0, 1, 2}});
}

void test_in_a_row() {
    preon_test::check_copy({{1}, {0, 2}, {1, 3}, {2}});
}

void test_empty_or_not() {
    preon_test::check_copy({{}});
    assert(clone(nullptr) == nullptr);
}

void test_random_1() {
    preon_test::check_copy({{1, 3}, {0, 2}, {1, 5}, {0, 4, 5}, {3}, {2, 3}});
}

void test_random_2() {
    preon_test::check_copy({{1, 3}, {0, 2}, {1}, {0}});
}

void test_random_3() {
    preon_test::check_copy({{1, 2, 3}, {0, 3}, {0}, {0, 1}});
}

void test_random_4() {
    preon_test::check_copy({{1, 2}, {0}, {0}});
}

void test_random_5() {
    preon_test::check_copy({{1, 2}, {0, 2}, {0, 1}});
}

void test_random_6() {
    preon_test::check_copy({{1, 3, 5}, {0, 2}, {1, 4}, {0}, {2}, {0}});
}

void test_random_7() {
    preon_test::check_copy({{1, 2, 3}, {0, 3, 4}, {0}, {0, 1}, {1}});
}

void test_random_8() {
    preon_test::check_copy({{1}, {0, 2, 3, 4, 5}, {1}, {1}, {1}, {1}});
}

void test_random_9() {
    preon_test::check_copy({{1, 2}, {0}, {0, 3}, {2}});
}

void test_random_10() {
    preon_test::check_copy({{1, 2, 3}, {0}, {0}, {0}});
}

void test_random_11() {
    preon_test::check_copy({{1, 2, 3}, {0, 3}, {0, 3}, {0, 1, 2}});
}

void test_random_12() {
    preon_test::check_copy({{1, 2}, {0, 3}, {0, 4}, {1}, {2}});
}

void test_random_13() {
    preon_test::check_copy({{1, 3, 4}, {0, 2}, {1, 5}, {0, 4}, {0, 3}, {2}});
}

void test_random_14() {
    preon_test::check_copy({{1, 4}, {0, 2, 3}, {1, 4}, {1}, {0, 2}});
}

void test_random_15() {
    preon_test::check_copy({{1, 2, 3, 4}, {0}, {0, 5}, {0}, {0, 5}, {2, 4}});
}

void test_every_call_starts_fresh() {
    // All in one go. An answer that still remembers something from another call fails here.
    void (*preon_tests[])() = {test_example, test_one_node, test_two_nodes, test_everyone_connected,
                               test_in_a_row, test_empty_or_not, test_random_1, test_random_2,
                               test_random_3, test_random_4, test_random_5, test_random_6,
                               test_random_7, test_random_8, test_random_9, test_random_10,
                               test_random_11, test_random_12, test_random_13, test_random_14,
                               test_random_15};
    const int count = sizeof(preon_tests) / sizeof(preon_tests[0]);
    for (int i = 0; i < count; i++) preon_tests[i]();
    for (int i = count; i--;) preon_tests[i]();
}
