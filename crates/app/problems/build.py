"""Turns source_*.py into the files the editor uses.

    python3 build.py

lists.json has the lists: Grind 75 from techinterviewhandbook.org/grind75, and LeetCode's Top Interview 150.
A problem that's in both has one file. Writes problems.json, files.rs and python/*.py for the editor, and
solutions/, slow/, wrong/ and right/ for checking the tests. The editor never shows the solutions.

A test is `name: expression`, or `name:` followed by lines that start with two spaces.
"""
import json, os, re, shutil, sys, textwrap

ALL = {}

LIST = '''
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
'''
LIST_HELPERS = '''
def linked(*items):
    """linked(1, 2) makes 1 -> 2."""
    head = None
    for item in reversed(items):
        head = ListNode(item, head)
    return head


def values(node):
    """The values of a linked list, as an ordinary list."""
    found = []
    while node:
        found.append(node.val)
        assert len(found) <= 100_000, "the list goes round in a loop"
        node = node.next
    return found
'''
TREE = '''
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
'''
TREE_HELPERS = {
'tree': '''
def tree(*items):
    """Builds a tree level by level, from left to right. None leaves a gap."""
    nodes = [None if item is None else TreeNode(item) for item in items]
    children = iter(nodes[1:])
    for node in nodes:
        if node:
            node.left = next(children, None)
            node.right = next(children, None)
    return nodes[0] if nodes else None
''',
'level_order': '''
def level_order(root):
    """The opposite of tree(...)."""
    found, waiting = [], [root]
    for node in waiting:
        found.append(node.val if node else None)
        if node:
            waiting += [node.left, node.right]
    while found and found[-1] is None:
        found.pop()
    return found
''',
'find': '''
def find(root, value):
    """The node with this value."""
    if root is None or root.val == value:
        return root
    return find(root.left, value) or find(root.right, value)
'''}

PLAIN = '''
def plain(answer):
    # Lists and tuples are equally fine.
    return [plain(item) for item in answer] if isinstance(answer, (list, tuple)) else answer
'''

def P(slug, head, about, tests, solution, uses="", before="", helpers="", starter="", slow="", wrap=None, wrap_helper="", wrong=()):
    assert slug not in ALL, slug
    ALL[slug] = dict(head=head, about=about.strip("\n"), tests=tests.strip("\n"), solution=solution.strip("\n"), uses=uses,
                     before=before.strip("\n"), helpers=(helpers + wrap_helper).strip("\n"), starter=starter.strip("\n"), slow=slow.strip("\n"), wrap=wrap, wrong=[body.strip("\n") for body in wrong])

def tests(p):
    out, name, body = [], None, []
    def finish():
        if name:
            code = "\n".join("    " + line for line in body)
            out.append(f"def test_{name}():\n{code}")
    for line in p["tests"].splitlines():
        found = re.match(r"(\w+):(?: (.*))?$", line)
        if found:
            finish()
            name, body = found[1], []
            if found[2]:
                code = found[2]
                if p["wrap"]:
                    code = code.replace(p["wrap"][0], p["wrap"][1], 1).replace(p["wrap"][2], p["wrap"][3], 1)
                asked, _, expected = code.partition(" == ")
                ready = asked.startswith(("values(", "level_order(", "groups(", "after(", "[")) or (asked.startswith("sorted(") and "[[" not in expected)
                if expected.startswith(("[", "list(")) and not ready:
                    code = f"plain({asked}) == {expected}"
                body.append(code if code.startswith(("check", "round_trip")) else "assert " + code)
        else:
            assert line.startswith("  "), line
            body.append(line[2:])
    finish()
    return out

def write(p, info, body):
    """The whole file, with `body` as the answer."""
    comment = [info["title"], ""]
    for line in p["about"].splitlines():
        comment += textwrap.wrap(line, 84) + [""]
    comment += [info["url"], "Press Cmd+B to run the tests."]
    parts = ["\n".join(("# " + line).rstrip() for line in comment)]
    if p["uses"]:
        parts.append((LIST if p["uses"] == "list" else TREE).strip("\n"))
    if p["before"]:
        parts.append(p["before"])
    parts.append(body)
    parts.append("# ---- Tests ----")
    if p["uses"] == "list":
        parts.append(LIST_HELPERS.strip("\n"))
    if p["uses"] == "tree":
        used = p["tests"] + p["helpers"]
        parts += [code.strip("\n") for name, code in TREE_HELPERS.items() if name + "(" in used]
    if p["helpers"]:
        parts.append(p["helpers"])
    if any("plain(" in test for test in tests(p)):
        parts.append(PLAIN.strip("\n"))
    return "\n\n\n".join(parts + tests(p)) + "\n"

def function(p, body):
    if not p["head"] or p["head"].startswith("class "):
        return body
    return f"def {p['head']}:\n" + textwrap.indent(body, "    ")

def fingerprint(text):
    """The same as in problems.rs."""
    number = 0xcbf29ce484222325
    for byte in text.encode():
        number = (number ^ byte) * 0x100000001b3 % 2 ** 64
    return f"{number:016x}"

def sections(text):
    """The description and the tests: what the editor may replace in a file that you've started."""
    lines = text.split("\n")
    end = next(i for i, line in enumerate(lines) if not line.startswith("#"))
    return "\n".join(lines[:end]), text[text.index("# ---- Tests ----"):].rstrip()

def remember(here, files):
    """Adds the fingerprints of sections that are about to change to earlier.json."""
    path = os.path.join(here, "earlier.json")
    earlier = json.load(open(path)) if os.path.exists(path) else {}
    for file, text in files.items():
        old = os.path.join(here, "python", file)
        if os.path.exists(old):
            for before, after in zip(sections(open(old).read()), sections(text)):
                known = earlier.setdefault(file, [])
                if before != after and fingerprint(before) not in known:
                    known.append(fingerprint(before))
    earlier = {file: known for file, known in sorted(earlier.items()) if known}
    with open(path, "w") as out:
        json.dump(earlier, out, indent=1)
    return earlier

def review(here):
    """Answers from the reviews of the tests: `### file W note` is wrong, and `### file B note` is right."""
    found = []
    with open(os.path.join(here, "reviewed.txt")) as text:
        for part in re.split(r"^### ", text.read(), flags=re.M)[1:]:
            head, body = part.split("\n", 1)
            name, kind = head.split(" ")[:2]
            found.append((name, kind != "W", body.strip("\n")))
    return found

if __name__ == "__main__":
    sys.modules["build"] = sys.modules["__main__"]
    here = os.path.dirname(os.path.abspath(__file__))
    sys.path.insert(0, here)
    for source in sorted(os.listdir(here)):
        if re.match(r"source_\d+\.py$", source):
            __import__(source[:-3])
    lists = json.load(open(os.path.join(here, "lists.json")))
    questions = {q["slug"]: q for questions in lists.values() for q in reversed(questions)}
    missing, extra = [slug for slug in questions if slug not in ALL], set(ALL) - set(questions)
    assert not missing and not extra, (missing, extra)
    def file_name(slug):
        name = re.sub(r"\W", "_", slug) + ".py"
        return {"3sum.py": "three_sum.py", "01_matrix.py": "zero_one_matrix.py"}.get(name, name)
    reviewed = review(here)
    def start(slug):
        p = ALL[slug]
        q = dict(questions[slug], url=f"https://leetcode.com/problems/{slug}")
        return write(p, q, p["starter"] or f"def {p['head']}:\n    pass")
    slugs = list(dict.fromkeys(q["slug"] for questions in lists.values() for q in questions))
    earlier = remember(here, {file_name(slug): start(slug) for slug in slugs})
    for folder in ("python", "solutions", "slow", "wrong", "right"):
        shutil.rmtree(os.path.join(here, folder), ignore_errors=True)
        os.makedirs(os.path.join(here, folder))
    items = []
    for slug in slugs:
        p, q, file = ALL[slug], questions[slug], file_name(slug)
        q["url"] = f"https://leetcode.com/problems/{slug}"
        empty = p["starter"] or f"def {p['head']}:\n    pass"
        bodies = [("python", file, empty), ("solutions", file, function(p, p["solution"])), ("slow", file, p["slow"] and function(p, p["slow"]))]
        bodies += [("wrong", file.replace(".py", f"_{i}.py"), function(p, body)) for i, body in enumerate(p["wrong"], 1)]
        for right in (False, True):
            start = 1 if right else len(p["wrong"]) + 1
            found = [body for name, ok, body in reviewed if name + ".py" == file and ok == right]
            bodies += [("right" if right else "wrong", file.replace(".py", f"_{i}.py"), body) for i, body in enumerate(found, start)]
        for folder, name, body in bodies:
            if body:
                with open(os.path.join(here, folder, name), "w") as out:
                    out.write(write(p, q, body))
        items.append(dict(title=q["title"], file=file, difficulty=q["difficulty"], url=q["url"], earlier=earlier.get(file, [])))
    listed = [dict(name=name, problems=[[file_name(q["slug"]), q["topic"]] for q in questions]) for name, questions in lists.items()]
    with open(os.path.join(here, "problems.json"), "w") as out:
        rows = lambda found: ",\n".join("    " + json.dumps(item) for item in found)
        out.write('{\n  "problems": [\n' + rows(items) + '\n  ],\n  "lists": [\n' + rows(listed) + "\n  ]\n}\n")
    with open(os.path.join(here, "files.rs"), "w") as out:
        out.write("// Written by build.py.\n&[\n")
        out.writelines(f'    ("{item["file"]}", include_str!("python/{item["file"]}")),\n' for item in items)
        out.write("]\n")
    print(f"{len(items)} problems, {len(os.listdir(os.path.join(here, 'wrong')))} wrong answers, {len(os.listdir(os.path.join(here, 'right')))} other right ones, lists:", {name: len(found) for name, found in lists.items()})
