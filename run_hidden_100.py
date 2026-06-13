#!/usr/bin/env python3
"""Run the 100 Node-verified hidden-style tests against MiniJS.

Windows-compatible version: this runner does not use signal.SIGALRM, because
SIGALRM exists on Linux/macOS but not on Windows.
"""
from __future__ import annotations

import contextlib
import importlib.util
import io
from pathlib import Path

ROOT = Path(__file__).resolve().parent
TEST_DIR = ROOT / "tests_hidden_100"
EXPECTED_DIR = ROOT / "expected_hidden_100"


def load_runtime():
    spec = importlib.util.spec_from_file_location("minijs_runtime", ROOT / "main.py")
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


def run_one(runtime, js_file: Path) -> tuple[bool, str, str, str]:
    expected = (EXPECTED_DIR / (js_file.name + ".out")).read_text(encoding="utf-8")
    source = js_file.read_text(encoding="utf-8")
    output_buffer = io.StringIO()
    try:
        py_code = runtime.Transpiler().transpile(source)
        env = runtime.runtime_globals()
        with contextlib.redirect_stdout(output_buffer):
            exec(py_code, env, env)
        actual = output_buffer.getvalue()
        return actual == expected, expected, actual, ""
    except Exception as exc:
        return False, expected, output_buffer.getvalue(), repr(exc)


def main() -> int:
    if not (ROOT / "main.py").exists():
        print("Missing main.py. Open CMD inside the extracted project folder.")
        return 1
    if not TEST_DIR.exists():
        print("Missing tests_hidden_100 directory.")
        return 1
    if not EXPECTED_DIR.exists():
        print("Missing expected_hidden_100 directory.")
        return 1

    runtime = load_runtime()
    passed = 0
    failed = 0
    for js_file in sorted(TEST_DIR.glob("*.js")):
        ok, expected, actual, error = run_one(runtime, js_file)
        if ok:
            print(f"PASS {js_file.name}")
            passed += 1
        else:
            print(f"FAIL {js_file.name}")
            print(f"  expected: {expected!r}")
            print(f"  actual:   {actual!r}")
            if error:
                print(f"  error:    {error}")
            failed += 1
    print(f"\nSummary: {passed} passed, {failed} failed")
    return 0 if failed == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
