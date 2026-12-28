"""Checks the tests that build.py wrote, in both languages.

    python3 check.py [FOLDER] [name name]

Correct answers must pass every test, an empty one must fail every test, and wrong ones must fail at least one.
A slow answer is correct, so it may only fail by taking too long or by looking at too much. That also makes it a
second opinion on every expected result. WORKERS=2 limits how many run at once.
"""
import json, os, re, shutil, subprocess, sys, tempfile, time
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
HEADERS = os.path.join(HERE, "../../runner/src/cpp")
LIMIT = 10  # Seconds for one test, as in the editor.

PYTHON = r'''
import importlib, json, signal, sys, time
sys.setrecursionlimit(10_000)
sys.path[:0] = [sys.argv[1] + "/tests", sys.argv[1]]
class Slow(BaseException): pass
def stop(*_): raise Slow
signal.signal(signal.SIGALRM, stop)
tests, found = importlib.import_module(sys.argv[2]), {}
for name, test in list(vars(tests).items()):
    if not name.startswith("test_") or not callable(test): continue
    start = time.time(); signal.alarm(int(sys.argv[3]))
    try: test(); problem = ""
    except Slow: problem = "too slow"
    except BaseException as error: problem = f"{type(error).__name__}: {error}"[:300]
    signal.alarm(0)
    found[name] = [problem, time.time() - start]
    if problem and sys.argv[4]: break
print("\n@@" + json.dumps(found))
'''

def run_python(folder, stem, once):
    done = subprocess.run([sys.executable, "-B", "-c", PYTHON, folder, "test_" + stem, str(LIMIT), "once" if once else ""], capture_output=True, text=True)
    if "@@" not in done.stdout: return {"loading": ["it broke: " + done.stderr[-600:], 0]}
    return json.loads(done.stdout.split("@@")[-1])

def run_cpp(folder, stem, once):
    tests = os.path.join(folder, "tests", f"test_{stem}.cpp")
    names = re.findall(r"^void (test_\w+)\(\)", open(tests).read(), re.M)
    main, program = os.path.join(folder, "run.cpp"), os.path.join(folder, "run")
    with open(main, "w") as out:
        out.write(f'#include <cstring>\n#include <assert.h>\n#include "{tests}"\n#undef int\nint main(int, char** argv) {{\n')
        out.writelines(f'    if (!strcmp(argv[1], "{name}")) {{ {name}(); return 87; }}\n' for name in names)
        out.write("}\n")
    flags = "-std=c++20 -g -O1 -w -fno-omit-frame-pointer -fsanitize=address,undefined -fno-sanitize-recover=all -I".split()
    if sys.platform == "darwin": flags.insert(0, "-Wl,-stack_size,0x10000000")
    done = subprocess.run(["clang++", *flags, HEADERS, main, "-o", program], capture_output=True, text=True)
    if done.returncode: return {"compiling": ["it broke: " + "\n".join(line for line in done.stderr.splitlines() if "error" in line)[:900], 0]}
    found = {}
    for name in names:
        start = time.time()
        try:
            ran = subprocess.run([program, name], capture_output=True, text=True, timeout=LIMIT)
            said = re.search(r"runtime error: .*|ERROR: AddressSanitizer: \S+|\"message\":.*", ran.stderr + ran.stdout)
            problem = "" if ran.returncode == 87 else (said[0] if said else f"exit code {ran.returncode}")[:300]
        except subprocess.TimeoutExpired:
            problem = "too slow"
        found[name] = [problem, time.time() - start]
        if problem and once: break
    return found

def check(out, kind, file):
    """What's wrong, and how long the slowest test took."""
    name, extension = os.path.splitext(file)
    stem = name if kind in ("solutions", "slow", "empty") else name.rsplit("_", 1)[0]
    language = {".py": "python", ".cpp": "cpp"}[extension]
    folder = tempfile.mkdtemp(prefix="preon-check-")
    try:
        os.mkdir(os.path.join(folder, "tests"))
        source = os.path.join(out, language if kind == "empty" else kind, file)
        shutil.copy(source, os.path.join(folder, stem + extension))
        shutil.copy(os.path.join(out, language, "tests", f"test_{stem}{extension}"), os.path.join(folder, "tests"))
        found = (run_python if extension == ".py" else run_cpp)(folder, stem, kind == "wrong")
    finally:
        shutil.rmtree(folder, ignore_errors=True)
    failed = {name: problem for name, (problem, _) in found.items() if problem}
    slowest = max(seconds for _, seconds in found.values()) if found else 0
    broke = [problem for problem in failed.values() if problem.startswith("it broke")]
    if not found or (broke and kind != "wrong"): return f"doesn't run: {broke}", slowest
    if kind in ("solutions", "right") and failed: return f"was rejected: {failed}", slowest
    if kind == "empty" and len(failed) < len(found): return f"passes {[name for name in found if name not in failed]}", slowest
    if kind == "wrong" and not failed: return "was accepted", slowest
    # That would only mean it can't run here, not that the tests are any good.
    if kind == "wrong" and any("NameError" in problem or "ImportError" in problem or problem.startswith("it broke") for problem in failed.values()):
        return f"only fails because it's incomplete: {failed}", slowest
    if kind == "slow":
        if not failed: return "was accepted, although it's slow", slowest
        other = {name: problem for name, problem in failed.items() if problem != "too slow" and not re.search(r"looked at|asked|stack-overflow|RecursionError", problem)}
        if other: return f"disagrees: {other}", slowest
    return "", slowest

if __name__ == "__main__":
    given = sys.argv[1:]
    out = os.path.abspath(given.pop(0)) if given and os.path.isdir(given[0]) else HERE
    jobs = []
    for kind in ("solutions", "empty", "right", "wrong", "slow"):
        folders = ("python", "cpp") if kind == "empty" else (kind,)
        files = [file for folder in folders if os.path.isdir(os.path.join(out, folder)) for file in sorted(os.listdir(os.path.join(out, folder))) if file.endswith((".py", ".cpp"))]
        jobs += [(kind, file) for file in files if not given or any(re.fullmatch(re.escape(name) + r"(_\d+)?", os.path.splitext(file)[0]) for name in given)]
    bad, started = 0, time.time()
    with ThreadPoolExecutor(int(os.environ.get("WORKERS", max(2, os.cpu_count() - 2)))) as pool:
        for (kind, file), (problem, slowest) in zip(jobs, pool.map(lambda job: check(out, *job), jobs)):
            if problem: bad += 1; print(f"{kind}/{file} {problem}", flush=True)
            elif kind in ("solutions", "right") and slowest > LIMIT / 4: print(f"note: {kind}/{file} takes {slowest:.1f} s for one test", flush=True)
    print(f"{len(jobs)} answers checked in {time.time() - started:.0f} s, {bad} problems")
    sys.exit(bad > 0)
