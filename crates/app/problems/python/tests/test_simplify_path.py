# Tests for simplify_path.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from simplify_path import simplify


def test_example():
    assert simplify("/home/user/Documents/../Pictures") == "/home/user/Pictures"


def test_slash_at_the_end():
    assert simplify("/home/") == "/home"


def test_two_slashes():
    assert simplify("/home//foo/") == "/home/foo"


def test_up_from_the_top():
    assert simplify("/../") == "/"


def test_three_dots():
    assert simplify("/.../a/../b/c/../d/./") == "/.../b/d"


def test_up_twice():
    assert simplify("/a/./b/../../c/") == "/c"


def test_only_the_top():
    assert simplify("/") == "/"


def test_dots_in_a_name():
    assert simplify("/.hidden/..x") == "/.hidden/..x"


def test_two_slashes_first():
    assert simplify("//home//user") == "/home/user"


def test_up_too_often():
    assert simplify("/a/../../b") == "/b"


def test_up_without_a_slash_at_the_end():
    assert simplify("/a/b/..") == "/a"


def test_all_the_way_up():
    assert simplify("/a/b/../..") == "/"


def test_only_one_dot():
    assert simplify("/.") == "/"


def test_only_three_dots():
    assert simplify("/...") == "/..."


def test_only_slashes():
    assert simplify("////") == "/"


def test_dots_at_the_end_of_a_name():
    assert simplify("/a../b.") == "/a../b."


def test_everything_at_once():
    assert simplify("/a//b////c/d//././/..") == "/a/b/c"


def test_random_1():
    assert simplify('//user/a') == '/user/a'


def test_random_2():
    assert simplify('/b/././.../b/b') == '/b/.../b/b'


def test_random_3():
    assert simplify('/.../..') == '/'


def test_random_4():
    assert simplify('/a/../x.y/a') == '/x.y/a'


def test_random_5():
    assert simplify('/b//./a') == '/b/a'


def test_random_6():
    assert simplify('//../b/') == '/b'


def test_random_7():
    assert simplify('/../../user/a/user/a/.../') == '/user/a/user/a/...'


def test_random_8():
    assert simplify('/./user/a/x.y/home/.../user/') == '/user/a/x.y/home/.../user'


def test_random_9():
    assert simplify('/../../home/b/.') == '/home/b'


def test_random_10():
    assert simplify('/b/./') == '/b'


def test_random_11():
    assert simplify('/..././user/x.y/.../../..') == '/.../user'


def test_random_12():
    assert simplify('/../b/x.y/b/../home/') == '/b/x.y/home'


def test_random_13():
    assert simplify('/../../../../../') == '/'


def test_random_14():
    assert simplify('/./..././user/x.y/x.y') == '/.../user/x.y/x.y'


def test_random_15():
    assert simplify('/.../../') == '/'


def test_random_16():
    assert simplify('/../../b/.../.../...') == '/b/.../.../...'


def test_random_17():
    assert simplify('/./.../home/..') == '/...'


def test_random_18():
    assert simplify('/../home/a/x.y/') == '/home/a/x.y'


def test_random_19():
    assert simplify('/.../user/user/./x.y/') == '/.../user/user/x.y'


def test_random_20():
    assert simplify('//...') == '/...'


def test_random_21():
    assert simplify('/../user/../home/') == '/home'


def test_random_22():
    assert simplify('/user//.') == '/user'


def test_random_23():
    assert simplify('/./') == '/'


def test_random_24():
    assert simplify('/b/./user') == '/b/user'


def test_random_25():
    assert simplify('/.../b') == '/.../b'


def test_every_call_starts_fresh():
    tests = [test_example, test_slash_at_the_end, test_two_slashes, test_up_from_the_top,
             test_three_dots, test_up_twice, test_only_the_top, test_dots_in_a_name,
             test_two_slashes_first, test_up_too_often, test_up_without_a_slash_at_the_end,
             test_all_the_way_up, test_only_one_dot, test_only_three_dots, test_only_slashes,
             test_dots_at_the_end_of_a_name, test_everything_at_once, test_random_1, test_random_2,
             test_random_3, test_random_4, test_random_5, test_random_6, test_random_7, test_random_8,
             test_random_9, test_random_10, test_random_11, test_random_12, test_random_13,
             test_random_14, test_random_15, test_random_16, test_random_17, test_random_18,
             test_random_19, test_random_20, test_random_21, test_random_22, test_random_23,
             test_random_24, test_random_25]
    # All in one go. An answer that still remembers something from another call fails here.
    for test in tests + tests[::-1]:
        test()
