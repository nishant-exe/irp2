"""Run every problem against its tests/pN_input.txt and compare with pN_expected.txt."""
import glob
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))


def main():
    failed = 0
    for script in sorted(glob.glob(os.path.join(ROOT, "problems", "p*_*.py"))):
        tag = os.path.basename(script).split("_")[0]  # p1, p2, ...
        with open(os.path.join(ROOT, "tests", f"{tag}_input.txt")) as f:
            data = f.read()
        with open(os.path.join(ROOT, "tests", f"{tag}_expected.txt")) as f:
            expected = f.read().strip()
        result = subprocess.run([sys.executable, script], input=data,
                                capture_output=True, text=True)
        actual = result.stdout.strip()
        ok = actual == expected
        failed += not ok
        print(f"{'PASS' if ok else 'FAIL'}  {os.path.basename(script)}"
              f"  expected={expected!r} got={actual!r}")
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
