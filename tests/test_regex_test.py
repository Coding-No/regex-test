import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
MOD = HERE / "regex_test.py"
DEMO = "python3 regex_test.py '\\d+' 'order 12 item 345' --groups"


def test_help_runs():
    r = subprocess.run([sys.executable, str(MOD), "--help"],
                       capture_output=True, text=True, cwd=str(HERE))
    assert r.returncode == 0, r.stderr


def test_demo_runs():
    r = subprocess.run(["bash", "-lc", DEMO], capture_output=True, text=True, cwd=str(HERE))
    assert r.returncode == 0, r.stdout + r.stderr
    assert r.stdout.strip(), "demo produced no output"


def test_module_importable():
    sys.path.insert(0, str(HERE))
    __import__("regex_test")
