"""Nothing tracked may carry the author's local paths or build junk."""
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def tracked():
    return subprocess.run(["git", "ls-files"], cwd=ROOT, capture_output=True, text=True, check=True).stdout.split()


class Privacy(unittest.TestCase):
    def test_no_compiled_python_tracked(self):
        self.assertEqual([f for f in tracked() if f.endswith(".pyc") or "__pycache__" in f], [])

    def test_no_local_home_paths_in_tracked_files(self):
        for f in tracked():
            data = (ROOT / f).read_bytes()
            self.assertNotIn(b"/Us" + b"ers/", data, f)  # split so this file does not match itself


if __name__ == "__main__":
    unittest.main()
