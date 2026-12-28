"""Tests on made-up files only."""
import contextlib
import hashlib
import io
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import sha256_lists as s


class Lists(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.put("Windows/LNK/Win10/a b.lnk", b"one\r\n")
        self.put("Windows/LNK/Win10/caf\u00e9.lnk", b"two")
        self.put("Windows/LNK/$MFT", b"")
        self.put("Windows/LNK/README.md", b"doc")
        self.put("iOS/Photos/x/db", b"three")
        self.put(".github/x/y", b"no")
        self.put("Tools/__pycache__/x.pyc", b"no")
        self.put("macOS/README.md", b"doc")
        self.put("Windows/!Images/README.md", b"doc")

    def put(self, name, data):
        p = self.root / name
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(data)

    def run_it(self, *args):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = s.main(list(args), self.root)
        return code, out.getvalue()

    def test_create_then_check(self):
        self.assertEqual(self.run_it("create")[0], 0)
        text = (self.root / "Windows/LNK/SHA256SUMS.txt").read_bytes()
        self.assertNotIn(b"\r", text)
        self.assertIn(hashlib.sha256(b"one\r\n").hexdigest().encode() + b" *Win10/a b.lnk\n", text)
        self.assertEqual(len(text.splitlines()), 3)
        self.assertFalse((self.root / ".github/x/SHA256SUMS.txt").exists())
        self.assertFalse((self.root / "Windows/!Images/SHA256SUMS.txt").exists())
        self.assertEqual(self.run_it("check"), (0, "2 lists, 4 entries checked, 0 problems\n"))

    def problem(self, word):
        code, out = self.run_it("check")
        self.assertEqual(code, 1)
        self.assertIn(word, out)

    def test_changed(self):
        self.run_it("create")
        self.put("Windows/LNK/Win10/a b.lnk", b"one\n")
        self.problem("CHANGED ")

    def test_missing(self):
        self.run_it("create")
        (self.root / "iOS/Photos/x/db").unlink()
        self.problem("MISSING ")

    def test_not_listed(self):
        self.run_it("create")
        self.put("iOS/Photos/new", b"n")
        self.problem("NOT LISTED ")

    def test_no_list(self):
        self.run_it("create")
        self.put("iOS/Health/new", b"n")
        self.problem("NO LIST ")

    def test_wrong_folder(self):
        with tempfile.TemporaryDirectory() as d, contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(s.main(["check"], Path(d)), 1)

    def test_bad_line_and_duplicate(self):
        self.run_it("create")
        p = self.root / "iOS/Photos/SHA256SUMS.txt"
        p.write_bytes(p.read_bytes() * 2 + b"junk\n")
        self.assertEqual(self.run_it("check")[1].count("BAD LINE"), 2)

    def test_nested_list_is_checked_too(self):
        self.put("Windows/LNK/Win10/SHA256SUMS.txt", b"0" * 64 + b" *a b.lnk\n")
        self.run_it("create")
        self.problem("CHANGED ")

    def test_create_keeps_existing(self):
        self.put("iOS/Photos/SHA256SUMS.txt", b"keep")
        self.run_it("create")
        self.assertEqual((self.root / "iOS/Photos/SHA256SUMS.txt").read_bytes(), b"keep")

    def test_unreadable_writes_nothing(self):
        with mock.patch.object(s, "sha256", side_effect=PermissionError(13, "denied")):
            code, out = self.run_it("create")
        self.assertEqual(code, 1)
        self.assertIn("UNREADABLE", out)
        self.assertFalse((self.root / "iOS/Photos/SHA256SUMS.txt").exists())

    def test_update(self):
        self.run_it("create")
        self.put("iOS/Photos/new", b"n")
        self.assertEqual(self.run_it("update", "iOS/Photos")[0], 0)
        self.assertEqual(self.run_it("check")[0], 0)
        self.assertEqual(self.run_it("update", "iOS")[0], 1)
        self.assertEqual(self.run_it("nonsense")[0], 2)


if __name__ == "__main__":
    unittest.main()
