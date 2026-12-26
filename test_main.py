import os, subprocess, sys, tempfile, unittest
from pathlib import Path

class ImageTest(unittest.TestCase):
    def test_writes_png(self):
        with tempfile.TemporaryDirectory() as d:
            env = {**os.environ, "MAKEFUN_OUTPUT_DIR": d}
            subprocess.run([sys.executable, "-P", "-s", "main.py"], check=True,
                           capture_output=True, text=True, env=env)
            data = (Path(d) / "entry.png").read_bytes()
            self.assertEqual(data[:8], b"\x89PNG\r\n\x1a\n")
            self.assertEqual(data, Path("entry.png").read_bytes())

if __name__ == "__main__":
    unittest.main()
