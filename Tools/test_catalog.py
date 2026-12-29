import contextlib
import csv
import io
import json
import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).parent))
import catalog  # noqa: E402
import check_readmes  # noqa: E402

LAB = {"source": "Test lab", "source_url": "https://example.com/lab", "permission": "Made for these tests"}


class CatalogTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        quiet = mock.patch.dict(os.environ, {"GITHUB_ACTIONS": ""})
        quiet.start()
        self.addCleanup(quiet.stop)
        self.describe()

    def add(self, name, text="12345"):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")

    def describe(self, sources=None, folders=None):
        self.add(catalog.SOURCES, json.dumps({"sources": sources or {}, "folders": folders or {}}))

    def run_main(self, *args):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = catalog.main(list(args), self.root)
        return code, out.getvalue()

    def rows(self):
        code, out = self.run_main("build")
        self.assertEqual(code, 0, out)
        with open(self.root / catalog.CATALOG, encoding="utf-8", newline="") as f:
            return {row["folder"]: row for row in csv.DictReader(f)}

    def test_new_samples_need_no_description(self):
        self.add("Windows/Prefetch/README.md", "# Windows Prefetch\ntext")
        self.add("Windows/Prefetch/Win11/NewVM/Inner/a.pf")
        self.add("Windows/Prefetch/Win11/NewVM/README.md", "text")
        row = self.rows()["Windows/Prefetch/Win11/NewVM"]
        self.assertEqual(row, {
            "folder": "Windows/Prefetch/Win11/NewVM", "os": "Windows", "artifact": "Prefetch",
            "title": "Windows Prefetch", "os_version": "Windows 11", "source": "NewVM", "source_url": "unknown",
            "collected": "unknown", "collected_with": "unknown", "permission": "unknown", "files": "1", "bytes": "5",
            "link": catalog.MUSEUM + "Windows/Prefetch/Win11/NewVM"})

    def test_folder_layouts(self):
        self.add("Windows/AnyDesk/ad.trace")
        self.add("Windows/LNK/Win2012R2/a.lnk")
        self.add("Windows/NTFSArtifacts/$MFT/Win10/TestVM/$MFT")
        self.add("Android/Call Logs/Android 13 - Smith/calllog.db")
        found = {k: (r["artifact"], r["os_version"], r["source"]) for k, r in self.rows().items()}
        self.assertEqual(found, {
            "Windows/AnyDesk": ("AnyDesk", "unknown", "unknown"),
            "Windows/LNK/Win2012R2": ("LNK", "Windows Server 2012 R2", "unknown"),
            "Windows/NTFSArtifacts/$MFT/Win10/TestVM": ("NTFSArtifacts/$MFT", "Windows 10", "TestVM"),
            "Android/Call Logs/Android 13 - Smith": ("Call Logs", "Android 13", "Smith")})

    def test_versions(self):
        for name, expected in [
            ("Win11", "Windows 11"), ("Windows10", "Windows 10"), ("Win81", "Windows 8.1"), ("Win80", "Windows 8.0"),
            ("Win8.1", "Windows 8.1"), ("Win7SP1", "Windows 7 SP1"), ("WinXP", "Windows XP"),
            ("WinVista", "Windows Vista"), ("Win81NoUpdate", "Windows 8.1 (no update)"),
            ("Win2k3", "Windows Server 2003"), ("Win2012R2", "Windows Server 2012 R2"),
            ("Server2022", "Windows Server 2022"), ("Ubuntu21.10", "Ubuntu 21.10"), ("macOS11.2.1", "macOS 11.2.1"),
            ("ChromeOS76", "Chrome OS 76"), ("iOS 14.3 - Hickman", "iOS 14.3"), ("RathbunVM", None),
            ("Misc", None), ("Window", None), ("Win", None),
        ]:
            with self.subTest(name):
                self.assertEqual(catalog.os_version(name), expected)

    def test_a_source_is_described_once(self):
        self.add("Windows/Prefetch/Win11/LabVM/a.pf")
        self.add("Windows/SRUM/Win10/LabVM/SRUDB.dat")
        self.describe({"LabVM": LAB})
        self.assertEqual([(r["source"], r["permission"]) for r in self.rows().values()],
                         [("Test lab", "Made for these tests")] * 2)

    def test_deeper_details_win_and_sources_are_not_mixed(self):
        self.add("Windows/LNK/Win10/a.lnk")
        self.add("Windows/LNK/Win10/LabVM/b.lnk")
        self.describe({"LabVM": {"source": "Test lab"}, "Files": {"source": "Old files", "permission": "MIT"}},
                      {"Windows/LNK": {"same_as": "Files"}, "Windows/LNK/Win10/LabVM": {"os_version": "Windows 10 1809"}})
        rows = self.rows()
        self.assertEqual((rows["Windows/LNK/Win10"]["source"], rows["Windows/LNK/Win10"]["permission"]), ("Old files", "MIT"))
        lab = rows["Windows/LNK/Win10/LabVM"]
        self.assertEqual((lab["source"], lab["permission"], lab["os_version"]), ("Test lab", "unknown", "Windows 10 1809"))

    def test_mistakes_fail_and_keep_the_old_catalog(self):
        self.add("Windows/Prefetch/Win11/LabVM/a.pf")
        self.add(catalog.CATALOG, "old")
        for details, expected in [
            ({"colour": "red"}, "not a known detail"),
            ({"source": ""}, "text on one line"),
            ({"source": "two\nlines"}, "text on one line"),
            ({"collected": 2026}, "text on one line"),
            ({"collected": "2026-02-30"}, '"collected" must be'),
            ({"collected": "31/01/2026"}, '"collected" must be'),
            ({"source_url": "example.com"}, "web address"),
            ("text", "curly brackets"),
        ]:
            with self.subTest(details):
                self.describe({"LabVM": details})
                code, out = self.run_main("build")
                self.assertEqual(code, 1)
                self.assertIn(expected, out)
        self.assertEqual((self.root / catalog.CATALOG).read_text(encoding="utf-8"), "old")

    def test_entries_that_match_nothing_fail(self):
        self.add("Windows/Prefetch/Win11/LabVM/a.pf")
        self.describe({"LabVN": LAB}, {"Windows/Prefetch/Win12": {"source": "x"}})
        code, out = self.run_main("check")
        self.assertEqual(code, 1)
        self.assertIn("LabVN: no samples", out)
        self.assertIn("Win12: no samples", out)

    def test_same_as_must_exist(self):
        self.add("Windows/LNK/a.lnk")
        self.describe({}, {"Windows/LNK": {"same_as": "Nobody"}})
        self.assertIn('"Nobody" is not in', self.run_main("check")[1])

    def test_unreadable_sources_fail(self):
        for text in ("{", "[]", '{"sources": {}}'):
            with self.subTest(text):
                self.add(catalog.SOURCES, text)
                self.assertEqual(self.run_main("check")[0], 1)

    def test_old_catalog_is_only_a_note(self):
        self.add("Windows/Prefetch/Win11/NewVM/a.pf")
        code, out = self.run_main("check")
        self.assertEqual(code, 0)
        self.assertIn("out of date", out)
        self.run_main("build")
        self.assertNotIn("out of date", self.run_main("check")[1])

    def test_links_work_with_unusual_folder_names(self):
        self.add("Windows/$Recycle.Bin/Win7/It's 100% (new) #1/$I1.txt")
        self.add("Windows/README.md")
        self.add("Windows/$Recycle.Bin/README.md")
        self.add("README.md")
        row = self.rows()["Windows/$Recycle.Bin/Win7/It's 100% (new) #1"]
        self.assertEqual(row["link"], catalog.MUSEUM + "Windows/%24Recycle.Bin/Win7/It%27s%20100%25%20%28new%29%20%231")
        self.assertEqual(check_readmes.check_local(self.root)[1], [])
        (self.root / "Windows" / "$Recycle.Bin" / "Win7").rename(self.root / "Windows" / "$Recycle.Bin" / "Win8")
        self.assertEqual(len(check_readmes.check_local(self.root)[1]), 1)

    def test_page_shows_text_as_written(self):
        self.add("Windows/LNK/Win10/LabVM/a.lnk", "x" * 1500)
        self.describe({"LabVM": {"source": "A|B_c_ [d]", "source_url": "https://example.com/a_(b)"}})
        self.rows()
        page = (self.root / catalog.PAGE).read_text(encoding="utf-8")
        self.assertIn("## Windows\n", page)
        self.assertIn(r"| [`LNK/Win10/LabVM`](Windows/LNK/Win10/LabVM) | LNK | Windows 10 "
                      r"| [A\|B\_c\_ \[d\]](<https://example.com/a_(b)>) | 1 | 1.5 KB |", page)

    def test_sizes(self):
        self.assertEqual([catalog.size(n) for n in (0, 999, 1500, 25_000, 3_200_000, 4_000_000_000)],
                         ["0 bytes", "999 bytes", "1.5 KB", "25 KB", "3.2 MB", "4.0 GB"])

    def test_page_with_windows_line_endings_is_not_out_of_date(self):
        self.add("Windows/LNK/Win10/a.lnk")
        self.rows()
        page = self.root / catalog.PAGE
        page.write_bytes(page.read_bytes().replace(b"\n", b"\r\n"))
        self.assertNotIn("out of date", self.run_main("check")[1])

    def test_wrong_usage(self):
        self.assertEqual(self.run_main("other")[0], 2)


if __name__ == "__main__":
    unittest.main()
