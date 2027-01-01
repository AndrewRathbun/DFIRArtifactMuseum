import contextlib
import io
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).parent))
import build_page  # noqa: E402
import catalog  # noqa: E402
import check_samples  # noqa: E402
import sha256_lists  # noqa: E402


class BuildPageTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root, self.out = Path(temp.name) / "museum", Path(temp.name) / "out"
        self.add(catalog.SOURCES, '{"sources": {}, "folders": {}}')
        self.add("Windows/Prefetch/README.md", "# Prefetch")
        self.add("Windows/Prefetch/Win11/TestVM/Inner/a&b.pf", "12345")
        self.add("Windows/Prefetch/Win10/b.pf", "1")
        sha256_lists.write_list(self.root / "Windows" / "Prefetch")

    def add(self, name, text=""):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")

    def build(self, *extra):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = build_page.main([str(self.out), *extra], self.root)
        return code, out.getvalue()

    def samples(self):
        return json.loads((self.out / "samples.json").read_text(encoding="utf-8"))["samples"]

    def test_every_sample_has_its_size_and_hash(self):
        self.assertEqual(self.build()[0], 0)
        rows = {r["folder"]: r for r in self.samples()}
        row = rows["Windows/Prefetch/Win11/TestVM"]
        self.assertEqual(row["contents"], [
            ["Inner/a&b.pf", 5, "5994471abb01112afcc18159f6cc74b4f511b99806da59b3caf5a9c173cacfc5"]])
        self.assertEqual((row["readme"], row["title"], row["os_version"]),
                         ("Windows/Prefetch/README.md", "Prefetch", "Windows 11"))
        self.assertEqual(rows["Windows/Prefetch/Win10"]["contents"][0][:2], ["b.pf", 1])

    # Other tools rely on these. If one is removed, renamed, or changes its type or meaning, change VERSION too
    FIELDS = {1: {
        "file": {"version": int, "samples": list},
        "entry": {"folder": str, "os": str, "title": str, "artifact": str, "os_version": str, "source": str,
                  "source_url": str, "collected": str, "collected_with": str, "permission": str, "files": int,
                  "bytes": int, "link": str, "readme": str, "contents": list, "tools": list, "added": list},
        "tool": {"name": str, "url": str, "runs": list, "status": str, "note": str}}}

    def test_samples_json_keeps_the_fields_of_its_version(self):
        with mock.patch.object(build_page, "dates_added", return_value={"Windows/Prefetch/Win10/b.pf": "2024-01-01"}):
            self.tools({"Windows/Prefetch": ["PECmd", {"tool": "Other", "note": "x"}]})
        data = json.loads((self.out / "samples.json").read_text(encoding="utf-8"))
        self.assertEqual(data["version"], build_page.VERSION)
        fields = self.FIELDS[build_page.VERSION]
        entry = next(x for x in data["samples"] if x["folder"] == "Windows/Prefetch/Win10")
        tool = next(x for x in entry["tools"] if x["name"] == "Other")
        for name, found in (("file", data), ("entry", entry), ("tool", tool)):
            for field, kind in fields[name].items():
                with self.subTest(name, field=field):
                    self.assertIs(type(found.get(field)), kind)
        self.assertEqual([[type(x) for x in file] for file in entry["contents"]], [[str, int, str]])
        self.assertEqual(entry["added"], [["2024-01-01", 1]])

        # The guide has the same fields, and any new ones
        guide = (Path(build_page.__file__).parent / "samples-json.md").read_text(encoding="utf-8")
        self.assertIn(f"The version of this format, now {build_page.VERSION} |", guide)
        tables = [re.findall(r"^\| `(\w+)` \| (\w+) \|", part, re.M) for part in guide.split("| Field |")[1:]]
        self.assertEqual(len(tables), len(fields))
        kinds = {int: "number", str: "text", list: "list"}
        for name, found, table in zip(fields, (data, entry, tool), tables):
            self.assertEqual(dict(table), {field: kinds[type(value)] for field, value in found.items()}, name)

    def test_one_file_holds_the_same_data(self):
        self.add(catalog.SOURCES, json.dumps({"sources": {"TestVM": {"source": "</script><b>"}}, "folders": {}}))
        self.build()
        self.assertEqual(self.build("--one-file")[0], 0)
        page = (self.out / "index.html").read_text(encoding="utf-8")
        data = re.search(r'<script type="application/json" id="data">(.*?)</script>', page, re.S)[1]
        self.assertEqual(json.loads(data), json.loads((self.out / "samples.json").read_text(encoding="utf-8")))

    def add_archives(self):
        folder = self.root / "Windows/Prefetch/Win10"
        with zipfile.ZipFile(folder / "a.zip", "w") as archive:
            archive.writestr("in/CMD.EXE-1.pf", "x")
            archive.writestr("</script>.pf", "x")
            archive.writestr("empty/", "")
        (folder / "bad.zip").write_bytes(b"PK\x03\x04 not a zip")
        (folder / "fake.7z").write_bytes(b"something else")
        return folder

    def inside(self):
        return json.loads((self.out / "inside.json").read_text(encoding="utf-8"))

    def test_names_inside_archives(self):
        self.add_archives()
        sha256_lists.write_list(self.root / "Windows" / "Prefetch")
        code, out = self.build()
        self.assertEqual(code, 0)
        self.assertEqual(self.inside(), {"Windows/Prefetch/Win10/a.zip": ["in/CMD.EXE-1.pf", "</script>.pf"]})
        self.assertRegex(out, "NOT LISTED +Windows/Prefetch/Win10/bad.zip")
        self.assertRegex(out, "NOT LISTED +Windows/Prefetch/Win10/fake.7z")
        self.assertIn("1 archives listed, 2 not listed", out)
        self.build("--one-file")
        page = (self.out / "index.html").read_text(encoding="utf-8")
        packed = re.search(r'<script type="application/json" id="packed">(.*?)</script>', page, re.S)[1]
        self.assertEqual(json.loads(packed), self.inside())

    @unittest.skipUnless(check_samples.find_7zip(), "7-Zip is not installed")
    def test_names_inside_7z(self):
        folder = self.root / "Windows/Prefetch/Win10"
        with tempfile.TemporaryDirectory() as temp:
            Path(temp, "in").mkdir()
            Path(temp, "in", "é.pf").write_text("x", encoding="utf-8")
            subprocess.run([check_samples.find_7zip(), "a", str(folder / "a.7z"), "in"], cwd=temp, check=True,
                           stdout=subprocess.DEVNULL)
        sha256_lists.write_list(self.root / "Windows" / "Prefetch")
        self.assertEqual(self.build()[0], 0)
        self.assertEqual(self.inside(), {"Windows/Prefetch/Win10/a.7z": ["in/é.pf"]})
        with mock.patch.object(check_samples, "find_7zip", return_value=None):
            code, out = self.build()
        self.assertEqual((code, self.inside()), (0, {}))
        self.assertRegex(out, "NOT LISTED +Windows/Prefetch/Win10/a.7z")

    def commit(self, day, *files, moved=()):
        """Commit some files, on a date, with new text in them."""
        for name in files:
            self.add(name, f"{name} {day}")
        for old, new in moved:
            (self.root / new).parent.mkdir(parents=True, exist_ok=True)
            (self.root / old).rename(self.root / new)
        when = f"{day}T23:30:00-02:00"  # already the next day in UTC
        env = {**os.environ, "GIT_AUTHOR_DATE": "2001-01-01T00:00:00Z", "GIT_COMMITTER_DATE": when}
        for args in (["add", "."], ["commit", "-q", "--allow-empty", "-m", "x"]):
            subprocess.run(["git", "-c", "user.name=x", "-c", "user.email=x@example.com", "-c", "core.autocrlf=false",
                            "-c", "commit.gpgsign=false", *args], cwd=self.root, env=env, check=True,
                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    def added(self):
        sha256_lists.write_list(self.root / "Windows" / "Prefetch")
        code, out = self.build()
        self.assertEqual(code, 0)
        rows = self.samples()
        return {r["folder"].replace("Windows/Prefetch/", ""): r["added"] for r in rows}, out

    @unittest.skipUnless(shutil.which("git"), "Git is not installed")
    def test_dates_when_samples_were_added(self):
        subprocess.run(["git", "init", "-q"], cwd=self.root, check=True)
        prefetch = "Windows/Prefetch/"
        self.commit("2020-01-01")
        self.commit("2021-01-01", prefetch + "Win10/é b.pf", prefetch + "Win10/c.pf")
        # A changed file and a moved file keep their dates
        self.commit("2022-01-01", prefetch + "Win10/b.pf",
                    moved=[(prefetch + "Win11/TestVM/Inner/a&b.pf", prefetch + "Win11/OtherVM/a&b.pf")])
        added, out = self.added()
        self.assertEqual(added, {"Win10": [["2021-01-02", 2], ["2020-01-02", 1]], "Win11/OtherVM": [["2020-01-02", 1]]})
        self.assertIn("4 samples with a date", out)
        # A copy of an older file is new, and a file that is not committed has no date
        self.add(prefetch + "Win7/copy.pf", (self.root / prefetch / "Win10/c.pf").read_text(encoding="utf-8"))
        self.commit("2023-01-01")
        self.add(prefetch + "Win8/later.pf", "x")
        added, _ = self.added()
        self.assertEqual((added["Win7"], added["Win8"]), ([["2023-01-02", 1]], []))

    @unittest.skipUnless(shutil.which("git"), "Git is not installed")
    def test_no_dates_without_the_full_history(self):
        self.assertEqual(self.added()[0], {"Win10": [], "Win11/TestVM": []})
        subprocess.run(["git", "init", "-q"], cwd=self.root, check=True)
        self.commit("2020-01-01")
        self.commit("2021-01-01")
        self.assertEqual(self.added()[0]["Win10"], [["2020-01-02", 1]])
        full, self.root = self.root, self.root.parent / "shallow"
        subprocess.run(["git", "clone", "-q", "--depth", "1", full.as_uri(), str(self.root)], check=True)
        self.assertEqual(self.added()[0]["Win10"], [])

    def test_wanted_samples(self):
        self.assertEqual(self.build()[0], 0)
        self.assertEqual(json.loads((self.out / "wanted.json").read_text(encoding="utf-8")), [])
        wanted = [{"artifact": "</script>", "versions": ["Windows 11"], "details": "x", "issue": 1}]
        self.add(build_page.WANTED, json.dumps(wanted))
        self.assertEqual(self.build()[0], 0)
        self.assertEqual(json.loads((self.out / "wanted.json").read_text(encoding="utf-8")), wanted)
        self.build("--one-file")
        page = (self.out / "index.html").read_text(encoding="utf-8")
        asked = re.search(r'<script type="application/json" id="asked">(.*?)</script>', page, re.S)[1]
        self.assertEqual(json.loads(asked), wanted)

    def test_mistakes_in_the_wanted_list_write_nothing(self):
        good = {"artifact": "a", "versions": ["b"], "details": "c", "issue": 1}
        for change in ({"versions": "b"}, {"versions": []}, {"versions": [1]}, {"artifact": " "}, {"details": None},
                       {"issue": "1"}, {"issue": True}, {"issue": 0}, {"other": "x"}):
            with self.subTest(change):
                self.add(build_page.WANTED, json.dumps([good, {**good, **change}]))
                code, out = self.build()
                self.assertEqual(code, 1)
                self.assertIn("entry 2 needs", out)
        for text in ("{", "{}", '["a"]'):
            with self.subTest(text):
                self.add(build_page.WANTED, text)
                self.assertEqual(self.build()[0], 1)
        self.assertFalse(self.out.exists())

    def test_the_real_wanted_list_has_no_mistakes(self):
        wanted, problems = build_page.read_wanted(Path(__file__).parents[1])
        self.assertEqual(problems, [])
        self.assertTrue(all(len(json.dumps(entry)) < 1000 for entry in wanted))

    TOOLS = {"PECmd": {"url": "https://x.test/PECmd", "runs": ["command line"]},
             "Other": {"url": "https://x.test/Other", "runs": ["desktop app", "web interface"], "status": "alpha"}}

    def tools(self, folders, none=(), tools=None):
        """Build with a list of tools. Returns the exit code, what was printed, and the tools of each folder."""
        self.add(build_page.PARSERS, json.dumps({"tools": tools or self.TOOLS, "folders": folders, "none": none}))
        code, out = self.build()
        rows = self.samples() if code == 0 else []
        return code, out, {r["folder"]: [x["name"] for x in r["tools"]] for r in rows}

    def test_tools_come_from_the_nearest_folder(self):
        code, out, found = self.tools({"Windows/Prefetch": ["PECmd"], "Windows/Prefetch/Win11": [
            "Other", {"tool": "PECmd", "note": "</script>"}]})
        self.assertEqual(found, {"Windows/Prefetch/Win10": ["PECmd"],
                                 "Windows/Prefetch/Win11/TestVM": ["Other", "PECmd"]})
        self.assertIn("2 folders with tools", out)
        rows = self.samples()
        self.assertEqual(next(r for r in rows if "Win11" in r["folder"])["tools"], [
            {"name": "Other", **self.TOOLS["Other"]},
            {"name": "PECmd", **self.TOOLS["PECmd"], "note": "</script>"}])

    def test_a_folder_without_tools(self):
        self.add("Windows/Prefetch/Win10/TestVM/c.pf", "3")
        sha256_lists.write_list(self.root / "Windows" / "Prefetch")
        only = {"Other": self.TOOLS["Other"]}
        found = self.tools({"Windows/Prefetch": ["Other"]}, ["Windows/Prefetch/Win10"], only)[2]
        self.assertEqual(found, {"Windows/Prefetch/Win10": [], "Windows/Prefetch/Win10/TestVM": ["Other"],
                                 "Windows/Prefetch/Win11/TestVM": ["Other"]})

    def test_tools_are_optional(self):
        self.assertEqual(self.build()[0], 0)
        self.assertEqual({len(r["tools"]) for r in self.samples()}, {0})

    def test_mistakes_in_the_tools_write_nothing(self):
        both = {"Windows/Prefetch": ["PECmd", "Other"]}
        changed = [{"url": "http://x.test"}, {"url": 1}, {"runs": []}, {"runs": ["phone"]}, {"status": "good"}, {"other": 1}]
        cases = [(both, (), {**self.TOOLS, "PECmd": {**self.TOOLS["PECmd"], **c}}, "PECmd") for c in changed]
        cases += [({"Windows/Prefetch": ["PECmd"]}, (), None, "Other is not used"),
                  ({"Windows/Prefetch": ["PECmd", "Other", "Gone"]}, (), None, "Gone is not under tools"),
                  ({**both, "Windows/Prefetch/Win1": ["PECmd"]}, (), None, "Windows/Prefetch/Win1 has no samples"),
                  ({**both, "Windows/Prefetch/Win10": []}, (), None, "Windows/Prefetch/Win10 needs a list"),
                  ({"Windows/Prefetch": ["Other", {"tool": "PECmd", "note": 1}]}, (), None, "needs a list"),
                  (both, ["Windows/Prefetch"], None, "Windows/Prefetch has no samples")]
        for folders, none, tools, expected in cases:
            with self.subTest(expected, tools=tools):
                code, out, _ = self.tools(folders, none, tools)
                self.assertEqual(code, 1)
                self.assertRegex(out, f"{build_page.PARSERS}: .*{re.escape(expected)}|{build_page.PARSERS}: TypeError")
        for text in ("{", "[]", "{}", '{"tools": [], "folders": {}, "none": []}'):
            with self.subTest(text):
                self.add(build_page.PARSERS, text)
                self.assertEqual(self.build()[0], 1)
        self.assertFalse(self.out.exists())

    def test_the_page_has_words_for_every_kind_of_tool(self):
        page = build_page.PAGE.read_text(encoding="utf-8")
        for kind in build_page.RUNS:
            key = re.search(f"'{kind}':'(\\w+)'", page)[1]
            self.assertIn(f'"{key}":', page)

    def test_the_page_fills_in_fields_that_the_form_has(self):
        form = Path(__file__).parents[1] / ".github" / "ISSUE_TEMPLATE" / "sample.yml"
        ids = set(re.findall(r"^    id: (\w+)$", form.read_text(encoding="utf-8"), re.M))
        page = build_page.PAGE.read_text(encoding="utf-8")
        self.assertIn("template:'sample.yml'", page)
        call = re.search(r"offer\(t\('offer'\),\{(.*?)\},`", page)[1]
        used = set(re.findall(r"\b(title|artifact|version|notes)\b(?=[:,])", call))
        self.assertEqual(used, {"title", "artifact", "version", "notes"})
        self.assertLessEqual(used - {"title"}, ids)

    def test_missing_hash_or_file_writes_nothing(self):
        self.add("Windows/Prefetch/Win10/new.pf", "2")
        code, out = self.build()
        self.assertEqual(code, 1)
        self.assertIn("new.pf: no hash", out)
        (self.root / "Windows/Prefetch/Win10/new.pf").unlink()
        (self.root / "Windows/Prefetch/Win10/b.pf").unlink()
        code, out = self.build()
        self.assertEqual(code, 1)
        self.assertIn("b.pf: listed, but the file does not exist", out)
        self.assertFalse(self.out.exists())

    def test_missing_list_fails(self):
        self.add("Linux/AuthLog/auth.log", "x")
        self.assertIn("Linux/AuthLog: no SHA256SUMS.txt", self.build()[1])

    def test_every_language_has_the_same_words(self):
        page = build_page.PAGE.read_text(encoding="utf-8")
        words = json.loads(re.search(r'id="words">(.*?)</script>', page, re.S)[1])
        blanks = {lang: {key: sorted(set(re.findall(r"{\w+}", json.dumps(text)))) for key, text in entries.items()}
                  for lang, entries in words.items()}
        for lang in words:
            with self.subTest(lang):
                self.assertEqual(blanks[lang], blanks["en"])
                self.assertTrue(all(words[lang].values()))
        used = set(re.findall(r'data-t="(\w+)"', page)) | set(re.findall(r"\bt\('(\w+)'", page))
        self.assertEqual(used - set(words["en"]), set())

    def test_language_menu_can_be_read_in_light_mode(self):
        # The menu is inside the dark bar, where the text of the buttons is white
        page = build_page.PAGE.read_text(encoding="utf-8")
        rule = re.search(r"^#languages button\{([^}]*)\}", page, re.M).group(1)
        self.assertIn("color:inherit", rule.split(";"))
        self.assertRegex(page, r"#languages :focus-visible\{outline-color:var\(--rose\)\}")

    def test_spoken_names_start_with_the_text_that_is_shown(self):
        # People who use voice control say the text they can see
        page = build_page.PAGE.read_text(encoding="utf-8")
        for key in ("openFolder", "offer"):
            self.assertIn("`${t('" + key + "')}: ${", page)
        words = json.loads(re.search(r'id="words">(.*?)</script>', page, re.S).group(1))
        for language, texts in words.items():
            for key in ("copyHash", "copyCommand"):
                with self.subTest(language=language, key=key):
                    self.assertIn(texts["copy"].lower(), texts[key].lower())

    def test_link_preview_is_complete(self):
        page = build_page.PAGE.read_text(encoding="utf-8")
        tags = dict(re.findall(r'<meta property="og:([\w:]+)" content="([^"]+)">', page))
        self.assertLessEqual({"title", "description", "type", "url", "image", "image:alt"}, set(tags))
        # Sites that show a preview need full addresses
        self.assertTrue(tags["url"].startswith("https://") and tags["image"].startswith("https://"))

    def test_wrong_usage(self):
        self.assertEqual(self.build("--other")[0], 2)

    def test_files_and_folders_show_their_exact_size(self):
        page = build_page.PAGE.read_text(encoding="utf-8")
        self.assertIn("exactSize(bytes)", page)
        self.assertIn("exactSize(row.bytes)", page)
        self.assertRegex(page, r"function exactSize\(n\)\{\s+const parts=[^\n]*unit:'byte'[^\n]*\s+\['KB','MB','GB'\][^\n]*n/1024")
        self.assertIn("size>=(unit==='GB'?.1:1)", page)
        self.assertRegex(page, r"@media\(max-width:760px\)\{\.meta \.size span:not\(:last-child\)")  # shorter on a phone


if __name__ == "__main__":
    unittest.main()
