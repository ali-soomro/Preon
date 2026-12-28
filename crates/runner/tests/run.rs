use editor_runner::*;
use std::{fs, path::{Path, PathBuf}, sync::{atomic::{AtomicUsize, Ordering}, mpsc::channel}, time::{Duration, Instant}};

/// Each one in a folder of its own, because tests run at the same time.
fn write(name: &str, text: &str) -> PathBuf {
    static NEXT: AtomicUsize = AtomicUsize::new(0);
    let folder = std::env::temp_dir().join(format!("editor-runner-{}-{}-{}", std::process::id(), NEXT.fetch_add(1, Ordering::Relaxed), name.replace('.', "-")));
    // From an earlier run with the same process number.
    let _ = fs::remove_dir_all(&folder);
    fs::create_dir_all(&folder).unwrap();
    let file = folder.canonicalize().unwrap().join(name);
    fs::write(&file, text).unwrap();
    file
}

fn tools() -> Tools {
    let find = |name: &str| std::env::split_paths("/opt/homebrew/bin:/usr/bin").map(|f| f.join(name)).find(|p| p.is_file());
    Tools { python: find("python3"), c: find("clang"), cpp: find("clang++"), search_path: std::env::var_os("PATH").unwrap(), limit: Duration::from_secs(3), both: false }
}

fn run(file: &Path) -> (Vec<TestResult>, String) { run_with(file, false) }

fn run_with(file: &Path, both: bool) -> (Vec<TestResult>, String) {
    let (send, events) = channel();
    let _run = Run::start(file.to_path_buf(), move |_| Tools { both, ..tools() }, move |event| { let _ = send.send(event); });
    let mut results = vec![];
    loop {
        match events.recv_timeout(Duration::from_secs(60)).expect("the run never finished") {
            Event::Result(result) => results.push(result),
            Event::Finished(note) => return (results, note),
            Event::Progress(_) | Event::File(_) => {}
        }
    }
}

/// The file that's run for this one.
fn file_for(file: &Path) -> PathBuf {
    let (send, events) = channel();
    let _run = Run::start(file.to_path_buf(), |_| tools(), move |event| { let _ = send.send(event); });
    events.iter().find_map(|event| if let Event::File(file) = event { Some(file) } else { None }).unwrap()
}

fn get<'a>(results: &'a [TestResult], name: &str) -> &'a TestResult {
    results.iter().find(|r| r.name == name).unwrap_or_else(|| panic!("no {name} in {results:#?}"))
}
fn line(result: &TestResult) -> usize { result.place.as_ref().unwrap_or_else(|| panic!("no place: {result:?}")).1 }

#[test]
fn python_tests() {
    let file = write("solution 漢.py", r#"import unittest
def add(a, b): return a + b
def test_good():
    print("hello 🙂")
    assert add(1, 2) == 3
def test_bad():
    print("before")
    assert add(1, 2) == [4, "é"], "sums " + "differ"
def test_false():
    assert add(0, 0)
def test_error():
    return {}["missing"]
def test_exit():
    exit()
async def test_async():
    assert "a" == "b"
def test_argument(tmp_path): pass
class TestThing:
    def setup_method(self): self.x = 1
    def test_method(self): assert self.x == 1
class Case(unittest.TestCase):
    def setUp(self): self.x = 1
    def test_equal(self):
        self.assertEqual(self.x, 2)
    @unittest.skip("later")
    def test_skipped(self): pass
if __name__ == "__main__":
    raise Exception("must not run")
"#);
    let (results, note) = run(&file);
    assert_eq!(note, "");
    let status = |name| get(&results, name).status;
    assert_eq!((status("test_good"), get(&results, "test_good").output.as_str()), (Status::Passed, "hello 🙂"));
    let bad = get(&results, "test_bad");
    assert_eq!((bad.status, line(bad), bad.message.as_str(), bad.output.as_str()), (Status::Failed, 8, "sums differ", "before"));
    assert_eq!(bad.sides, Some(("3".into(), "[4, 'é']".into())));
    assert_eq!(bad.place.as_ref().unwrap().0, file);
    assert_eq!(line(get(&results, "test_false")), 10);
    assert!(get(&results, "test_error").message.contains("KeyError: 'missing'"));
    assert_eq!(status("test_exit"), Status::Failed);
    assert_eq!(line(get(&results, "test_async")), 16);
    assert!(get(&results, "test_argument").message.contains("tmp_path"));
    assert_eq!(status("TestThing.test_method"), Status::Passed);
    let case = get(&results, "Case.test_equal");
    assert_eq!((case.status, line(case)), (Status::Failed, 24));
    assert!(case.message.contains("1 != 2"));
    assert_eq!(status("Case.test_skipped"), Status::Skipped);
    assert_eq!(results.len(), 10);
}

#[test]
fn python_problems() {
    let (results, _) = run(&write("syntax.py", "def test_a():\n    pass\nx = = 1\n"));
    assert_eq!((line(&results[0]), results[0].status), (3, Status::Failed));
    let (results, note) = run(&write("slow.py", "def test_a(): pass\ndef test_b():\n    while True: pass\ndef test_c(): pass\n"));
    assert_eq!(results.len(), 2);
    assert!(results[1].message.contains("endless loop") && note.contains("weren't run"), "{results:?} {note}");
    let (results, note) = run(&write("plain.py", "print('hi')\nassert 1 == 2\n"));
    assert_eq!((results[0].status, line(&results[0])), (Status::Failed, 2));
    assert!(results[0].output.starts_with("hi\n") && note.contains("no tests"));
    let (results, _) = run(&write("noisy.py", "def test_a():\n    for i in range(10**6): print('x' * 50)\n"));
    assert!(results[0].status == Status::Passed && results[0].output.len() < 200_000);
}

const CPP: &str = r#"#include <cassert>
#include <map>
#include <optional>
#include <stdexcept>
#include <iostream>
#include <vector>
using namespace std;
struct Odd { int x; bool operator==(const Odd&) const = default; };
vector<int> twice(vector<int> v) { for (int& x : v) x *= 2; return v; }
int main() { return 7; }
void test_good() {
    cout << "hello 🙂" << endl;
    int* p = nullptr;
    assert(p == NULL); assert(p == nullptr); assert(!p);
    assert(twice({1, 2}) == vector<int>{2, 4});
    assert(1 < 2 && string("a") != "b"); assert(true || 1 == 2);
    assert((map<string, int>{{"a", 1}}.size()) == 1u);
    assert(1 & 1); assert(1 | 0); assert(1 ^ 2); assert(1 & 2 == 2); assert((1 <=> 2) < 0); assert(1 <=> 1 == 0);
}
void test_vector() {
    assert(twice({1, 2}) == vector<int>{2, 5});
}
void test_text() { assert(string("a\"\n") == "b"); }
void test_message() { assert(false && "never"); }
void test_odd() { assert(Odd{1} == Odd{2}); }
void test_map() { assert(map<string, int>{{"a", 1}} == map<string, int>{}); }
void test_optional() { assert(optional<int>(3) == optional<int>()); }
void test_throw() { throw runtime_error("oh no"); }
void test_outside() {
    vector<int> v(3); puts("mine"); cerr << "also mine" << endl;
    int i = 3; volatile int x = v.data()[i];
}
void test_overflow() {
    int big = 2147483647; volatile int one = 1;
    volatile int sum = big + one;
}
void test_null() { int* volatile p = nullptr; *p = 1; }
void test_loop() { volatile unsigned i = 0; while (true) i = i + 1; }
static void test_last()
{
    assert(2 == 2);
}
"#;

#[test]
fn cpp_tests() {
    let file = write("solution 漢.cpp", CPP);
    let (results, note) = run(&file);
    assert_eq!(note, "", "{results:#?}");
    let good = get(&results, "test_good");
    assert_eq!((good.status, good.output.as_str()), (Status::Passed, "hello 🙂"), "{good:?}");
    let vector = get(&results, "test_vector");
    assert_eq!((line(vector), vector.sides.clone()), (21, Some(("[2, 4]".into(), "[2, 5]".into()))));
    assert_eq!(vector.place.as_ref().unwrap().0, file);
    assert_eq!(get(&results, "test_text").sides, Some(("\"a\"\n\"".into(), "\"b\"".into())));
    assert_eq!(get(&results, "test_message").sides, None);
    assert_eq!(get(&results, "test_odd").sides.as_ref().unwrap().0, "(can't be shown)");
    assert_eq!(get(&results, "test_map").sides, Some(("[(\"a\", 1)]".into(), "[]".into())));
    assert_eq!(get(&results, "test_optional").sides, Some(("3".into(), "nothing".into())));
    assert!(get(&results, "test_throw").message.contains("oh no"));
    let outside = get(&results, "test_outside");
    assert!(outside.message.contains("outside") && line(outside) == 31 && outside.output == "mine\nalso mine", "{outside:?}");
    let overflow = get(&results, "test_overflow");
    assert!(overflow.message.contains("overflow") && line(overflow) == 35, "{overflow:?}");
    assert_eq!(line(get(&results, "test_null")), 37);
    assert!(get(&results, "test_loop").message.contains("endless loop"));
    assert_eq!(get(&results, "test_last").status, Status::Passed);
    assert_eq!(results.len(), 13);
}

#[test]
fn a_python_test_that_never_ends_shows_what_it_printed() {
    let file = write("endless.py", "import unittest\n\ndef test_quick():\n    print('quick')\n\ndef test_a():\n    print('low', 3)\n    while True: pass\n");
    let (results, _) = run(&file);
    let endless = get(&results, "test_a");
    assert!(endless.message.starts_with("Took longer than") && endless.output == "low 3", "{endless:?}");
    assert_eq!(get(&results, "test_quick").output.trim_end(), "quick");
    let file = write("endless_late.py", "import time\n\ndef test_a():\n    print('before')\n    time.sleep(2.6)\n    print('after')\n    while True: pass\n");
    assert_eq!(run(&file).0[0].output.trim_end(), "before\nafter");
    let file = write("endless_class.py", "import unittest\n\nclass TestIt(unittest.TestCase):\n    def test_a(self):\n        i = 0\n        while True:\n            i += 1\n            if i < 4: print(i)\n");
    assert_eq!(run(&file).0[0].output.trim_end(), "1\n2\n3");
    // One that takes long, but ends, shows it once.
    let file = write("slow.py", "import time\n\ndef test_a():\n    print('a')\n    time.sleep(2.7)\n    print('b')\n");
    let (results, _) = run(&file);
    assert_eq!((results[0].status, results[0].output.trim_end()), (Status::Passed, "a\nb"));
}

#[test]
fn an_error_in_a_header_leads_to_your_line() {
    let start = "#include <unordered_set>\n#include <utility>\n#include <cassert>\nusing namespace std;\n";
    let file = write("header_error.cpp", &format!("{start}\nvoid test_a() {{\n    unordered_set<pair<int, int>> seen;\n    seen.insert({{1, 2}});\n    int x = nope; int y = nope;\n}}\n"));
    let (results, _) = run(&file);
    let places: Vec<usize> = results.iter().map(|result| {
        assert_eq!((result.name.as_str(), &result.place.as_ref().unwrap().0), ("Compiler error", &file), "{result:?}");
        line(result)
    }).collect();
    // Both of the last line, and one for each line that uses the set.
    assert!(places.iter().filter(|line| **line == 9).count() == 2 && places.contains(&7), "{results:?}");
    assert!(places.len() <= 4, "{results:?}");
    let file = write("header_sort.cpp", "#include <algorithm>\n#include <vector>\nstruct Item { int key; };\nvoid test_a() {\n    std::vector<Item> items{{2}, {1}};\n    std::sort(items.begin(), items.end());\n}\n");
    let (results, _) = run(&file);
    assert!(results.len() == 1 && *results[0].place.as_ref().unwrap() == (file.clone(), 6), "{results:?}");
    let file = write("header_note.cpp", "#include <tuple>\n#include <cassert>\nvoid test_a() {\n    auto t = std::make_tuple(1, 2);\n    (void)std::get<2>(t);\n}\n");
    let (results, _) = run(&file);
    assert!(results.iter().all(|result| result.place.as_ref().is_some_and(|place| *place == (file.clone(), 5))), "{results:?}");
}

#[test]
fn cpp_problems_and_c() {
    let file = write("broken.cpp", "void test_a() {\n    int x = \"text\";\n    missing();\n}\n");
    let (results, note) = run(&file);
    assert_eq!((results.len(), line(&results[0]), line(&results[1])), (2, 2, 3), "{results:?}");
    assert!(note.contains("compile") && results[0].place.as_ref().unwrap().0 == file);
    let (results, _) = run(&write("empty.cpp", "int x;\n"));
    assert!(results[0].message.contains("nothing to run"), "{results:?}");
    let (results, _) = run(&write("program.cpp", "#include <cassert>\n#include <cstdio>\nint main() {\n    puts(\"hi\");\n    int a = 1;\n    assert(a == 2);\n}\n"));
    assert_eq!((line(&results[0]), results[0].sides.clone()), (6, Some(("1".into(), "2".into()))));
    let (results, _) = run(&write("plain.c", "#include <assert.h>\nvoid test_a(void) { assert(1); }\nvoid test_b(void) {\n    assert(1 == 2);\n}\nint main(void) { return 0; }\n"));
    assert_eq!((results[0].status, results[1].status, line(&results[1])), (Status::Passed, Status::Failed, 4), "{results:?}");
}

#[test]
fn project_flags_and_test_files() {
    let file = write("solution.py", "def add(a, b): return a + b\n");
    let tests = file.with_file_name("test_solution.py");
    assert_eq!(file_for(&file), file);
    fs::write(&tests, "from solution import add\ndef test_add(): assert add(1, 1) == 2\n").unwrap();
    assert_eq!(file_for(&file), tests);
    assert_eq!(run(&tests).0[0].status, Status::Passed);
    let file = write("flags.cpp", "#include <cassert>\n#include \"near.h\"\n#include <far.h>\nvoid test_a() { assert(NEAR + FAR + GIVEN == 6); }\n");
    let folder = file.parent().unwrap();
    fs::create_dir_all(folder.join("include")).unwrap();
    fs::write(folder.join("near.h"), "#define NEAR 1\n").unwrap();
    fs::write(folder.join("include/far.h"), "#define FAR 2\n").unwrap();
    fs::write(folder.join("compile_flags.txt"), "-Iinclude\n-DGIVEN=3\n").unwrap();
    let (results, _) = run(&file);
    assert_eq!(results[0].status, Status::Passed, "{results:?}");
}

#[test]
fn stopping_ends_everything_it_started() {
    let file = write("stop.py", "import subprocess, sys, time\nprint('go', flush=True)\nsubprocess.Popen(['/bin/sleep', '98765'])\ntime.sleep(1000)\n");
    let (send, events) = channel();
    let run = Run::start(file, |_| tools(), move |event| { let _ = send.send(event); });
    let sleeping = || std::process::Command::new("/usr/bin/pgrep").args(["-f", "sleep 98765"]).output().unwrap().status.success();
    let started = Instant::now();
    while !sleeping() { assert!(started.elapsed().as_secs() < 20); std::thread::sleep(Duration::from_millis(20)); }
    run.stop();
    while !matches!(events.recv_timeout(Duration::from_secs(5)).unwrap(), Event::Finished(note) if note == "Stopped") {}
    std::thread::sleep(Duration::from_millis(100));
    assert!(!sleeping(), "a process was left running");
}

#[test]
fn failures_are_never_lost() {
    let (results, note) = run(&write("huge.py", r#"
def test_good(): pass
def test_printed():
    print("x" * 3_000_000); print("\0" * 3_000_000)
    assert False
def test_message():
    raise ValueError("漢" * 3_000_000)
def test_odd_text():
    assert "\ud800" == "\0" * 3000
def test_quits():
    import os; os._exit(0)
"#));
    let status: Vec<_> = results.iter().map(|r| (r.name.as_str(), r.status)).collect();
    assert_eq!(status, [("test_good", Status::Passed), ("test_printed", Status::Failed), ("test_message", Status::Failed),
        ("test_odd_text", Status::Failed), ("test_quits", Status::Failed)]);
    assert!(note.contains("stopped early"), "{note}");
}

#[test]
fn unittest_setup_runs_once_and_async_tests_finish_first() {
    let (results, note) = run(&write("fixtures.py", r#"import unittest
log = []
def setUpModule(): log.append("module")
class Case(unittest.TestCase):
    count = 0
    @classmethod
    def setUpClass(cls): cls.count += 1
    def test_a(self): print("a"); self.assertEqual((self.count, log), (1, ["module"]))
    def test_b(self): self.assertEqual((self.count, log), (1, ["module"]))
    def test_parts(self):
        for i in range(3):
            with self.subTest(i=i): self.assertLess(i, 2)
    @unittest.expectedFailure
    def test_expected(self): self.fail()
class Broken(unittest.TestCase):
    @classmethod
    def setUpClass(cls): raise ValueError("no database")
    def test_never(self): pass
class TestAsync:
    def setup_method(self): self.ready = True
    def teardown_method(self): self.ready = False
    async def test_ready(self): assert self.ready
"#));
    assert_eq!(note, "");
    let failed: Vec<_> = results.iter().filter(|r| r.status == Status::Failed).map(|r| r.name.as_str()).collect();
    assert_eq!(failed.len(), 2, "{results:#?}");
    assert!(failed.contains(&"Case.test_parts") && failed.iter().any(|name| name.contains("setUpClass")));
    assert_eq!(get(&results, "Case.test_a").output, "a");
    let setup = results.iter().find(|result| result.name.contains("setUpClass")).unwrap();
    assert_eq!(setup.code, "", "not the code of the test before it");
    assert!(get(&results, "Case.test_parts").code.starts_with("for i in range(3):"));
    assert_eq!(results.len(), 6);
}

#[test]
fn a_noisy_leftover_process_doesnt_keep_it_running() {
    let file = write("leftover.py", "import subprocess\nsubprocess.Popen(['/usr/bin/yes', 'editor-leftover-test'])\n");
    let started = Instant::now();
    let (results, _) = run(&file);
    assert!(results[0].status == Status::Passed && started.elapsed().as_secs() < 5, "{:?}", started.elapsed());
    std::thread::sleep(Duration::from_millis(100));
    let left = std::process::Command::new("/usr/bin/pgrep").args(["-f", "yes editor-leftover-test"]).output().unwrap();
    assert!(!left.status.success(), "a process was left running");
}

#[test]
fn nothing_is_silently_left_out() {
    let (results, note) = run(&write("hooks.py", r#"
log = []
def setup_module(module): log.append(module.__name__)
def setup_function(): log.append("f")
def teardown_function(function): assert function.__name__ != "test_leaks", "leaked"
def test_hooks(): assert log == ["hooks", "f"]
def test_leaks(): pass
def test_generator():
    yield 1
class Checks:
    def test_inherited(self): assert False
class TestChecks(Checks):
    @classmethod
    def setup_class(cls): cls.ready = True
    @classmethod
    def teardown_class(cls): raise ValueError("class")
    def test_own(self): assert self.ready
"#));
    assert_eq!(note, "");
    let failed: Vec<_> = results.iter().filter(|r| r.status == Status::Failed).map(|r| r.name.as_str()).collect();
    assert_eq!(failed, ["test_leaks", "test_generator", "TestChecks.test_inherited", "TestChecks.teardown_class"], "{results:#?}");
    assert_eq!(results.len(), 6);

    let (results, _) = run(&write("shapes.cpp", r#"#include <cassert>
#include <string>
namespace inner { void test_space() { assert(std::string("a") + "b" == std::string("c") + "d"); } }
  void test_indented() { assert(0); }
bool test_bool() { return false; }
void test_buffers() {
    const char* a = new char[1]{'x'};
    const char* b = new char[1]{'x'};
    assert(a == b || *a == *b);
    delete[] a; delete[] b;
}
void test_null() { int x = 1; int* p = &x; assert(p == NULL); }
"#));
    let status: Vec<_> = results.iter().map(|r| (r.name.as_str(), r.status)).collect();
    assert_eq!(status, [("inner::test_space", Status::Failed), ("test_indented", Status::Failed), ("test_buffers", Status::Passed),
        ("test_null", Status::Failed), ("test_bool", Status::Skipped)], "{results:#?}");
    assert_eq!(results[0].sides, Some(("\"ab\"".into(), "\"cd\"".into())), "values must still exist when they're shown");
    assert_eq!(results[3].sides.as_ref().unwrap().1, "nullptr");
}

#[test]
fn cpp_tests_after_a_condition_are_run() {
    let branches = "int sum(int n) {\n    int s = 0;\n#ifdef FAST\n    for (int i = 0; i <= n; i += 1) {\n#else\n    for (int i = n; i >= 0; i--) {\n#endif\n        s += i;\n    }\n    return s;\n}\n";
    let file = write("branches.cpp", &format!("\u{feff}void testFirst() {{}}\n#include <cassert>\n{branches}{}", r#"
void test_a() { assert(sum(3) == 7); }
void test_b() noexcept(true) { assert(sum(3) == 6); }
__attribute__((noinline)) void testC() { assert(sum(3) == 7); }
namespace __attribute__((visibility("hidden"))) q { void test_d() { assert(sum(3) == 7); } }
namespace a::inline b { [[gnu::noinline]] void test_e() __attribute__((aligned(8))) { assert(sum(3) == 7); } }
extern "C" void test_f() { assert(sum(3) == 7); }
"#));
    let (results, note) = run(&file);
    let status: Vec<_> = results.iter().map(|result| (result.name.as_str(), result.status)).collect();
    let failed = Status::Failed;
    assert_eq!(status, [("testFirst", Status::Passed), ("test_a", failed), ("test_b", Status::Passed), ("testC", failed), ("q::test_d", failed), ("a::b::test_e", failed), ("test_f", failed)], "{results:#?}");
    assert_eq!((note.as_str(), get(&results, "test_a").code.as_str()), ("", "void test_a() { assert(sum(3) == 7); }"));
    // Also if a brace is in a macro.
    let (results, _) = run(&write("unclear.cpp", "#define BEGIN {\nvoid test_a() {}\nvoid other() BEGIN }\nnamespace x BEGIN void test_c() {} }\nvoid half() {\n#ifdef A\n    if (1) {\n#endif\n#ifndef A\n    if (2) {\n#endif\n    }\n}\nvoid test_b() {}\n"));
    let status: Vec<_> = results.iter().map(|result| (result.name.as_str(), result.status)).collect();
    assert_eq!(status, [("test_a", Status::Passed), ("x::test_c", Status::Passed), ("test_b", Status::Passed)], "{results:#?}");
    let (results, _) = run(&write("macro.cpp", "#define BEGIN {\nvoid other() BEGIN }\nvoid test_a() {}\n"));
    assert_eq!((results.len(), results[0].status), (1, Status::Passed), "{results:#?}");
}

/// Even if something in it is called test.
#[test]
fn cpp_programs_are_run() {
    let main = "int main() {\n    printf(\"ran\\n\");\n}\n";
    let branches = "#ifdef A\n    for (int i = 0; i < 2; i++) {\n#endif\n#ifndef A\n    for (int i = 2; i > 0; i--) {\n#endif\n    }\n";
    for (number, code) in [
        "template <typename T> void test() { printf(\"%zu\\n\", sizeof(T)); }\ntemplate <class T> requires true void testSize() {}\n".to_string() + main,
        "struct App { void test() {} };\n".to_string() + &main.replace("{\n", &format!("{{\n{branches}")),
        "#include <functional>\nstruct Task : std::function<void()> { void testRun() {} };\n".to_string() + main,
    ].into_iter().enumerate() {
        let (results, note) = run(&write(&format!("program{number}.cpp"), &format!("#include <cstdio>\n{code}")));
        assert_eq!((results.len(), results[0].status, results[0].output.as_str()), (1, Status::Passed, "ran"), "{results:#?}");
        assert_eq!(note, "This file has no tests, so it was run as a program");
    }
    // Tests that can't be called are still mentioned.
    let (results, note) = run(&write("program.cpp", &format!("#include <cstdio>\nbool test_a() {{ return false; }}\n{main}")));
    let status: Vec<_> = results.iter().map(|result| (result.name.as_str(), result.status, result.output.as_str())).collect();
    assert_eq!(status, [("program.cpp", Status::Passed, "ran"), ("test_a", Status::Skipped, "")], "{results:#?}");
    assert_eq!(note, "None of this file's tests can be called, so it was run as a program");
    // Only the compiler knows which part of an #if is there.
    for (extension, more) in [("cpp", "namespace a {\n#ifndef HERE\nvoid test_d() {}\n#endif\n}\n#ifndef HERE\nnamespace b { void test_e() {} }\n#endif\n"), ("c", "")] {
        let code = format!("#include <assert.h>\n#define HERE\n#ifdef HERE\nvoid test_a(void) {{\n#else\nvoid test_b(void) {{\n#endif\n    assert(1 == 1);\n}}\n#ifndef HERE\nvoid test_c(void) {{}}\n#endif\n{more}");
        let (results, _) = run(&write(&format!("parts.{extension}"), &code));
        let left_out: Vec<_> = results[1..].iter().map(|result| (result.name.as_str(), result.status)).collect();
        assert_eq!((results[0].name.as_str(), results[0].status), ("test_a", Status::Passed), "{results:#?}");
        assert_eq!(left_out, [("test_b", Status::Skipped), ("test_c", Status::Skipped), ("a::test_d", Status::Skipped), ("b::test_e", Status::Skipped)][..if more.is_empty() { 2 } else { 4 }]);
    }
    let (results, _) = run(&write("none.cpp", "#if defined(NO)\nvoid test_a() {}\n#endif\n"));
    assert_eq!((results.len(), results[0].status), (1, Status::Skipped), "{results:#?}");
    // It's read with the same options as it's compiled with. And what's left out is known by its place.
    let code = "#ifdef __OPTIMIZE__\nvoid test_a() { __builtin_abort(); }\n#endif\n#if __has_feature(address_sanitizer)\nvoid test_b() {}\n#endif\n#if 0\nvoid test_c() {}\n#elif defined(__clang__)\nvoid test_d() {}\n#else\nvoid test_e() {}\n#endif\n#ifdef NO\nnamespace b { void test_d() {} }\n#endif\n";
    let (results, _) = run(&write("options.cpp", code));
    let status: Vec<_> = results.iter().map(|result| (result.name.as_str(), result.status)).collect();
    assert_eq!(status, [("test_a", Status::Failed), ("test_b", Status::Passed), ("test_d", Status::Passed), ("test_e", Status::Skipped), ("b::test_d", Status::Skipped)], "{results:#?}");
    let (results, _) = run(&write("elif.cpp", "#if 0\n#elif defined(__clang__)\nvoid test_a() {}\n#else\nvoid test_b() {}\n#endif\n"));
    assert_eq!((results.len(), results[0].status, results[1].status), (2, Status::Passed, Status::Skipped), "{results:#?}");
    // Whatever the file is called, and also through a link.
    let code = "#define TEST(name) void test_##name()\nTEST(a) { __builtin_abort(); }\n";
    let file = write("caf\u{e9} \u{1f600} (1).cpp", code);
    let link = file.with_file_name("link.cpp");
    let _ = std::fs::remove_file(&link);
    std::os::unix::fs::symlink(&file, &link).unwrap();
    for file in [file, link] {
        let (results, _) = run(&file);
        assert_eq!((results.len(), results[0].name.as_str(), results[0].status), (1, "test_a", Status::Failed), "{results:#?}");
    }
    // Both braces can be in macros.
    let (results, _) = run(&write("balanced.cpp", "#define BEGIN {\n#define END }\nnamespace checks BEGIN\nvoid test_a() { __builtin_abort(); }\nEND\n"));
    assert_eq!((results.len(), results[0].name.as_str(), results[0].status), (1, "checks::test_a", Status::Failed), "{results:#?}");
    let (results, _) = run(&write("hidden.cpp", "#define BEGIN {\nvoid test_a()\nBEGIN\n    __builtin_abort();\n}\n"));
    assert_eq!((results.len(), results[0].name.as_str(), results[0].status), (1, "test_a", Status::Failed), "{results:#?}");
    // Also next to an ordinary test, and if the macro is in another file, or in the project's options.
    let folder = write("made.h", "#define TEST(name) void test_##name()\n").parent().unwrap().to_path_buf();
    std::fs::write(folder.join("answer.cpp"), "#include \"made.h\"\n").unwrap();
    std::fs::create_dir_all(folder.join("tests")).unwrap();
    std::fs::create_dir_all(folder.join("options")).unwrap();
    std::fs::write(folder.join("options/compile_flags.txt"), "-std=c++20\n-I..\n").unwrap();
    for (name, start) in [
        ("define.cpp", "#define TEST(name) void test_##name()"),
        ("include.cpp", "#include \"made.h\""),
        ("tests/test_answer.cpp", "#include \"../answer.cpp\""),
        ("options/angle.cpp", "#include <made.h>"),
    ] {
        let file = folder.join(name);
        std::fs::write(&file, format!("{start}\nvoid test_a() {{}}\nTEST(b) {{ __builtin_abort(); }}\n")).unwrap();
        let (results, _) = run(&file);
        let status: Vec<_> = results.iter().map(|result| (result.name.as_str(), result.status)).collect();
        assert_eq!(status, [("test_a", Status::Passed), ("test_b", Status::Failed)], "{name}: {results:#?}");
    }
    std::fs::write(folder.join("answer.cpp"), "#include \"made.h\"\nTEST(b) {}\n").unwrap();
    std::fs::write(folder.join("tests/test_answer.cpp"), "#include \"../answer.cpp\"\nvoid test_a() {}\n").unwrap();
    for both in [true, false] {
        let (results, _) = run_with(&folder.join("tests/test_answer.cpp"), both);
        assert_eq!(results.iter().map(|result| result.name.as_str()).collect::<Vec<_>>(), if both { vec!["test_a", "test_b"] } else { vec!["test_a"] }, "{results:#?}");
    }
    // In a file next to the answer too, but only if there really are any.
    let answer = write("lone.cpp", "#define rep(i, n) for (int i = 0; i < n; i++)\nint main() { return 0; }\n");
    let beside = answer.with_file_name("test_lone.cpp");
    for (made, name, status) in [("", "lone.cpp", Status::Passed), ("CHECK(a) { __builtin_abort(); }\n", "test_a", Status::Failed)] {
        std::fs::write(&beside, format!("#include \"lone.cpp\"\n#define CHECK(name) void test_##name()\n{made}")).unwrap();
        let (results, _) = run(&answer);
        assert_eq!((results.len(), results[0].name.as_str(), results[0].status), (1, name, status), "{results:#?}");
    }
    std::fs::write(&answer, "#define CHECK(name) void test_##name()\nCHECK(own) {}\n").unwrap();
    std::fs::write(&beside, "void test_beside() {}\n").unwrap();
    assert_eq!(run(&answer).0[0].name, "test_own");
    let (results, _) = run(&write("beside.cpp", "#define BEGIN {\n#define END }\nvoid test_a() {}\nvoid test_b() BEGIN\n    __builtin_abort();\nEND\n"));
    let status: Vec<_> = results.iter().map(|result| (result.name.as_str(), result.status)).collect();
    assert_eq!(status, [("test_a", Status::Passed), ("test_b", Status::Failed)], "{results:#?}");
    // That doesn't hide a mistake in the rest.
    for extension in ["c", "cpp"] {
        let (results, note) = run(&write(&format!("none.{extension}"), "#if defined(NO)\nvoid test_a(void) {}\n#endif\nint answer(void) { return missing_name; }\n"));
        assert_eq!((results.len(), results[0].status, note.as_str()), (1, Status::Failed, "It doesn't compile yet"), "{results:#?}");
        assert!(results[0].message.contains("missing_name") && results[0].place.as_ref().is_some_and(|(_, line)| *line == 4), "{results:#?}");
    }
    // The namespace can depend on it too.
    let spaces = "#include <cassert>\n#ifdef NO\nnamespace debug {\n#elif defined(NEITHER)\nnamespace neither {\n#else\nnamespace release {\n#endif\nvoid test_a() { assert(false); }\n}\n";
    let (results, _) = run(&write("spaces.cpp", spaces));
    assert_eq!((results.len(), results[0].name.as_str(), results[0].status), (1, "release::test_a", Status::Failed), "{results:#?}");
    assert_eq!(results[0].place.as_ref().unwrap().1, 9);
    // Or there may be none.
    let wrapped = "#include <cassert>\n#ifdef WRAP\nnamespace checks {\n#endif\nvoid test_a() { assert(false); }\n#ifdef WRAP\n}\n#endif\n";
    for (code, name) in [(wrapped.to_string(), "test_a"), (format!("#define WRAP\n{wrapped}"), "checks::test_a")] {
        let (results, _) = run(&write("wrapped.cpp", &code));
        assert_eq!((results.len(), results[0].name.as_str(), results[0].status), (1, name, Status::Failed), "{results:#?}");
    }
    for spaces in ["#ifdef NO\n#else\nnamespace checks {\n#endif\n", "#ifdef NO\nnamespace no\n#else\nnamespace checks\n#endif\n{\n", "#define SPACE namespace checks {\n#ifndef NO\nSPACE\n#endif\n"] {
        let (results, _) = run(&write("parts.cpp", &format!("#include <cassert>\n{spaces}void test_a() {{ assert(false); }}\n#ifndef NO\n}}\n#endif\nvoid test_b() {{}}\n")));
        let status: Vec<_> = results.iter().map(|result| (result.name.as_str(), result.status, result.place.as_ref().map(|(_, line)| *line))).collect();
        let line = spaces.lines().count() + 2;
        assert_eq!(status, [("checks::test_a", Status::Failed, Some(line)), ("test_b", Status::Passed, None)], "{results:#?}");
    }
    let (results, _) = run(&write("wrong.cpp", "void test_a() { nothing(); }\n"));
    assert!(results[0].status == Status::Failed && results[0].message.contains("undeclared"), "{results:#?}");
    // With a test, main isn't needed.
    let (results, note) = run(&write("both.cpp", &format!("#include <cstdio>\nvoid test_a() {{}}\ntemplate <class T> void testSize() {{}}\n{main}")));
    assert_eq!((results.len(), results[0].name.as_str(), note.as_str()), (1, "test_a", ""), "{results:#?}");
}

/// The compiler decides which tests there are, and it's asked about the file as it will be compiled.
#[test]
fn cpp_tests_are_what_the_compiler_sees() {
    let status = |results: &[TestResult]| results.iter().map(|result| (result.name.clone(), result.status)).collect::<Vec<_>>();
    let expect = |all: &[(&str, Status)]| all.iter().map(|(name, status)| (name.to_string(), *status)).collect::<Vec<_>>();
    use Status::*;
    // The system's own macros can make tests too.
    #[cfg(target_os = "macos")]
    for header in ["sys/cdefs.h", "cstdio"] {
        let (results, _) = run(&write("system.cpp", &format!("#include <{header}>\nvoid test_a() {{}}\nvoid __CONCAT(test_, b)() {{ __builtin_abort(); }}\n")));
        assert_eq!(status(&results), expect(&[("test_a", Passed), ("test_b", Failed)]), "{header}: {results:#?}");
        let (results, _) = run(&write("alias.cpp", &format!("#include <{header}>\n#define CAT __CONCAT\nvoid CAT(test_, a)() {{}}\n")));
        assert_eq!(status(&results), expect(&[("test_a", Passed)]), "{header}: {results:#?}");
    }
    for (name, code, expected) in [
        // Two can have the same name, and then only one of them is run.
        ("same", "#ifdef FAST\nvoid test_a() { __builtin_abort(); }\n#else\nvoid test_a() {}\n#endif\n", vec![("test_a", Passed), ("test_a", Skipped)]),
        // The compiler leaves out comments, but it's still the same test.
        ("comment", "#ifdef DEBUG\nnamespace a {\n#else\nnamespace b {\n#endif\nvoid test_a() { // Nothing yet.\n    int x = 1;\n}\n}\n", vec![("b::test_a", Passed)]),
        // Whatever comes before the file is there too.
        ("before", "#ifdef assert\nvoid test_a() { assert(false); }\n#endif\n#ifdef main\nvoid test_b() {}\n#endif\n", vec![("test_a", Failed), ("test_b", Passed)]),
        ("line", "#line 100\n#if __cplusplus\nvoid test_a() {}\n#endif\n", vec![("test_a", Passed)]),
        ("line_of", "void test_a() {}\n#if __cplusplus\n#line 20 \"other.cpp\"\nvoid test_b() { __builtin_abort(); }\n#endif\n", vec![("test_a", Passed), ("test_b", Failed)]),
        ("line_short", "#if __cplusplus\n# 20 \"other.cpp\"\nvoid test_b() { __builtin_abort(); }\n#endif\n", vec![("test_b", Failed)]),
        ("attribute", "#define all(x) x\nvoid __attribute__((noinline)) test_a() { __builtin_abort(); }\nint main() { return 0; }\n", vec![("test_a", Failed)]),
        ("unnamed", "#define CASE(n) void test_##n()\nnamespace { int main() { return 0; } }\nCASE(a) {}\nvoid test_b() {}\n", vec![("test_a", Passed), ("test_b", Passed)]),
        ("other", "#define CASE(n) void test_##n()\n#ifdef DEBUG\nnamespace debug { void test_a() {} }\n#else\nnamespace release { CASE(a) {} }\n#endif\n", vec![("release::test_a", Passed), ("debug::test_a", Skipped)]),
        ("space", "#define CHECKS suite\n#define HERE 1\nnamespace CHECKS { void test_a() {} }\n#undef CHECKS\n", vec![("suite::test_a", Passed)]),
        ("between", "#ifdef DEBUG\n#endif\nvoid test_a() /* a comment\ncontinued */ { __builtin_abort(); }\nint main() { return 0; }\n", vec![("test_a", Failed)]),
        ("joined", "void \\\ntest_a \\\n(void) \\\n{ __builtin_abort(); }\nint main() { return 0; }\n#define all(x) x\n", vec![("test_a", Failed)]),
        ("leading", "#define END }\nnamespace a {\nEND\nnamespace a {\n/* b\n c */ void test_a() {}\nEND\nint main() { return 1; }\n", vec![("a::test_a", Passed)]),
        ("twice", "#ifdef DEBUG\nvoid test_a() /* a {\n } */ {}\n#else\nvoid test_a() /* a {\n } */ {}\n#endif\nconst char* s = R\"(\n)\"; void test_b() {}\nint main() { return 1; }\n", vec![("test_a", Passed), ("test_b", Passed), ("test_a", Skipped)]),
        ("inline", "namespace a::inline\nb { void test_a() {} }\nnamespace a::inline\tc { void test_b() noexcept(noexcept(int(int(1 + 1)))) {} }\n", vec![("a::b::test_a", Passed), ("a::c::test_b", Passed)]),
        ("main", "#define all(x) x\nint main() { return 1; }\nvoid test_b() {}\n", vec![("test_b", Passed)]),
    ] {
        let (results, note) = run(&write(&format!("{name}.cpp"), code));
        assert_eq!((status(&results), note.as_str()), (expect(&expected), ""), "{name}: {results:#?}");
    }
    // An answer's own tests only count if it's really included.
    for (start, expected) in [("#if 0", vec![("test_a", Passed)]), ("#ifdef NO", vec![("test_a", Passed), ("test_own", Skipped)]), ("#if 1", vec![("test_a", Passed), ("test_own", Passed)])] {
        let answer = write("half.cpp", "void test_own() {}\n");
        let file = answer.with_file_name("test_half.cpp");
        fs::write(&file, format!("{start}\n#include \"half.cpp\"\n#endif\nvoid test_a() {{}}\n")).unwrap();
        assert_eq!(status(&run_with(&file, true).0), expect(&expected), "{start}");
    }
    // Also if a macro has its name, or if it has a #line.
    let answer = write("named.cpp", "#line 100\nvoid test_own() {}\n");
    let file = answer.with_file_name("test_named.cpp");
    fs::write(&file, "#define ANSWER \"named.cpp\"\n#include ANSWER\nvoid test_a() {}\n#ifdef NO\nvoid test_b() {}\n#endif\n").unwrap();
    assert_eq!(status(&run_with(&file, true).0), expect(&[("test_a", Passed), ("test_own", Passed), ("test_b", Skipped)]));
    // Even if that's in a header. And only looking at a file leaves nothing behind in the project.
    fs::write(file.with_file_name("name.h"), "#define ANSWER \"named.cpp\"\n").unwrap();
    fs::write(&file, "#include \"name.h\"\n#include ANSWER\nvoid test_a() {}\n").unwrap();
    fs::write(file.with_file_name("compile_flags.txt"), "-MMD\n-MT\nname\n-oapp\n").unwrap();
    fs::write(file.with_file_name("run.d"), "mine").unwrap();
    assert_eq!(status(&run_with(&file, true).0), expect(&[("test_a", Passed), ("test_own", Passed)]));
    assert_eq!(fs::read_to_string(file.with_file_name("run.d")).unwrap(), "mine");
    let mut left: Vec<_> = fs::read_dir(file.parent().unwrap()).unwrap().map(|entry| entry.unwrap().file_name().into_string().unwrap()).collect();
    left.sort();
    assert_eq!(left, ["compile_flags.txt", "name.h", "named.cpp", "run.d", "test_named.cpp"]);
    // Not even if the file isn't run then.
    let answer = write("probe.cpp", "int main() { return 0; }\n");
    let folder = answer.with_file_name("tests");
    fs::create_dir(&folder).unwrap();
    for (name, text) in [("test_probe.cpp", "#define all(x) x\n"), ("compile_flags.txt", "-Wp,-MD,probe.d\n--serialize-diagnostics\nprobe.dia\n"), ("probe.d", "mine"), ("probe.dia", "mine")] {
        fs::write(folder.join(name), text).unwrap();
    }
    assert_eq!(status(&run(&answer).0), expect(&[("probe.cpp", Passed)]));
    for name in ["probe.d", "probe.dia"] {
        assert_eq!(fs::read_to_string(folder.join(name)).unwrap(), "mine");
    }
    // Nor if the options are in a file of their own.
    fs::write(folder.join("compile_flags.txt"), "@flags.rsp\n").unwrap();
    fs::write(folder.join("flags.rsp"), "-MMD -MF probe.d\n").unwrap();
    assert_eq!(status(&run(&answer).0), expect(&[("probe.cpp", Passed)]));
    assert_eq!(fs::read_to_string(folder.join("probe.d")).unwrap(), "mine");
    // Options that change how the compiler's answer looks don't matter either.
    let file = write("plain.cpp", "#ifdef HERE\nvoid test_a() { __builtin_abort(); }\n#endif\n");
    fs::write(file.with_file_name("compile_flags.txt"), "-P\n-Wp,-D,HERE\n").unwrap();
    assert_eq!(status(&run(&file).0), expect(&[("test_a", Failed)]));
    // The answer can be included through a link.
    let answer = write("linked.cpp", "void test_own() {}\n");
    std::os::unix::fs::symlink(&answer, answer.with_file_name("other.cpp")).unwrap();
    let file = answer.with_file_name("test_linked.cpp");
    fs::write(&file, "#include \"other.cpp\"\nvoid test_a() {}\n").unwrap();
    assert_eq!(status(&run_with(&file, true).0), expect(&[("test_a", Passed), ("test_own", Passed)]));
    // Text over several lines doesn't move what comes after it.
    let grid = |number: usize| format!("void test_{number}() {{\n    const char* grid = R\"(\n#..\nx)\n\"\n{{{{\n'.\n# 7 \"no\"\n)\";\n    all({number} == 9);\n}}\n");
    let grids: String = (1..5).map(grid).collect();
    let text = format!("#include <cassert>\n#define all(x) assert(x)\nauto start = R\"a(\n)\"\n)a\"; char digits = 1'000 ? '\"' : '\\'';\n{grids}{}void test_empty() {{\n    all(digits);\n}}\n#ifdef FAST\nvoid test_part() {{}}\n#else\nvoid test_part() {{}}\n#endif\n", "// More.\n".repeat(9));
    let (results, _) = run(&write("grids.cpp", &text));
    assert_eq!(status(&results), expect(&[("test_1", Failed), ("test_2", Failed), ("test_3", Failed), ("test_4", Failed), ("test_empty", Passed), ("test_part", Passed), ("test_part", Skipped)]), "{results:#?}");
    for (number, result) in results[..4].iter().enumerate() {
        assert!(result.code.ends_with(&format!("all({} == 9);", number + 1)), "{}", result.code);
        assert_eq!(text.lines().nth(line(result) - 1).unwrap().trim(), format!("all({} == 9);", number + 1));
    }
    // Nor does a macro's call over several lines, or a pragma that a macro makes.
    let text = "#include <cassert>\n#define all(x) x\n#define FAST _Pragma(\"GCC unroll 8\")\nnamespace fast {\nint sum(int n) {\n    int s = 0;\n    FAST for (int i = 0; i < n; i++) {\n        s += i;\n    }\n    return s;\n}\nvoid test_a() {\n    assert(sum(all(3)) ==\n        4); }\nvoid test_b() { assert(sum(\n    3) == 5); }\nvoid test_c() {\n    int s = 0;\n    FAST for (int i = 0; i < 3; i++) {\n        s += i;\n    }\n    assert(s == 4);\n}\nvoid test_d() { assert(sum(3) == 3); }\n}\n#define CHECK(name) void test_##name()\nCHECK(e) /* { */ { // }\n    const char* s = R\"(\n}\")\"; assert(\n        s == nullptr); }\nvoid test_f() {}\n#define SOLVE(f) int solve(int x) { return f(x); }\nint same(int x) { return x; }\nSOLVE(same)\nvoid test_g() { assert(solve(\n    1) == 2); }\n#define WITH(name, body) void test_##name() { body }\nWITH(h,\n    int n = 1; // )\n    assert(n == 2);\n)\nint helper() {\n    return 1;\n}\nWITH(i, assert(helper() == 2);)\nvoid test_j() {}\n#define SAME(name, ...) void test_##name() { assert((__VA_ARGS__)); }\nstruct Two { int a, b; bool operator==(const Two&) const = default; };\nSAME(k, u8'(' == u8'(' && 1'0 == 10 &&\n    Two{1, 2} ==\n    Two{1, 3}\n)\n";
    let (results, _) = run(&write("calls.cpp", text));
    assert_eq!(status(&results), expect(&[("fast::test_a", Failed), ("fast::test_b", Failed), ("fast::test_c", Failed), ("fast::test_d", Passed), ("test_e", Failed), ("test_f", Passed), ("test_g", Failed), ("test_h", Failed), ("test_i", Failed), ("test_j", Passed), ("test_k", Failed)]), "{results:#?}");
    assert!(results[10].code.ends_with("Two{1, 3}"), "{}", results[10].code);
    assert_eq!(results[8].code, "WITH(i, assert(helper() == 2);)");
    assert!(results[7].code.starts_with("WITH(h,") && !results[7].code.contains("helper"), "{}", results[7].code);
    assert_eq!(results[6].code, "void test_g() { assert(solve(\n    1) == 2); }");
    assert!(results[4].code.ends_with("\n        s == nullptr); }"), "{}", results[4].code);
    let code: Vec<&str> = results.iter().map(|result| result.code.as_str()).collect();
    assert_eq!(code[..2], ["assert(sum(all(3)) ==\n    4); }", "void test_b() { assert(sum(\n    3) == 5); }"]);
    assert!(code[2].ends_with("    s += i;\n}\nassert(s == 4);"), "{}", code[2]);
    // Without a call, what comes after the macro has nothing to do with it.
    let list = "#include <cassert>\n#define CASES X(a, 1, 1) X(b, 2, 5)\n#define X(n, v, w) void test_##n() { assert(v == w); }\nCASES\n#undef X\nint helper(int n) {\n    return n + 1;\n}\n#define START void test_c() {\nSTART\n    int n = 1;\n    assert(n == 2);\n}\n#define HEAD void test_d()\nHEAD\n{\n    assert(0 ==\n        1); }\n";
    let (results, _) = run(&write("list.cpp", list));
    assert_eq!(status(&results), expect(&[("test_a", Passed), ("test_b", Failed), ("test_c", Failed), ("test_d", Failed)]), "{results:#?}");
    let code: Vec<&str> = results[1..].iter().map(|result| result.code.as_str()).collect();
    assert_eq!(code, ["CASES", "int n = 1;\nassert(n == 2);", "assert(0 ==\n    1); }"]);
    // If none can be called, a main or a macro of yours doesn't get in the way of saying so.
    for (name, answer, tests) in [
        ("a.cpp", "int f(int x) { return x; }\nint main() {}\n", "void test_a(int x) {}\n"),
        ("a.cpp", "int main() {}\n", "#ifdef SLOW\nvoid test_a() {}\n#endif\n"),
        ("a.c", "int main(void) { return 0; }\n", "#ifdef SLOW\nvoid test_a(void) {}\n#endif\n"),
        ("a.cpp", "#define int long long\n", "bool test_a(int x) { return x; }\n"),
    ] {
        let answer = write(name, answer);
        let file = answer.with_file_name(format!("test_{name}"));
        fs::write(&file, format!("#include \"{name}\"\n{tests}")).unwrap();
        for both in [false, true] {
            assert_eq!(status(&run_with(&file, both).0), expect(&[("test_a", Skipped)]), "{tests}");
        }
    }
    // A main can look at what a home-made CHECK has counted.
    let own = "#include <cstdio>\nstatic int failures = 0;\n#define CHECK(c) do { if (!(c)) { failures++; printf(\"FAILED: %s\\n\", #c); } } while (0)\n#define TEST(name) static void test_##name()\nTEST(adds) { CHECK(1 + 1 == 3); }\nint main() { test_adds(); return failures != 0; }\n";
    let (results, note) = run(&write("own.cpp", own));
    assert_eq!((status(&results), note.contains("macros")), (expect(&[("own.cpp", Failed)]), true), "{results:#?}");
    assert_eq!(results[0].output, "FAILED: 1 + 1 == 3");
    // Also if they're announced first.
    let (results, _) = run(&write("own.cpp", &format!("static void test_adds();\n{own}")));
    assert_eq!(status(&results), expect(&[("own.cpp", Failed)]));
    // Also if another one has the same name, in another part of an #if or in another namespace.
    for start in ["#define HERE\n#ifndef HERE\nvoid test_adds() {}\n#endif\n", "namespace other { void test_adds() {} }\n"] {
        let (results, _) = run(&write("own.cpp", &format!("{start}{own}")));
        assert_eq!((results[0].name.as_str(), results[0].status), ("own.cpp", Failed), "{results:#?}");
    }
    // Or if that main is in a header.
    let file = write("headed.cpp", "#include \"harness.h\"\n#define TEST(name) void test_##name()\nTEST(a) { ++failures; }\n");
    fs::write(file.with_file_name("harness.h"), "int failures = 0;\nvoid test_a();\nint main() { test_a(); return failures != 0; }\n").unwrap();
    assert_eq!(status(&run(&file).0), expect(&[("headed.cpp", Failed)]));
    // But only one that a program can start with.
    let file = write("members.cpp", "#include \"app.h\"\n#define TEST(name) void test_##name()\nTEST(a) {}\nvoid test_b() {}\n");
    fs::write(file.with_file_name("app.h"), "struct App { int main() { return 0; } };\nnamespace helper { inline int main() { return 0; } }\n").unwrap();
    assert_eq!(status(&run(&file).0), expect(&[("test_a", Passed), ("test_b", Passed)]));
    // Also if some of them are ordinary tests.
    let (results, _) = run(&write("own.cpp", &format!("{own}void test_b() {{}}\n")));
    assert_eq!(status(&results), expect(&[("own.cpp", Failed)]));
    // Beside the tests that are for it, those only its main can judge don't count.
    let answer = write("own.cpp", &format!("{own}void test_b() {{}}\n"));
    let file = answer.with_file_name("test_own.cpp");
    fs::write(&file, "#include \"own.cpp\"\nvoid test_a() {}\n").unwrap();
    assert_eq!(status(&run_with(&file, true).0), expect(&[("test_a", Passed), ("test_b", Passed)]));
    // And they don't take over from those.
    assert_eq!(status(&run(&answer).0), expect(&[("test_a", Passed)]));
    // If the compiler can't read the tests, it's asked to say why.
    let answer = write("lost.cpp", "int one() { return 1; }\n");
    fs::write(answer.with_file_name("test_lost.cpp"), "#include \"lost.cpp\"\n#include \"missing.h\"\n#define CASE(name) void test_##name()\nCASE(a) {}\n").unwrap();
    let (results, _) = run(&answer);
    assert!(results.len() == 1 && results[0].message.contains("missing.h"), "{results:#?}");
    fs::write(&answer, "int main() { return 0; }\n").unwrap();
    assert_eq!(status(&run(&answer).0), expect(&[("lost.cpp", Passed)]));
    // Nor one whose tests can't be called.
    for (code, expected) in [("int main() { return 0; }\n", ("answer.cpp", Passed)), ("int one() { return 1; }\n", ("test_a", Skipped))] {
        let answer = write("answer.cpp", code);
        fs::write(answer.with_file_name("test_answer.cpp"), "#include \"answer.cpp\"\nbool test_a() { return true; }\n").unwrap();
        let (results, _) = run(&answer);
        assert_eq!(status(&results), expect(&[expected]), "{code}: {results:#?}");
    }
    // A test file whose tests are all left out doesn't take over from a program.
    for (code, made, expected) in [
        ("int main() { return 0; }\n", "", ("answer.cpp", Passed)),
        ("int main() { return 0; }\n", "#define CHECKS\n", ("test_a", Passed)),
        ("int main() { return 0; }\nbool test_even(int n) { return n % 2 == 0; }\n", "#define CHECKS\n", ("test_a", Passed)),
        // But without one, they're mentioned.
        ("#define ENTRY int main()\nENTRY { return 0; }\n", "", ("answer.cpp", Passed)),
        ("#define ENTRY main\nint ENTRY() { return 0; }\n", "", ("answer.cpp", Passed)),
        ("int one() { return 1; }\n", "", ("test_a", Skipped)),
        // The same if the file has tests of its own.
        ("#ifdef CHECKS\nvoid test_own() {}\n#endif\n", "", ("test_own", Skipped)),
    ] {
        let answer = write("answer.cpp", code);
        fs::write(answer.with_file_name("test_answer.cpp"), format!("{made}#include \"answer.cpp\"\n#ifdef CHECKS\nvoid test_a() {{}}\n#endif\n")).unwrap();
        let (results, _) = run(&answer);
        assert_eq!(status(&results), expect(&[expected]), "{code}{made}: {results:#?}");
    }
}

/// Tests in a folder of their own, for a file next to that folder.
#[test]
fn tests_apart_from_the_answer() {
    let main = write("sums.py", "def add(a, b):\n    return [a][b]\n");
    let tests = main.parent().unwrap().join("tests");
    fs::create_dir_all(&tests).unwrap();
    let file = tests.join("test_sums.py");
    fs::write(&file, "from sums import add\n\n\ndef test_good():\n    assert add(4, 0) == 4\n\n\ndef test_bad():\n    x = 3\n    assert add(x, 0) == 5\n    assert True\n\n\ndef test_crash():\n    assert add(1, 2) == 3\n").unwrap();
    assert_eq!(file_for(&main), file);
    let (results, note) = run(&main);
    assert_eq!((note.as_str(), results.len()), ("", 3), "{results:#?}");
    assert_eq!((get(&results, "test_good").status, get(&results, "test_good").code.as_str()), (Status::Passed, ""));
    let bad = get(&results, "test_bad");
    assert_eq!((bad.code.as_str(), &bad.place), ("x = 3\nassert add(x, 0) == 5", &Some((file.clone(), 10))));
    let crash = get(&results, "test_crash");
    assert_eq!((crash.code.as_str(), &crash.place), ("assert add(1, 2) == 3", &Some((main.clone(), 2))), "the line that crashed is in the answer");
    // Tests that are left in the answer can run too.
    fs::write(&main, "def add(a, b):\n    return a + b\ndef test_mine():\n    assert add(1, 1) == 3\n").unwrap();
    assert_eq!(run(&file).0.len(), 3);
    let (results, note) = run_with(&file, true);
    let mine = get(&results, "test_mine");
    assert_eq!((note.as_str(), results.len(), mine.sides.clone(), mine.place.clone()), ("", 4, Some(("2".into(), "3".into())), Some((main.clone(), 4))), "{results:#?}");
    assert_eq!(mine.code, "assert add(1, 1) == 3");
    // They find files that are next to the answer.
    fs::write(main.with_file_name("cases.txt"), "3").unwrap();
    fs::write(&main, "def add(a, b):\n    return a + b\ndef test_file():\n    assert add(1, 2) == int(open('cases.txt').read())\n").unwrap();
    assert_eq!(get(&run_with(&file, true).0, "test_file").status, Status::Passed);
    // Also if both have a test with the same name.
    fs::write(&main, "def add(a, b):\n    return a + b\n# def test_good():\n#     pass\ndef test_good():\n    assert add(2, 2) == 5\n").unwrap();
    let (results, _) = run_with(&file, true);
    let codes: Vec<_> = results.iter().filter(|result| result.name == "test_good").map(|result| (result.status, result.code.as_str())).collect();
    assert_eq!(codes, [(Status::Passed, ""), (Status::Failed, "assert add(2, 2) == 5")]);
    // A mistake in the answer keeps the tests from loading.
    fs::write(&main, "def add(a, b)\n    return a\n").unwrap();
    let (results, _) = run(&file);
    assert_eq!(results[0].place, Some((main, 1)), "{results:#?}");

    let main = write("sums.cpp", "#include <vector>\nint add(int a, int b) {\n    std::vector<int> v = {a};\n    return v.data()[b];\n}\nint nothing(int a) {\n    if (a > 5) return a;\n}\n");
    let tests = main.parent().unwrap().join("tests");
    fs::create_dir_all(&tests).unwrap();
    let file = tests.join("test_sums.cpp");
    fs::write(&file, "#include \"../sums.cpp\"\n#include <cassert>\n\nvoid test_good() {\n    assert(add(4, 0) == 4);\n}\n\nvoid test_bad() {\n    assert(add(3, 0) == 5);\n}\n\nvoid test_crash() {\n    assert(add(1, 1) == 3);\n}\n\nvoid test_unfinished() {\n    assert(nothing(1) == 1);\n}\n").unwrap();
    let (results, _) = run(&main);
    assert_eq!(get(&results, "test_good").status, Status::Passed, "{results:#?}");
    let bad = get(&results, "test_bad");
    assert_eq!((bad.code.as_str(), &bad.place), ("assert(add(3, 0) == 5);", &Some((file.clone(), 9))));
    assert_eq!(get(&results, "test_crash").place, Some((main.clone(), 4)), "{results:#?}");
    let unfinished = get(&results, "test_unfinished");
    assert!(unfinished.message.contains("without returning anything") && unfinished.place.as_ref().is_some_and(|(file, _)| *file == main), "{unfinished:?}");
    fs::write(&main, "#include <cassert>\nint add(int a, int b) { return a + b; }\nint nothing(int a) { return a; }\nvoid test_mine() {\n    assert(add(1, 1) == 3);\n}\n").unwrap();
    assert_eq!(run(&file).0.len(), 4);
    let (results, _) = run_with(&file, true);
    assert_eq!((results.len(), get(&results, "test_mine").place.clone(), get(&results, "test_mine").code.as_str()), (5, Some((main.clone(), 5)), "assert(add(1, 1) == 3);"), "{results:#?}");
    fs::write(&main, "int add(int a, int b) { return c; }\n").unwrap();
    assert_eq!(run(&file).0[0].place, Some((main, 1)));
}

#[test]
fn shows_what_led_to_a_failure() {
    let main = write("solve.py", "def solve(x):\n    return 1 // x\n");
    let tests = main.parent().unwrap().join("tests");
    fs::create_dir_all(&tests).unwrap();
    let file = tests.join("test_solve.py");
    let later = "    assert solve(1) == 1\n".repeat(30);
    fs::write(&file, format!("import unittest\nfrom solve import solve\ndef test_long():\n    solve(0)\n{later}\n@unittest.skipIf(\n    False,\n    \"no\")\ndef test_header(\n    x=1,\n    y=2,\n):\n    # why\n    x += 1\n    assert solve(x) == y\ndef test_short(): assert solve(1) == 2\n")).unwrap();
    let (results, _) = run(&file);
    let long = get(&results, "test_long");
    assert_eq!((long.code.as_str(), long.place.clone()), ("solve(0)", Some((main, 2))), "{long:?}");
    assert_eq!(get(&results, "test_header").code, "x += 1\nassert solve(x) == y");
    assert_eq!(get(&results, "test_short").code, "def test_short(): assert solve(1) == 2");

    let main = write("solve.cpp", "int solve(int x) {\n    int* p = new int[1]{1};\n    int found = p[x];\n    delete[] p;\n    return found;\n}\n");
    let tests = main.parent().unwrap().join("tests");
    fs::create_dir_all(&tests).unwrap();
    let file = tests.join("test_solve.cpp");
    fs::write(&file, format!("#include \"../solve.cpp\"\n#include <cassert>\nvoid test_long() {{\n    solve(3);\n{}}}\n", "    assert(solve(0) == 1);\n".repeat(30))).unwrap();
    let (results, _) = run(&file);
    assert_eq!((results[0].code.as_str(), results[0].place.clone()), ("solve(3);", Some((main.clone(), 3))), "{results:?}");
    // Also if your code prints something that looks like a list of calls.
    fs::write(&main, "#include <cstdio>\n#include <vector>\nint solve(int x) {\n    fputs(\"# visiting\\n#0 0x12 (/run:arm64+0x1)\\n\\n\", stderr);\n    std::vector<int> v = {1};\n    return v.data()[x];\n}\n").unwrap();
    let (results, _) = run(&file);
    assert_eq!((results[0].code.as_str(), results[0].place.clone()), ("solve(3);", Some((main.clone(), 6))), "{results:?}");
    assert!(results[0].output.starts_with("# visiting"), "{results:?}");
    fs::write(&main, "int solve(int x) {\n    int* p = new int[1]{1};\n    int found = p[x];\n    delete[] p;\n    return found;\n}\n").unwrap();
    // Through helpers in the file with the tests, for both kinds of crash.
    for (helper, code) in [("solve(x)", "help(3);"), ("*(new int[1]{1} + 1 + x / 9)", "help(3);")] {
        let fine = "    help(0);\n".replace("0", if helper.starts_with('s') { "0" } else { "-9" }).repeat(20);
        fs::write(&file, format!("#include \"../solve.cpp\"\nint help(int x) {{\n    volatile int found = {helper};\n    return found;\n}}\nvoid test_long() {{\n{fine}    help(3);\n{fine}}}\n")).unwrap();
        let (results, _) = run(&file);
        let shown = &results[0].code;
        assert!(shown.starts_with('…') && shown.ends_with(code), "{results:?}");
    }
}

#[test]
fn editing_during_a_run_doesnt_change_what_is_shown() {
    for (name, before, after, code) in [
        ("edited.py", "import time\ndef test_slow(): time.sleep(1)\ndef test_bad():\n    assert 1 == 2\n", "\n\n\n", "assert 1 == 2"),
        ("edited.cpp", "#include <cassert>\n#include <unistd.h>\nvoid test_slow() { sleep(1); }\nvoid test_bad() {\n    assert(1 == 2);\n}\n", "// x\n// y\n// z\n", "assert(1 == 2);"),
    ] {
        let file = write(name, before);
        let (send, events) = channel();
        let _run = Run::start(file.clone(), |_| tools(), move |event| { let _ = send.send(event); });
        let mut shown = None;
        loop {
            match events.recv_timeout(Duration::from_secs(60)).expect("the run never finished") {
                Event::Progress(what) if what == "test_slow" => fs::write(&file, after.to_string() + before).unwrap(),
                Event::Result(result) if result.name == "test_bad" => shown = Some(result.code),
                Event::Finished(_) => break,
                _ => {}
            }
        }
        assert_eq!(shown.as_deref(), Some(code), "{name}");
    }
}

#[test]
fn shows_all_of_a_long_assertion() {
    let (results, _) = run(&write("long.py", "def test_a():\n    x = 1\n    assert (\n        x + 1\n        == 3\n    )\n    y = 2\ndef test_b():\n    assert sorted(\n        [2, 1],\n    ) == [1]\n    y = 2\ndef test_c():\n    for i in range(3):\n        assert i < 2, (\n            'too big'\n        )\n    y = 2\n"));
    let code = |name| get(&results, name).code.as_str();
    assert_eq!(code("test_a"), "x = 1\nassert (\n    x + 1\n    == 3\n)");
    assert_eq!(code("test_b"), "assert sorted(\n    [2, 1],\n) == [1]");
    assert_eq!(code("test_c"), "for i in range(3):\n    assert i < 2, (\n        'too big'\n    )");
    let (results, _) = run(&write("long.cpp", "#include <cassert>\nvoid test_a() {\n    int x = 1;\n    assert(\n        x + 1\n        == 3\n    ); // why; {\n    x = 2;\n}\n"));
    assert_eq!(results[0].code, "int x = 1;\nassert(\n    x + 1\n    == 3\n); // why; {");
}

#[test]
fn deep_recursion_is_fine_in_cpp_but_not_endless_recursion() {
    let (results, _) = run(&write("deep.cpp", "#include <cassert>\nint deep(int n) { volatile char room[100]; room[0] = 1; return n == 0 ? 0 : room[0] + deep(n - 1); }\nint endless(int n) { volatile char room[100]; room[0] = 1; return room[0] + endless(n + 1); }\nvoid test_deep() { assert(deep(300'000) == 300'000); }\nvoid test_endless() { endless(0); }\n"));
    assert_eq!(results[0].status, Status::Passed, "{results:?}");
    assert!(results[1].message.contains("stack space") && results[1].millis < 3000., "{results:?}");
}

#[test]
fn crashes_are_found_in_files_with_any_name() {
    let main = write("解法.cpp", "int solve(int x) {\n    int* p = new int[1]{1};\n    return p[x];\n}\n");
    let tests = main.parent().unwrap().join("tests");
    fs::create_dir_all(&tests).unwrap();
    let file = tests.join("test_解法.cpp");
    fs::write(&file, "#include \"../解法.cpp\"\n#include <vector>\nvoid test_answer() {\n    solve(3);\n}\nvoid test_itself() {\n    std::vector<int> v = {1};\n    volatile int x = v.data()[1];\n}\n").unwrap();
    let (results, _) = run(&file);
    assert_eq!((results[0].place.clone(), results[1].place.clone()), (Some((main, 3)), Some((file, 8))), "{results:?}");
}

fn outcome(results: &[TestResult], name: &str) -> (Status, String) {
    let result = get(results, name);
    (result.status, result.message.clone())
}

#[test]
fn a_test_only_passes_if_it_gets_to_its_end() {
    let early = "It stopped before the test had finished";
    for (name, code) in [
        ("early.cpp", "#include <cstdlib>\n#include <cassert>\nvoid test_exit() { exit(0); }\nvoid test_quick() { _Exit(0); }\nvoid test_fine() { assert(1 == 1); }\n"),
        ("early.c", "#include <stdlib.h>\n#include <assert.h>\nvoid test_exit(void) { exit(0); }\nvoid test_quick(void) { _Exit(0); }\nvoid test_fine(void) { assert(1); }\n"),
    ] {
        let (results, _) = run(&write(name, code));
        for test in ["test_exit", "test_quick"] {
            let (status, message) = outcome(&results, test);
            assert!(status == Status::Failed && message.starts_with(early), "{name} {test}: {message}");
        }
        assert_eq!(get(&results, "test_fine").status, Status::Passed);
    }
    // A program that ends well is still fine.
    let (results, _) = run(&write("ends.cpp", "#include <cstdlib>\nint main() { exit(0); }\n"));
    assert_eq!(results[0].status, Status::Passed);
    // unittest doesn't run these by itself, and calls them passed.
    let (results, _) = run(&write("never.py", "import unittest\nclass T(unittest.TestCase):\n    async def test_async(self): assert False\n    async def test_fine(self): assert True\n    def test_generator(self):\n        yield 1\n        assert False\nclass I(unittest.IsolatedAsyncioTestCase):\n    async def test_async(self): assert False\n"));
    let status = |name| get(&results, name).status;
    assert_eq!([status("T.test_async"), status("T.test_fine"), status("T.test_generator"), status("I.test_async")], [Status::Failed, Status::Passed, Status::Failed, Status::Failed], "{results:#?}");
    // Nor what a method gives back, even where it does run the async ones.
    let (results, _) = run(&write("given.py", r#"
import asyncio, functools, unittest
def forward(f):
    @functools.wraps(f)
    def inner(*a): return f(*a)
    return inner
class T(unittest.IsolatedAsyncioTestCase):
    async def asyncSetUp(self): self.loop = asyncio.get_running_loop()
    async def check(self, x):
        assert asyncio.get_running_loop() is self.loop
        assert x
    def test_bad(self): return self.check(False)
    def test_good(self): return self.check(True)
    @forward
    async def test_wrapped(self): await self.check(False)
    def test_own_loop(self): asyncio.run(asyncio.sleep(0))
    def test_yield(self): yield
class Plain(unittest.TestCase):
    def test_future(self):
        asyncio.set_event_loop(asyncio.new_event_loop())
        async def check(): assert False
        return asyncio.gather(check())
    def test_awaitable(self):
        class Later:
            def __await__(self):
                assert False
                yield
        return Later()
"#));
    let status = |name| get(&results, name).status;
    assert_eq!([status("T.test_bad"), status("T.test_good"), status("T.test_wrapped"), status("T.test_own_loop"), status("T.test_yield"), status("Plain.test_future"), status("Plain.test_awaitable")],
        [Status::Failed, Status::Passed, Status::Failed, Status::Passed, Status::Failed, Status::Failed, Status::Failed], "{results:#?}");
}

#[test]
fn assert_in_cpp_means_what_it_says() {
    let (results, note) = run(&write("asserts.cpp", r#"#include <cassert>
#include <compare>
#include <map>
#include <string>
#include <vector>
using namespace std;
int add(int, int) { return 0; }
constexpr int twice(int x) { assert(x > 0); return 2 * x; }
static_assert(twice(2) == 4);
void test_message() { assert(add(1, 2) == 3, "adds"); }
void test_fine() {
    assert(add(1, 2) == 0, "adds");
    assert(vector<int>{1, 2} == vector<int>{1, 2});
    assert((map<int, int>{{1, 2}}.size()) == 1u, string("one"));
    assert(true, "yes");
}
void test_doubles() { assert(0.1 + 0.2 == 0.3); }
void test_float() { assert(0.1f == 0.1); }
void test_text() { char* a = new char[1]{'a'}; char* b = new char[1]{'b'}; assert(a == b); }
struct Flags { unsigned a : 1, b : 1; };
struct Once { explicit operator bool() { return true; } };
void test_bits() { Flags flags{1, 1}; Once once; bool choose = true; assert(choose ? flags.a : flags.b); assert(choose ? flags.a : flags.b, "bits"); assert(flags.a == 1); assert(choose ? once : once);
    assert(flags.a == flags.b); assert(1 == flags.a); assert(0 < flags.a); assert(flags.a & flags.b); enum Kind { x, y } kind = y; volatile int v = 1; assert(y == kind && 1 == v); assert(0 > (1 <=> 2)); assert((1 <=> 2) < 0); }
void test_bits_differ() { Flags flags{1, 0}; assert(flags.a == flags.b); }
void test_word() { const char* a = "a"; assert(a == string("b")); }
struct Loose { int x; bool operator<(const Loose& other) { return x < other.x; } bool operator!=(Loose& other) { return x != other.x; } bool operator==(int other) { return x == other; } bool operator&(Loose& other) { return x & other.x; } bool operator|(int other) { return x | other; } };
void test_not_const() { Once once; assert(once); assert(once, "text"); Loose a{1}, b{2}; assert(a < b); assert(a != b); assert(a == 1); assert(Loose{1} < b); Loose c{3}; assert(a & c); assert(a | 0); assert(a | 0, "text"); }
struct Picky { bool operator==(int& other) { return other == 1; } bool operator<(int& other) const { return other > 0; } bool operator!=(int&& other) { return other != 1; } bool operator>(string&& other) { return other.empty(); } int operator&(int& other) { return other; } bool operator<=(const Picky&) && { return true; } };
void test_picky() { Picky box; int n = 1; assert(box == n); assert(box < n); assert(box != 2); assert(box > string()); assert(box & n); assert(Picky{} <= box); assert(n == 1); }
void test_functions() { int (*other)(int, int) = add; assert(add); assert(add == add); assert(&add == add); assert(other == add); assert(other != nullptr); }
void test_picky_differs() { Picky box; int n = 2; assert(box == n); }
template <class T> struct Shared { T* p; operator bool() const { return p != nullptr; } bool operator==(Shared& other) { return p == other.p; } bool operator!=(const Shared& other) { return p != other.p; } bool operator&(const Shared& other) { return p == other.p; } };
struct Row : vector<int> { using vector<int>::vector; bool operator<(const Row& other) { return size() < other.size(); } };
struct Kinds { explicit operator bool() const & { return true; } explicit operator bool() & { return false; } bool operator<(const Kinds&) const { return true; } bool operator<(Kinds&) { return false; } bool operator<=(const Kinds&) { return false; } bool operator<=(Kinds&&) { return true; } bool operator>(const Kinds&) const & { return true; } bool operator>(const Kinds&) & { return false; } bool operator&(const Kinds&) const & { return true; } bool operator&(const Kinds&) & { return false; } };
struct Item { int key; bool operator<(Item&) { return false; } };
bool operator<(const Item& a, const Item& b) { return a.key < b.key; }
struct Match {};
bool operator==(int, const Match&) { return false; }
bool operator==(int, Match&&) { return true; }
struct Expected {};
const Expected expected() { return {}; }
struct Value { bool operator==(const Expected&) const { return false; } bool operator==(const Expected&&) const { return true; } };
struct Moved { bool operator<(int&&) && { return true; } };
struct Flag { operator unsigned() const { return 1; } bool operator&(unsigned&) { return false; } };
void test_flag() { Flag flag; unsigned mask = 1; assert(flag & mask); }
struct Limited { operator int() const { return 5; } bool operator<(int&) & { return false; } };
void test_temporaries() { int limit = 6; assert(0 == Match{}); assert(Value{} == expected()); assert(Limited{} < limit); assert(Moved{} < 1); }
struct Score { operator int() const { return 7; } bool operator==(int& other) { return other == 8; } };
struct Both { operator bool() const { return false; } operator bool() { return true; } };
void test_own() { int a = 1, b = 2; Shared<int> x{&a}, y{&b}, z{&a}; assert(x != y); assert(x == z); assert(x & z); Row one{5}, two{1, 2}; assert(one < two); assert(Kinds{}); Kinds kinds; assert(kinds < Kinds{}); assert(kinds <= Kinds{}); assert(Kinds{} > kinds); assert(Kinds{} > Kinds{}); assert(Kinds{} & kinds); Item first{1}; const Item second{2}; assert(first < second); Both both; assert(both); const Both fixed; assert(!fixed); const Shared<int> c{&a}, d{&b}; assert(c == d); const Loose e{1}; assert(e.x == 1); const string s = "a"; assert(s == "a" && "a" == s); }
void test_own_differs() { int a = 1, b = 2; Shared<int> x{&a}, y{&b}; assert(x == y); }
void test_own_order() { Row two{1, 2}, one{5}; assert(two < one); }
void test_own_number() { Score score; int n = 7; assert(score == n); }
void test_own_const() { const Both fixed; assert(fixed); }
void test_not_const_differs() { Loose a{1}; assert(a == 2); }
"#));
    assert_eq!(note, "", "{results:#?}");
    assert_eq!(outcome(&results, "test_message"), (Status::Failed, "adds".into()));
    assert_eq!(get(&results, "test_message").sides, Some(("0".into(), "3".into())));
    assert_eq!((get(&results, "test_fine").status, get(&results, "test_bits").status), (Status::Passed, Status::Passed));
    assert_eq!(get(&results, "test_not_const").status, Status::Passed);
    assert_eq!(get(&results, "test_own").status, Status::Passed, "{results:#?}");
    for name in ["test_own_differs", "test_own_order", "test_own_number", "test_own_const", "test_flag"] {
        assert_eq!(get(&results, name).status, Status::Failed, "{name}");
    }
    assert_eq!(get(&results, "test_temporaries").status, Status::Passed);
    assert_eq!(get(&results, "test_functions").status, Status::Passed);
    assert_eq!(get(&results, "test_picky").status, Status::Passed);
    assert_eq!(get(&results, "test_picky_differs").sides, Some(("(can't be shown)".into(), "2".into())));
    assert_eq!(get(&results, "test_not_const_differs").sides, Some(("(can't be shown)".into(), "2".into())));
    assert_eq!(get(&results, "test_bits_differ").sides, Some(("1".into(), "0".into())));
    assert_eq!(get(&results, "test_doubles").sides, Some(("0.30000000000000004".into(), "0.3".into())));
    let (left, right) = get(&results, "test_float").sides.clone().unwrap();
    assert!(left != right && right == "0.1", "{left} {right}");
    let text = get(&results, "test_text");
    assert!(text.message.contains("is false") && text.sides.as_ref().unwrap().0.starts_with("0x"), "{text:?}");
    assert_eq!(get(&results, "test_word").sides, Some(("\"a\"".into(), "\"b\"".into())));
    let (results, _) = run(&write("two.cpp", "#include <cassert>\nvoid test_a() { int a = 1, b = 2; assert(a == b, a == 1); }\n"));
    assert_eq!(results[0].name, "Compiler error", "two conditions can't be meant");
}

#[test]
fn odd_but_ordinary_cpp_files() {
    let (results, note) = run(&write("odd.cpp", "#include <cassert>\r\n#define int long long\r\n#define CHECK(x) \\\r\n  do { assert(x); } while (0)\r\nint big() { return 3000000000; }\r\nvoid test_first() {\r\n    CHECK(big() == 3000000000);\r\n}\r\n#if 0\r\nvoid test_old() { missing(); }\r\n#endif\r\nvoid test_last() { assert(big() == 1); }\r\n"));
    let found: Vec<_> = results.iter().map(|result| (result.name.as_str(), result.status)).collect();
    assert_eq!((found, note.as_str()), (vec![("test_first", Status::Passed), ("test_last", Status::Failed)], ""), "{results:#?}");
}

#[test]
fn python_tests_with_processes_and_odd_text() {
    let (results, note) = run(&write("helpers_mp.py", r#"
from concurrent.futures import ProcessPoolExecutor
import multiprocessing, unittest
def double(x): return 2 * x
def test_executor():
    with ProcessPoolExecutor(2) as pool: assert list(pool.map(double, [1, 2])) == [2, 4]
def test_pool():
    with multiprocessing.get_context("spawn").Pool(2) as pool: assert pool.map(double, [1, 2]) == [2, 4]
class T(unittest.TestCase):
    def double(self, x): return 2 * x
    def test_bound(self):
        with multiprocessing.get_context("fork").Pool(1) as pool: assert pool.map(self.double, [1, 2]) == [2, 4]
def test_half(): print("\ud83d")
def test_message(): raise ValueError("\ud83d")
def test_last(): assert 1 == 2
"#));
    let status: Vec<_> = results.iter().map(|result| (result.name.as_str(), result.status)).collect();
    let (passed, failed) = (Status::Passed, Status::Failed);
    assert_eq!(status, [("test_executor", passed), ("test_pool", passed), ("test_half", passed), ("test_message", failed), ("test_last", failed), ("T.test_bound", passed)], "{results:#?} {note}");
    assert_eq!((get(&results, "test_half").output.as_str(), get(&results, "test_last").output.as_str()), ("?", ""));
}

/// Not a test by itself: the next one runs it in a process of its own.
#[test]
#[ignore]
fn run_while_python_leaves_out_assertions() {
    let file = write("optimized.py", "from apart import is_checked\ndef test_a(): assert False\ndef test_b(): assert 1 != 1\ndef test_c(): assert is_checked()\n");
    fs::write(file.with_file_name("apart.py"), "def is_checked():\n    try: assert False\n    except AssertionError: return True\n").unwrap();
    let status: Vec<_> = run(&file).0.iter().map(|result| result.status).collect();
    assert_eq!(status, [Status::Failed, Status::Failed, Status::Passed]);
    let (results, _) = run(&write("optimized-program.py", "assert False\n"));
    assert_eq!(results[0].status, Status::Passed, "a program does what it's told");
}

#[test]
fn assertions_count_whatever_the_options() {
    for level in ["1", "2"] {
        let mut runs = std::process::Command::new(std::env::current_exe().unwrap());
        runs.args(["--ignored", "--exact", "run_while_python_leaves_out_assertions"]).env("PYTHONOPTIMIZE", level);
        assert!(runs.status().unwrap().success());
    }
    for (name, flags, code) in [
        ("release.c", "-DNDEBUG\n", "#include <assert.h>\nvoid test_bad(void) { assert(0); }\nvoid test_flag(void) {\n#ifndef NDEBUG\n    assert(0);\n#endif\n}\n"),
        ("forced.c", "-DNDEBUG\n-include\nassert.h\n", "void test_bad(void) { assert(0); }\nvoid test_flag(void) {}\n"),
        ("newer.cpp", "-std=c++20\n-DNDEBUG\n", "#include <cassert>\nvoid test_bad() { assert(0); }\nvoid test_flag() {}\n"),
        ("release.cpp", "-std=c++17\n-DNDEBUG\n", "#include <cassert>\nvoid test_bad() { assert(0); }\nvoid test_flag() {\n#ifndef NDEBUG\n    assert(0);\n#endif\n}\n"),
    ] {
        let file = write(name, code);
        fs::write(file.with_file_name("compile_flags.txt"), flags).unwrap();
        let (results, _) = run(&file);
        assert_eq!((get(&results, "test_bad").status, get(&results, "test_flag").status), (Status::Failed, Status::Passed), "{results:#?}");
        // But a program does what the project says.
        fs::write(&file, "#include <assert.h>\nint main(void) { assert(0); return 0; }\n").unwrap();
        assert_eq!(run(&file).0[0].status, Status::Passed);
    }
}

/// Not a test by itself: the next one runs it in a process of its own.
#[test]
#[ignore]
fn quit_during_a_run() {
    for (name, code) in [("quit-endless.py", "while True: pass\n"), ("quit-endless.cpp", "int main() { volatile int x = 0; while (true) x = 1; }\n")] {
        let (send, events) = channel();
        let run = Run::start(write(name, code), |_| tools(), move |event| { let _ = send.send(event); });
        while !matches!(events.recv_timeout(Duration::from_secs(30)).unwrap(), Event::Progress(what) if what == name) {}
        std::thread::sleep(Duration::from_millis(300));
        drop(run);
    }
    std::process::exit(0);
}

/// Quitting ends the thread that watches the program, so dropping the run has to do it all.
#[test]
fn nothing_is_left_after_quitting_during_a_run() {
    let mut quits = std::process::Command::new(std::env::current_exe().unwrap()).args(["--ignored", "--exact", "quit_during_a_run"]).spawn().unwrap();
    let id = quits.id();
    assert!(quits.wait().unwrap().success());
    std::thread::sleep(Duration::from_millis(300));
    for left in ["quit-endless.py".to_string(), format!("editor-run-{id}-")] {
        let found = std::process::Command::new("/usr/bin/pgrep").args(["-fl", &left]).output().unwrap();
        assert!(!found.status.success(), "{}", String::from_utf8_lossy(&found.stdout));
    }
    let scratch = fs::read_dir(std::env::temp_dir()).unwrap().filter(|entry| entry.as_ref().unwrap().file_name().to_string_lossy().starts_with(&format!("editor-run-{id}-")));
    assert_eq!(scratch.count(), 0);
}
