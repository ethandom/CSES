#!/usr/bin/env python3
"""
CSES local test runner.

Usage:
    python3 run_tests.py <problem-folder or main.cpp> [--tl SECONDS] [--only N]

Expects:
    <problem-folder>/main.cpp
    <problem-folder>/tests/1.in, 1.out, 2.in, 2.out, ...   (the unzipped CSES test zip)

Compiles main.cpp with the same flags CSES-style judges use, runs every test,
compares output token-by-token (ignores whitespace differences, like the judge),
and reports PASS / WA / TLE / RE with timing.
Set the CXX env var to use a different compiler (e.g. CXX=g++-14).
"""
import argparse
import glob
import os
import re
import subprocess
import sys
import time

GREEN, RED, YELLOW, RESET = "\033[32m", "\033[31m", "\033[33m", "\033[0m"


def test_number(path):
    m = re.search(r"(\d+)", os.path.basename(path))
    return int(m.group(1)) if m else 0


def find_gcc():
    """On macOS, plain `g++` is Apple clang (no bits/stdc++.h). Prefer Homebrew's real GCC (g++-15 etc.)."""
    if sys.platform == "darwin":
        found = []
        for prefix in ("/opt/homebrew/bin", "/usr/local/bin"):
            for path in glob.glob(os.path.join(prefix, "g++-[0-9]*")):
                m = re.search(r"g\+\+-(\d+)$", path)
                if m:
                    found.append((int(m.group(1)), path))
        if found:
            return max(found)[1]
    return "g++"


def show_first_difference(expected, got):
    """Print the first line (and token) where the outputs differ, with a little context."""
    exp_lines = [l.split() for l in expected.strip().splitlines()]
    got_lines = [l.split() for l in got.strip().splitlines()]
    for i in range(max(len(exp_lines), len(got_lines))):
        e = exp_lines[i] if i < len(exp_lines) else None
        g = got_lines[i] if i < len(got_lines) else None
        if e != g:
            print(f"    first difference on output line {i + 1}:")
            print(f"      expected: {preview(' '.join(e), 200) if e is not None else '<no more lines>'}")
            print(f"      got:      {preview(' '.join(g), 200) if g is not None else '<no more lines>'}")
            if e and g:
                for j in range(min(len(e), len(g))):
                    if e[j] != g[j]:
                        if len(e) > 1:
                            print(f"      (value #{j + 1} on that line: expected {e[j]}, got {g[j]})")
                        break
            if i > 0:
                print(f"      line {i} was fine: {preview(' '.join(exp_lines[i - 1]), 120)}")
            return
    # Lines match token-wise but overall tokens didn't (e.g. values split across lines differently)
    print(f"    expected: {preview(expected)}")
    print(f"    got:      {preview(got)}")


def preview(text, limit=300):
    text = text.strip()
    return text if len(text) <= limit else text[:limit] + " ..."


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("target", nargs="?", default=".", help="problem folder or a file inside it")
    ap.add_argument("--tl", type=float, default=1.0, help="time limit in seconds (CSES default 1.0)")
    ap.add_argument("--only", type=int, help="run a single test number")
    args = ap.parse_args()

    folder = os.path.abspath(args.target)
    if os.path.isfile(folder):
        folder = os.path.dirname(folder)

    src = os.path.join(folder, "main.cpp")
    test_dir = os.path.join(folder, "tests")
    exe = os.path.join(folder, "sol.exe" if os.name == "nt" else "sol")

    if not os.path.exists(src):
        sys.exit(f"No main.cpp in {folder}")
    if not os.path.isdir(test_dir):
        sys.exit(f"No tests/ folder in {folder} - unzip the CSES tests there")

    cxx = os.environ.get("CXX") or find_gcc()
    print(f"Compiling {os.path.basename(folder)}/main.cpp ...")
    if subprocess.run([cxx, "-std=c++20", "-O2", "-Wall", "-DLOCAL", src, "-o", exe]).returncode != 0:
        sys.exit(f"{RED}Compile error{RESET}")

    inputs = sorted(glob.glob(os.path.join(test_dir, "*.in")), key=test_number)
    if args.only is not None:
        inputs = [p for p in inputs if test_number(p) == args.only]
    if not inputs:
        sys.exit("No .in files found")

    passed, slowest, first_fail = 0, 0.0, None
    for inp in inputs:
        n = test_number(inp)
        expected_path = os.path.splitext(inp)[0] + ".out"
        with open(inp, "rb") as f:
            data = f.read()
        start = time.perf_counter()
        try:
            r = subprocess.run([exe], input=data, capture_output=True, timeout=args.tl * 3)
            elapsed = time.perf_counter() - start
        except subprocess.TimeoutExpired:
            print(f"  test {n:>3}: {YELLOW}TLE{RESET} (> {args.tl * 3:.1f}s, killed)")
            first_fail = first_fail or n
            continue

        slowest = max(slowest, elapsed)
        got = r.stdout.decode(errors="replace")
        with open(expected_path, encoding="utf-8", errors="replace") as f:
            expected = f.read()

        if r.returncode != 0:
            verdict = f"{RED}RE{RESET} (exit code {r.returncode})"
        elif got.split() != expected.split():
            verdict = f"{RED}WA{RESET}"
        elif elapsed > args.tl:
            verdict = f"{YELLOW}TLE{RESET}"
        else:
            verdict = f"{GREEN}PASS{RESET}"
            passed += 1

        print(f"  test {n:>3}: {verdict}  {elapsed:.3f}s")
        if "PASS" not in verdict and first_fail is None:
            first_fail = n
            if "WA" in verdict:
                got_path = os.path.splitext(inp)[0] + ".got"
                with open(got_path, "w", encoding="utf-8") as f:
                    f.write(got)
                print(f"    input:    {preview(data.decode(errors='replace'), 200)}")
                show_first_difference(expected, got)
                print(f"    full output saved to tests/{os.path.basename(got_path)}")
                print(f"    compare:  diff {os.path.relpath(expected_path)} {os.path.relpath(got_path)}")
            if r.stderr:
                print(f"    stderr:   {preview(r.stderr.decode(errors='replace'))}")

    total = len(inputs)
    color = GREEN if passed == total else RED
    print(f"\n{color}{passed}/{total} passed{RESET}   slowest: {slowest:.3f}s (limit {args.tl}s)")
    if first_fail is not None:
        print(f"First failing test: {first_fail}  ->  debug it with: --only {first_fail}")
    sys.exit(0 if passed == total else 1)


if __name__ == "__main__":
    main()