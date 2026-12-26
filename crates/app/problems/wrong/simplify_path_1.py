# Simplify Path
#
# Shorten the path of a folder. It starts with "/". One dot means the same folder, two
# dots mean one folder up, and several slashes count as one. Other names, even "...",
# are ordinary folders. Going up from the top stays at the top. The answer starts with
# "/" and has no "/" at the end, unless it's just "/".
#
# "/home/user/Documents/../Pictures" -> "/home/user/Pictures"
#
# https://leetcode.com/problems/simplify-path
# Press Cmd+B to run the tests.


def simplify(path):
    folders = []
    for name in path.split('/'):
        if name.startswith('..'): folders = folders[:-1]
        elif name not in ('', '.'): folders.append(name)
    return '/' + '/'.join(folders)


# ---- Tests ----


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
