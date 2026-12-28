// Tests for copy_list_with_random_pointer.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../copy_list_with_random_pointer.cpp"
#include <cassert>
#include <optional>

// A gap in a tree.
#define null nullopt

namespace preon_test {

void check_copy(const vector<int>& items, const vector<optional<int>>& links) {
    // links has the position that each node's random leads to.
    vector<Node*> nodes, copies;
    for (int item : items) nodes.push_back(new Node(item));
    auto after = [&](int i) { return i + 1 < nodes.size() ? nodes[i + 1] : nullptr; };
    auto linked_to = [&](int i, const vector<Node*>& list) { return links[i] ? list[*links[i]] : nullptr; };
    for (int i = 0; i < nodes.size(); i++) {
        nodes[i]->next = after(i);
        nodes[i]->random = linked_to(i, nodes);
    }
    for (Node* copy = copy_list(nodes[0]); copy; copy = copy->next) {
        assert(count(nodes.begin(), nodes.end(), copy) == 0 && "part of the answer is an original node, not a copy");
        copies.push_back(copy);
        assert(copies.size() <= nodes.size() && "the copy is too long");
    }
    assert(copies.size() == nodes.size());
    for (int i = 0; i < nodes.size(); i++) {
        assert(copies[i]->val == items[i]);
        assert(copies[i]->random == linked_to(i, copies) && "random is wrong in the copy");
        assert(nodes[i]->val == items[i] && nodes[i]->next == after(i) && nodes[i]->random == linked_to(i, nodes) && "the original was changed");
    }
    Node* again = copy_list(nodes[0]);
    for (int i = 0; i < nodes.size(); i++, again = again->next)
        for (Node* node : copies)
            assert(again != node && again->random != node && "a second copy of the same list has nodes of the first one");
}

}  // namespace preon_test

void test_example() {
    preon_test::check_copy({7, 13, 11, 10, 1}, {null, 0, 4, 2, 0});
}

void test_to_itself() {
    preon_test::check_copy({1}, {0});
}

void test_both_to_the_same() {
    preon_test::check_copy({1, 2}, {1, 1});
}

void test_equal_values() {
    preon_test::check_copy({3, 3, 3}, {null, 0, null});
}

void test_no_links() {
    preon_test::check_copy({1, 2, 3}, {null, null, null});
}

void test_forwards() {
    preon_test::check_copy({1, 2, 3, 4}, {3, 2, 1, null});
}

void test_to_the_second_of_equals() {
    preon_test::check_copy({3, 3}, {1, null});
}

void test_one_node_without_a_link() {
    preon_test::check_copy({4}, {null});
}

void test_everyone_to_the_first() {
    preon_test::check_copy({1, 2, 3, 4}, {0, 0, 0, 0});
}

void test_everyone_to_the_last() {
    preon_test::check_copy({1, 2, 3, 4}, {3, 3, 3, 3});
}

void test_everyone_to_itself() {
    preon_test::check_copy({1, 2, 3}, {0, 1, 2});
}

void test_equal_values_crosswise() {
    preon_test::check_copy({5, 5, 5, 5}, {2, 3, 0, 1});
}

void test_random_1() {
    preon_test::check_copy({9, 1, 3, 6, 3, 5}, {null, 1, 0, 1, 0, 4});
}

void test_random_2() {
    preon_test::check_copy({9, 2, 3, 6, 2, 2}, {0, 1, null, 2, 0, 2});
}

void test_random_3() {
    preon_test::check_copy({9, 4, 2, 7, 2, 5, 7}, {3, 2, 1, 2, 4, 2, 2});
}

void test_random_4() {
    preon_test::check_copy({6, 8, 3, 8, 8}, {null, 0, 4, 4, 0});
}

void test_random_5() {
    preon_test::check_copy({9, 7, 1, 8, 9}, {3, 1, 3, 0, 4});
}

void test_random_6() {
    preon_test::check_copy({5, 4, 5, 4}, {null, null, 0, 3});
}

void test_random_7() {
    preon_test::check_copy({7, 1, 9, 2, 1, 6, 2}, {2, 1, 3, 0, 6, 3, null});
}

void test_random_8() {
    preon_test::check_copy({6, 2, 9}, {0, 2, 2});
}

void test_random_9() {
    preon_test::check_copy({3, 2, 4, 5, 5, 9, 2}, {5, 0, 3, 4, null, 4, 2});
}

void test_random_10() {
    preon_test::check_copy({2, 3, 5, 3, 1, 3}, {1, null, 0, 5, 3, 2});
}

void test_random_11() {
    preon_test::check_copy({6, 5, 9, 7, 9}, {3, 1, 4, 1, 4});
}

void test_random_12() {
    preon_test::check_copy({5, 7, 9, 1}, {null, 0, 2, 1});
}

void test_random_13() {
    preon_test::check_copy({1, 8, 2, 2}, {2, 0, null, 2});
}

void test_random_14() {
    preon_test::check_copy({8}, {0});
}

void test_random_15() {
    preon_test::check_copy({2, 3, 1, 8, 4, 8}, {1, 3, 1, 5, 3, 3});
}

void test_random_16() {
    preon_test::check_copy({8, 5, 3, 7, 3, 9}, {2, 3, null, 4, null, 0});
}

void test_random_17() {
    preon_test::check_copy({9, 7, 8, 5, 4, 4, 9}, {2, 3, 6, 2, 5, 5, 4});
}

void test_random_18() {
    preon_test::check_copy({1, 6}, {1, null});
}

void test_random_19() {
    preon_test::check_copy({6, 6, 2}, {1, 1, 0});
}

void test_random_20() {
    preon_test::check_copy({2, 4, 1, 7, 5}, {null, null, 0, 1, 2});
}

void test_random_21() {
    preon_test::check_copy({4, 9, 6}, {0, 1, 2});
}

void test_random_22() {
    preon_test::check_copy({2, 3, 1, 8, 5, 5, 3}, {2, 0, 1, 2, 3, null, 6});
}

void test_random_23() {
    preon_test::check_copy({7, 4, 3, 7, 6, 2, 1}, {null, 5, 6, 1, 1, 2, 6});
}

void test_random_24() {
    preon_test::check_copy({7, 3, 5, 6, 2, 4, 4}, {3, 3, 5, 5, 6, 2, 6});
}

void test_random_25() {
    preon_test::check_copy({4, 1, 3, 1, 9}, {0, 3, 4, 1, 1});
}

void test_every_call_starts_fresh() {
    // All in one go. An answer that still remembers something from another call fails here.
    void (*preon_tests[])() = {test_example, test_to_itself, test_both_to_the_same, test_equal_values,
                               test_no_links, test_forwards, test_to_the_second_of_equals,
                               test_one_node_without_a_link, test_everyone_to_the_first,
                               test_everyone_to_the_last, test_everyone_to_itself,
                               test_equal_values_crosswise, test_random_1, test_random_2, test_random_3,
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
