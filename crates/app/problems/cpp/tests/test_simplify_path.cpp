// Tests for simplify_path.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../simplify_path.cpp"
#include <cassert>

void test_example() {
    assert(simplify("/home/user/Documents/../Pictures") == "/home/user/Pictures");
}

void test_slash_at_the_end() {
    assert(simplify("/home/") == "/home");
}

void test_two_slashes() {
    assert(simplify("/home//foo/") == "/home/foo");
}

void test_up_from_the_top() {
    assert(simplify("/../") == "/");
}

void test_three_dots() {
    assert(simplify("/.../a/../b/c/../d/./") == "/.../b/d");
}

void test_up_twice() {
    assert(simplify("/a/./b/../../c/") == "/c");
}

void test_only_the_top() {
    assert(simplify("/") == "/");
}

void test_dots_in_a_name() {
    assert(simplify("/.hidden/..x") == "/.hidden/..x");
}

void test_two_slashes_first() {
    assert(simplify("//home//user") == "/home/user");
}

void test_up_too_often() {
    assert(simplify("/a/../../b") == "/b");
}

void test_up_without_a_slash_at_the_end() {
    assert(simplify("/a/b/..") == "/a");
}

void test_all_the_way_up() {
    assert(simplify("/a/b/../..") == "/");
}

void test_only_one_dot() {
    assert(simplify("/.") == "/");
}

void test_only_three_dots() {
    assert(simplify("/...") == "/...");
}

void test_only_slashes() {
    assert(simplify("////") == "/");
}

void test_dots_at_the_end_of_a_name() {
    assert(simplify("/a../b.") == "/a../b.");
}

void test_everything_at_once() {
    assert(simplify("/a//b////c/d//././/..") == "/a/b/c");
}

void test_random_1() {
    assert(simplify("//user/a") == "/user/a");
}

void test_random_2() {
    assert(simplify("/b/././.../b/b") == "/b/.../b/b");
}

void test_random_3() {
    assert(simplify("/.../..") == "/");
}

void test_random_4() {
    assert(simplify("/a/../x.y/a") == "/x.y/a");
}

void test_random_5() {
    assert(simplify("/b//./a") == "/b/a");
}

void test_random_6() {
    assert(simplify("//../b/") == "/b");
}

void test_random_7() {
    assert(simplify("/../../user/a/user/a/.../") == "/user/a/user/a/...");
}

void test_random_8() {
    assert(simplify("/./user/a/x.y/home/.../user/") == "/user/a/x.y/home/.../user");
}

void test_random_9() {
    assert(simplify("/../../home/b/.") == "/home/b");
}

void test_random_10() {
    assert(simplify("/b/./") == "/b");
}

void test_random_11() {
    assert(simplify("/..././user/x.y/.../../..") == "/.../user");
}

void test_random_12() {
    assert(simplify("/../b/x.y/b/../home/") == "/b/x.y/home");
}

void test_random_13() {
    assert(simplify("/../../../../../") == "/");
}

void test_random_14() {
    assert(simplify("/./..././user/x.y/x.y") == "/.../user/x.y/x.y");
}

void test_random_15() {
    assert(simplify("/.../../") == "/");
}

void test_random_16() {
    assert(simplify("/../../b/.../.../...") == "/b/.../.../...");
}

void test_random_17() {
    assert(simplify("/./.../home/..") == "/...");
}

void test_random_18() {
    assert(simplify("/../home/a/x.y/") == "/home/a/x.y");
}

void test_random_19() {
    assert(simplify("/.../user/user/./x.y/") == "/.../user/user/x.y");
}

void test_random_20() {
    assert(simplify("//...") == "/...");
}

void test_random_21() {
    assert(simplify("/../user/../home/") == "/home");
}

void test_random_22() {
    assert(simplify("/user//.") == "/user");
}

void test_random_23() {
    assert(simplify("/./") == "/");
}

void test_random_24() {
    assert(simplify("/b/./user") == "/b/user");
}

void test_random_25() {
    assert(simplify("/.../b") == "/.../b");
}

void test_every_call_starts_fresh() {
    assert(simplify("/../") == "/");
    assert(simplify("/./user/a/x.y/home/.../user/") == "/user/a/x.y/home/.../user");
    assert(simplify("/.../..") == "/");
    assert(simplify("/home/user/Documents/../Pictures") == "/home/user/Pictures");
    assert(simplify("/a/./b/../../c/") == "/c");
    assert(simplify("/../") == "/");
    assert(simplify("/./user/a/x.y/home/.../user/") == "/user/a/x.y/home/.../user");
}
