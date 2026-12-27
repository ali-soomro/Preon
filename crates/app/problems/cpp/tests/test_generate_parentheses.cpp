// Tests for generate_parentheses.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../generate_parentheses.cpp"
#include <cassert>

namespace preon_test {

template <class T> T sorted(T items) {
    sort(items.begin(), items.end());
    return items;
}

void check(int n, int how_many) {
    auto found = preon_test::sorted(brackets(n));
    assert(found.size() == how_many);
    assert(unique(found.begin(), found.end()) == found.end() && "some texts are there twice");
    for (auto& text : found) {
        assert(text.size() == 2 * n);
        int depth = 0;
        for (char c : text) {
            depth += c == '(' ? 1 : -1;
            assert(depth >= 0 && "a bracket is closed that isn't open");
        }
        assert(depth == 0 && "a bracket is left open");
    }
}

}  // namespace preon_test

void test_example() {
    assert(preon_test::sorted(brackets(3)) == vector<string>{"((()))", "(()())", "(())()", "()(())", "()()()"});
}

void test_one() {
    assert(preon_test::sorted(brackets(1)) == vector<string>{"()"});
}

void test_two() {
    assert(preon_test::sorted(brackets(2)) == vector<string>{"(())", "()()"});
}

void test_four() {
    auto found = brackets(4);
    assert(found.size() == 14);
    assert(count(found.begin(), found.end(), "(())(())") == 1);
}

void test_eight() {
    auto found = preon_test::sorted(brackets(8));
    assert(found.size() == 1'430);
    assert(unique(found.begin(), found.end()) == found.end());
}

void test_all_four() {
    assert(preon_test::sorted(brackets(4)) == vector<string>{"(((())))", "((()()))", "((())())", "((()))()", "(()(()))", "(()()())", "(()())()", "(())(())", "(())()()", "()((()))", "()(()())", "()(())()", "()()(())", "()()()()"});
}

void test_five() {
    preon_test::check(5, 42);
}

void test_six() {
    preon_test::check(6, 132);
}

void test_seven() {
    preon_test::check(7, 429);
}

void test_nine() {
    preon_test::check(9, 4862);
}

void test_every_call_starts_fresh() {
    assert(preon_test::sorted(brackets(1)) == vector<string>{"()"});
    preon_test::check(9, 4862);
    assert(preon_test::sorted(brackets(2)) == vector<string>{"(())", "()()"});
    assert(preon_test::sorted(brackets(4)) == vector<string>{"(((())))", "((()()))", "((())())", "((()))()", "(()(()))", "(()()())", "(()())()", "(())(())", "(())()()", "()((()))", "()(()())", "()(())()", "()()(())", "()()()()"});
    assert(preon_test::sorted(brackets(3)) == vector<string>{"((()))", "(()())", "(())()", "()(())", "()()()"});
    assert(preon_test::sorted(brackets(1)) == vector<string>{"()"});
    preon_test::check(9, 4862);
}
