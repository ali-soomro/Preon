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
# Press Cmd+B to run the tests, which are in tests/test_simplify_path.py.


def simplify(path):
    folders = []
    for name in path.split('/'):
        if name.startswith('..'): folders = folders[:-1]
        elif name not in ('', '.'): folders.append(name)
    return '/' + '/'.join(folders)
