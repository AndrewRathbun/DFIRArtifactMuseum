"""Tests on made-up files only. No test uses the internet."""
import contextlib
import io
import tempfile
import unittest
from pathlib import Path

import check_readmes as c


class Readmes(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        for name in ("README.md", "Windows/README.md", "Windows/LNK/readme.md", "Windows/LNK/Win 10/a.lnk",
                     "Tools/x/y.py", ".github/x/y"):
            self.put(name)

    def put(self, name, text="text"):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")

    def local(self):
        return c.check_local(self.root)[1]

    def test_good_repository(self):
        self.put("Windows/LNK/readme.md", "[a](Win%2010/a.lnk) [b](../README.md#top) [c](#here) [d](/README.md) "
                                          "[e](<Win 10/a.lnk>) [f](Win%2010) [g](mailto:a@b.c) [h](../..)")
        self.assertEqual(self.local(), [])

    def test_missing_readmes(self):
        self.put("iOS/Photos/x/db")
        self.assertEqual(self.local(), ["NO README    iOS", "NO README    iOS/Photos"])

    def test_readme_in_a_deeper_folder_is_not_enough(self):
        self.put("Windows/SRUM/Win10/README.md")
        self.assertEqual(self.local(), ["NO README    Windows/SRUM"])

    def test_broken_links(self):
        self.put("Windows/README.md", "[a](gone.md) ![b](LNK/gone.png) <img src='gone.jpg'> [c](../../out.md)")
        self.assertEqual(self.local(), [f"BROKEN LINK  Windows/README.md: {x}" for x in
                                        ("gone.md", "LNK/gone.png", "../../out.md", "gone.jpg")])

    def test_upper_and_lower_case_matter(self):
        self.put("Windows/README.md", "[a](lnk/readme.md)")
        self.assertEqual(self.local(), ["BROKEN LINK  Windows/README.md: lnk/readme.md"])

    def test_code_is_ignored(self):
        self.put("Windows/README.md", "`[a](gone.md)`\n\n```\n[b](gone.md)\n```\n\n``x ` [c](gone.md)``")
        self.assertEqual(self.local(), [])

    def test_link_after_code_is_still_checked(self):
        self.put("Windows/README.md", "```\ncode\n```\n[a](gone.md) `x`")
        self.assertEqual(self.local(), ["BROKEN LINK  Windows/README.md: gone.md"])

    def test_finding_web_links(self):
        text = ('[a](https://x.test/A_(B)_c) [b](https://x.test/b "title") <https://x.test/c> '
                "see https://x.test/d. [https://x.test/e](https://x.test/e)")
        self.assertEqual(sorted(c.links(text)), ["https://x.test/A_(B)_c"] + [f"https://x.test/{x}" for x in "bcde"])

    def test_web_results(self):
        self.put("Windows/README.md", " ".join(f"https://x.test/{x}" for x in (200, 403, 404, 410, 503, "dns")))
        replies = {"https://x.test/dns": "URLError: no such site"}
        summary, problems, unchecked = c.check_web(self.root, lambda u: replies.get(u) or int(u.rsplit("/", 1)[1]))
        self.assertEqual([p.split()[2] for p in problems], ["https://x.test/404", "https://x.test/410"])
        self.assertEqual([u.split()[2] for u in unchecked],
                         ["https://x.test/403", "https://x.test/503", "https://x.test/dns"])

    def test_pages_that_need_a_sign_in_are_not_broken(self):
        self.put("Windows/README.md", "https://github.com/a/b/stargazers/ https://github.com/a/b/tree/watchers/x")
        _, problems, unchecked = c.check_web(self.root, lambda u: 404)
        self.assertEqual([len(problems), len(unchecked)], [1, 1])
        self.assertIn("stargazers", unchecked[0])

    def test_links_to_the_museum_use_the_files_here(self):
        github, raw = "https://github.com/AndrewRathbun/DFIRArtifactMuseum/", "https://raw.githubusercontent.com/"
        here = [github + "tree/main/Windows/LNK/Win%2010", github + "blob/main/README.md#top",
                raw + "AndrewRathbun/DFIRArtifactMuseum/main/Windows/README.md"]
        gone, asked = github + "tree/main/Windows/Gone", []
        self.put("Windows/README.md", " ".join([*here, gone, github + "issues/1"]))
        _, problems, unchecked = c.check_web(self.root, lambda u: asked.append(u) or 200)
        self.assertEqual([p.split()[2] for p in problems], [gone])
        self.assertEqual((unchecked, asked), ([], [github + "issues/1"]))

    def test_links_to_tools_are_checked(self):
        self.put(c.PARSERS, '{"tools": {"A": {"url": "https://x.test/gone"}, "B": {"url": "https://x.test/ok"}}}')
        _, problems, _ = c.check_web(self.root, lambda u: 404 if u.endswith("gone") else 200)
        self.assertEqual(problems, ["BROKEN LINK  https://x.test/gone (404) in Tools/parsers.json"])

    def test_a_bad_address_is_reported(self):
        self.assertIsInstance(c.status("http://[bad"), str)

    def test_exit_codes(self):
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(c.main([], self.root), 0)
            self.assertEqual(c.main(["--other"], self.root), 2)
            (self.root / "README.md").unlink()
            self.assertEqual(c.main([], self.root), 1)


if __name__ == "__main__":
    unittest.main()
