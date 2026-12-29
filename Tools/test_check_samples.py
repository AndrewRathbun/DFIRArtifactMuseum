"""Tests for check_samples.py. All data is made up."""
import base64
import contextlib
import gzip
import io
import json
import os
import shutil
import sqlite3
import subprocess
import tempfile
import unittest
import zipfile
from pathlib import Path
from unittest import mock

import check_samples as c

# Put together here, so that no complete token is stored in this file
SLACK = "xo" + "xs-" + "1234567890-abcdefghij"
KEY = "-----BEGIN RSA PRIV" + "ATE KEY-----\n" + "A" * 64 + "\n"


def jwt(**fields):
    part = lambda value: base64.urlsafe_b64encode(json.dumps(value).encode()).rstrip(b"=")
    return b".".join([part({"alg": "RS256"}), part(fields), b"s" * 40])


class CheckSamples(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)

    def put(self, name, data):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data)
        return path

    def database(self, name, *statements, keep_wal=False):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        connection = sqlite3.connect(str(path))
        if keep_wal:
            connection.execute("PRAGMA journal_mode=WAL")
            connection.execute("PRAGMA wal_autocheckpoint=0")
        for statement in statements:
            connection.execute(statement)
        connection.commit()
        if keep_wal:  # copy the files while they are open, as closing removes the -wal file
            saved = {end: Path(f"{path}{end}").read_bytes() for end in ("", "-wal")}
        connection.close()
        if keep_wal:
            for end, data in saved.items():
                Path(f"{path}{end}").write_bytes(data)
        return path

    def run_it(self, *args):
        out = io.StringIO()
        with mock.patch.dict(os.environ, {"GITHUB_ACTIONS": ""}), contextlib.redirect_stdout(out):
            code = c.main(list(args) or ["Windows"], self.root)
        return code, out.getvalue()

    def test_clean_sample(self):
        self.put("Windows/A/x/a.bin", b"\x01\x02 nothing to see")
        self.put("Windows/A/README.md", SLACK.encode())
        code, out = self.run_it()
        self.assertEqual((code, out), (0, "1 samples checked: 0 failed, 0 warnings, 0 not checked\n"))

    def test_tokens_fail_and_are_not_printed(self):
        self.put("Windows/A/x/plain.txt", b"token=" + SLACK.encode())
        self.put("Windows/A/x/wide.dat", b"\x07" + SLACK.encode("utf-16-le") + b"\x07")
        self.put("Windows/A/x/packed.gz", gzip.compress(SLACK.encode()))
        self.put("Windows/A/x/key.pem", KEY.encode())
        code, out = self.run_it()
        self.assertEqual(code, 1)
        self.assertEqual(out.count("1 Slack token"), 3)
        self.assertIn("key.pem has 1 private key", out)
        self.assertNotIn(SLACK, out)
        self.assertNotIn("abcdefghij", out)

    def test_key_header_alone_is_fine(self):
        self.put("Windows/A/x/program.bin", KEY.encode()[:31] + b"\0\0other text")
        self.assertEqual(self.run_it()[0], 0)

    def test_signed_tokens(self):
        self.put("Windows/A/x/old.txt", jwt(exp=1))
        self.assertIn(" 0 warnings", self.run_it()[1])
        self.put("Windows/A/x/none.txt", jwt(iat=1))
        self.put("Windows/A/x/future.txt", jwt(exp=99999999999))
        code, out = self.run_it()
        self.assertEqual(code, 0)
        self.assertIn(" 2 warnings", out)

    def test_personal_data_warns_and_is_not_printed(self):
        self.put("Windows/A/x/a.txt", b"call +12025550100 or +12025550101, mail jane@example.com")
        self.put("Windows/A/x/w.xml", b'<string name="PreSharedKey">&quot;hunter22&quot;</string>')
        self.put("Windows/A/x/none.xml", b'<null name="PreSharedKey" />')
        code, out = self.run_it()
        self.assertEqual(code, 0)
        for text in ("2 phone numbers", "1 email address\n", "w.xml has 1 Wi-Fi password"):
            self.assertIn(text, out)
        for text in ("5550100", "jane", "hunter22", "none.xml"):
            self.assertNotIn(text, out)

    def test_transcripts_in_a_database(self):
        self.database("Windows/A/x/calls.db", "CREATE TABLE calls(transcription TEXT)",
                      "INSERT INTO calls VALUES('a made-up message'), (NULL), ('')")
        code, out = self.run_it()
        self.assertEqual(code, 0)
        self.assertIn("1 voicemail or audio transcript", out)
        self.assertNotIn("made-up", out)

    def test_only_zeros(self):
        self.put("Windows/A/x/a.pf", bytes(5000))
        self.put("Windows/A/x/b.db-shm", bytes(5000))
        self.put("Windows/A/x/b.db", b"not zeros")
        self.put("Windows/A/x/SRUres00001.jrs", bytes(5000))
        self.put("Windows/A/x/empty.log", b"")
        code, out = self.run_it()
        self.assertEqual(code, 1)
        self.assertIn("a.pf has only zeros", out)
        self.assertIn("empty.log is empty", out)
        self.assertIn(" 1 failed, 1 warnings", out)

    def test_damaged_database(self):
        path = self.database("Windows/A/x/a.db", "CREATE TABLE t(a)", *["INSERT INTO t VALUES(zeroblob(3000))"] * 20)
        data = path.read_bytes()
        path.write_bytes(data[: len(data) // 2])
        code, out = self.run_it()
        self.assertEqual(code, 1)
        self.assertIn("a.db is a damaged SQLite database", out)

    def test_missing_sort_rule_is_not_damage(self):
        path = self.root / "Windows/A/x/a.db"
        path.parent.mkdir(parents=True)
        connection = sqlite3.connect(str(path))
        connection.create_collation("PHONEBOOK", lambda a, b: (a > b) - (a < b))
        connection.execute("CREATE TABLE t(a TEXT COLLATE PHONEBOOK)")
        connection.execute("CREATE INDEX i ON t(a)")
        connection.execute("INSERT INTO t VALUES('x'), ('y')")
        connection.commit()
        connection.close()
        self.assertEqual(self.run_it(), (0, "1 samples checked: 0 failed, 0 warnings, 0 not checked\n"))

    def test_unfinished_change_is_not_damage(self):
        path = self.database("Windows/A/x/a.db", "CREATE TABLE t(a)", *["INSERT INTO t VALUES(randomblob(3000))"] * 200)
        connection = sqlite3.connect(str(path))
        connection.execute("PRAGMA cache_size=1")
        connection.execute("DELETE FROM t WHERE rowid > 5")
        connection.execute("CREATE TABLE u(a)")
        connection.execute("INSERT INTO u SELECT a || a FROM t")
        saved = {end: Path(f"{path}{end}").read_bytes() for end in ("", "-journal")}
        connection.close()
        for end, data in saved.items():
            Path(f"{path}{end}").write_bytes(data)
        code, out = self.run_it()
        self.assertEqual((code, out[:18]), (0, "2 samples checked:"), out)
        Path(f"{path}-journal").unlink()
        self.assertIn("a.db is a damaged SQLite database", self.run_it()[1])

    def test_wal_file(self):
        path = self.database("Windows/A/x/a.db", "CREATE TABLE calls(transcription)", "INSERT INTO calls VALUES('hi')", keep_wal=True)
        before = {p.name: p.read_bytes() for p in path.parent.iterdir()}
        out = self.run_it()[1]
        self.assertIn("1 voicemail or audio transcript", out)  # this row is only in the -wal file
        self.assertNotIn("there is none", out)
        self.assertEqual(before, {p.name: p.read_bytes() for p in path.parent.iterdir()})
        Path(f"{path}-wal").rename(path.with_name("b.db-wal"))
        code, out = self.run_it()
        self.assertEqual(code, 0)
        self.assertIn("a.db uses a -wal file, but there is none beside it, and it has no tables", out)
        self.assertIn("b.db-wal is here without its database", out)

    def test_zip(self):
        data = io.BytesIO()
        with zipfile.ZipFile(data, "w") as z:
            z.writestr("zeros.pf", bytes(100))
            z.writestr("in/token.txt", SLACK)
        self.put("Windows/A/x/a.zip", data.getvalue())
        self.put("Windows/A/x/bad.zip", data.getvalue()[:60])
        self.put("Windows/A/x/a.7z", b"7z\xbc\xaf\x27\x1c rest")
        code, out = self.run_it()
        self.assertEqual(code, 1)
        for text in ("a.zip > zeros.pf has only zeros", "a.zip > in/token.txt has 1 Slack token",
                     "bad.zip is a damaged .zip", "NOT CHECKED  Windows/A/x/a.7z"):
            self.assertIn(text, out)

    def test_repeats_in_a_zip_are_grouped(self):
        data = io.BytesIO()
        with zipfile.ZipFile(data, "w") as z:
            for i in range(9):
                z.writestr(f"{i}.txt", "ann@example.com " + "bob@example.com" * (i % 2))
                z.writestr(f"{i}.pf", bytes(10))
            z.writestr("empty", b"")
        self.put("Windows/A/x/a.zip", data.getvalue())
        out = self.run_it()[1]
        self.assertIn("a.zip has 6 more files inside with the same finding: email address", out)
        self.assertIn(": 9 failed, 4 warnings", out)

    def test_github_messages_cannot_be_forged(self):
        with mock.patch.dict(os.environ, {"GITHUB_ACTIONS": "true"}):
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                c.show(c.Finding(c.FAIL, "a\n::error::b%0A", "has only zeros"))
        self.assertEqual(out.getvalue().splitlines()[1:], ["::error::a\\n::error::b%250A has only zeros"])

    def test_wrong_use(self):
        self.assertEqual(self.run_it("--nonsense")[0], 2)
        code, out = self.run_it("Windows/Nothing")
        self.assertEqual(code, 1)
        self.assertIn("does not exist", out)

    @unittest.skipUnless(shutil.which("git"), "Git is not installed")
    def test_changed(self):
        def git(*args):
            subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@example.com", *args], cwd=self.root, check=True,
                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        git("init")
        self.put("Windows/A/x/old.txt", SLACK.encode())
        path = self.database("Windows/A/x/a.db", "CREATE TABLE t(a)", keep_wal=True)
        git("add", ".")
        git("commit", "-m", "one")
        self.assertIn("0 samples checked", self.run_it("--changed", "HEAD")[1])
        self.put("Windows/B/y/new file.pf", bytes(10))
        Path(f"{path}-wal").unlink()
        git("add", ".")
        git("commit", "-m", "two")
        code, out = self.run_it("--changed", "HEAD~1")
        self.assertEqual(code, 1)
        self.assertIn("new file.pf has only zeros", out)
        self.assertIn("a.db uses a -wal file", out)
        self.assertNotIn("old.txt", out)
        self.assertIn("2 samples checked", out)
        self.assertEqual(self.run_it("--changed", "no-such-commit")[0], 2)


if __name__ == "__main__":
    unittest.main()
