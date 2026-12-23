import gzip
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from verify_candidate import verify

class VerifyTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.stock = self.root / "stock"
        self.candidate = self.root / "candidate"
        self.stock.mkdir()
        self.candidate.mkdir()
        self.name = "style.css"
        self.put(self.stock, b"/* synthetic stock */")
        self.put(self.candidate, b"/* synthetic stock */\n/* synthetic theme */")

    def tearDown(self):
        self.temp.cleanup()

    def put(self, directory, data):
        (directory / self.name).write_bytes(data)
        (directory / (self.name + ".gz")).write_bytes(gzip.compress(data))

    def test_correct_pair(self):
        self.assertGreater(verify(self.stock, self.candidate, [self.name])[self.name]["added_bytes"], 0)

    def test_wrong_gzip(self):
        (self.candidate / (self.name + ".gz")).write_bytes(gzip.compress(b"not matching"))
        with self.assertRaises(ValueError):
            verify(self.stock, self.candidate, [self.name])

    def test_changed_vendor_prefix(self):
        self.put(self.candidate, b"replaced stock")
        with self.assertRaises(ValueError):
            verify(self.stock, self.candidate, [self.name])

    def test_stock_mismatch(self):
        (self.stock / (self.name + ".gz")).write_bytes(gzip.compress(b"wrong"))
        with self.assertRaises(ValueError):
            verify(self.stock, self.candidate, [self.name])

    def test_reject_same_directory(self):
        with self.assertRaises(ValueError):
            verify(self.stock, self.stock, [self.name])

    def test_reject_traversal(self):
        with self.assertRaises(ValueError):
            verify(self.stock, self.candidate, ["../style.css"])

if __name__ == "__main__":
    unittest.main()
