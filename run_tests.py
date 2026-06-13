#!/usr/bin/env python3
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
MAIN = ROOT / "main.py"

TESTS = {
    "t1.js": "7 is Odd\n",
    "t2.js": "*\n**\n***\n****\n*****\n",
    "t3.js": "true\nfalse\n",
    "t4.js": "Original: 1, 2, 3, 4, 5\nReversed: 5, 4, 3, 2, 1\n",
    "t5.js": "racecar is a Palindrome\n",
    "extra.js": "2-4-6-8\n2,4\n10\n3\ntrue\ntrue\nhello JS\nAshu 10\n",
    "switch.js": "two\n",
    "critical_high_fixes.js": (
        "3\n"
        "9\n"
        "13\n"
        "strict-ok\n"
        "two\n"
        "three\n"
        "default-before-ok\n"
        "2,4,6\n"
        "ab\n"
        "01\n"
        "hello\n"
        "yes\n"
        "y\n"
        "10\n"
    ),
    "variable_scope_fixes.js": (
        "inner\n"
        "outer\n"
        "2:1\n"
        "2:2\n"
        "2:3\n"
        "2:2\n"
        "99\n"
        "3\n"
        "2\n"
        "1\n"
        "0,1,2\n"
        "18\n"
    ),
    "hidden_features.js": (
        "4\n"
        "1,3,5,7\n"
        "16\n"
        "1:0\n"
        "2:1\n"
        "3:2\n"
        "4:3\n"
        "B\n"
        "a-b-c\n"
        "true\n"
        "true\n"
        "false\n"
        "ok\n"
        "42\n"
        "42\n"
        "2020-0-2\n"
        "true\n"
    ),
}

failed = 0
for filename, expected in TESTS.items():
    path = ROOT / "tests" / filename
    result = subprocess.run([sys.executable, str(MAIN), str(path)], text=True, capture_output=True)
    if result.returncode != 0 or result.stdout != expected:
        failed += 1
        print(f"FAIL {filename}")
        print("Expected:")
        print(expected)
        print("Got:")
        print(result.stdout)
        print("stderr:")
        print(result.stderr)
    else:
        print(f"PASS {filename}")

raise SystemExit(1 if failed else 0)
