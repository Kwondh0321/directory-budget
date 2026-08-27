import tempfile
import unittest
from pathlib import Path
from directory_budget import measure, parse_size

class Tests(unittest.TestCase):
    def test_measure(self):
        with tempfile.TemporaryDirectory() as tmp:
            Path(tmp, "a").write_bytes(b"abc")
            self.assertEqual(measure(tmp), {"files": 1, "bytes": 3})
        self.assertEqual(parse_size("1.5K"), 1536)

if __name__ == "__main__":
    unittest.main()
