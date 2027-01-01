"""Tests of the app with a small made-up museum in a local Git repository. Nothing is downloaded from the internet."""
import csv
import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile
import threading
import time
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).parent))
import museum_app as app  # noqa: E402

PARENT, CHILD = "Windows/Registry/Win10", "Windows/Registry/Win10/TestVM"
TEXT = b"first line\r\nsecond line\n"  # Git must not change the line endings
FILES = {f"{PARENT}/SOFTWARE": b"\x00\x01software", f"{CHILD}/SYSTEM": b"system" * 50, f"{CHILD}/Inner folder/a&b.txt": TEXT,
         "iOS/Photos/iOS15/Photos.sqlite": b"photos"}


def digest(content):
    return hashlib.sha256(content).hexdigest()


class Museum(unittest.TestCase):
    """Sets up the museum and a folder to save in."""
    copy = None

    def setUp(self):
        temp = tempfile.mkdtemp(prefix="museum app ")
        self.addCleanup(app.remove_folder, temp)
        self.museum, self.save = Path(temp) / "museum", Path(temp) / "My samples"
        self.url, self.files, self.log = self.museum.as_uri(), dict(FILES), []
        if not Museum.copy:  # made once, then copied for each test
            Museum.copy = Path(tempfile.mkdtemp(prefix="museum copy ")) / "museum"
            unittest.addModuleCleanup(app.remove_folder, Museum.copy.parent)
            self.museum.mkdir()
            self.git("init", "-q", "-b", "main")
            self.git("config", "uploadpack.allowFilter", "true")
            self.git("config", "uploadpack.allowAnySHA1InWant", "true")
            self.publish()
            shutil.copytree(self.museum, Museum.copy)
        else:
            shutil.copytree(Museum.copy, self.museum)

    def git(self, *args):
        who = ["-c", "user.name=Test", "-c", "user.email=test@example.com", "-c", "core.autocrlf=false", "-c", "commit.gpgsign=false"]
        subprocess.run(["git", *who, *args], cwd=self.museum, check=True, capture_output=True)

    def publish(self, wrong=()):
        """Save self.files as the newest version of the museum. The hash list is wrong for the files in wrong."""
        for child in self.museum.iterdir():
            if child.name != ".git":
                shutil.rmtree(child)
        lists = {}
        for name, content in self.files.items():
            path = self.museum / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(content)
            top, rest = "/".join(name.split("/")[:2]), name.split("/", 2)[2]
            lists.setdefault(top, []).append(f"{digest(b'other' if name in wrong else content)} *{rest}\n")
        for top, lines in lists.items():
            (self.museum / top / app.LIST).write_bytes("".join(lines).encode())
        self.git("add", ".")
        self.git("commit", "-q", "--allow-empty", "-m", "museum")

    def samples(self):
        """What samples.json would say, with each file in the deepest folder that is a sample."""
        found = {}
        for name, content in self.files.items():
            folder = next(f for f in (CHILD, PARENT, "iOS/Photos/iOS15") if name.startswith(f + "/"))
            found.setdefault(folder, []).append([name[len(folder) + 1:], len(content), digest(content)])
        return [{"folder": f, "os": f.split("/")[0], "title": f.split("/")[1], "artifact": f.split("/")[1], "os_version": f.split("/")[2], "source": "Test source",
                 "source_url": "unknown", "collected": "unknown", "collected_with": "unknown", "permission": "Made for the tests", "files": len(c),
                 "bytes": sum(x[1] for x in c), "contents": c, "tools": [{"name": "Test tool"}]} for f, c in sorted(found.items())]

    def download(self, *folders, **options):
        samples = [s for s in self.samples() if s["folder"] in folders]
        self.job = app.Download(samples, self.save, log=self.log.append, url=self.url, **options)
        return {f"{r.sample['folder']}/{r.path}": r for r in self.job.run()}

    def saved(self):
        return sorted(p.relative_to(self.save).as_posix() for p in self.save.rglob("*") if p.is_file())

    def statuses(self, results):
        return {name: r.status for name, r in results.items()}


class DownloadTest(Museum):
    def test_saves_only_the_chosen_sample_with_the_exact_bytes(self):
        results = self.download(CHILD)
        self.assertEqual(set(self.statuses(results).values()), {app.MATCH})
        self.assertEqual(self.saved(), [f"{CHILD}/Inner folder/a&b.txt", f"{CHILD}/SYSTEM", app.RECORD])
        self.assertEqual((self.save / CHILD / "Inner folder" / "a&b.txt").read_bytes(), TEXT)

    def test_a_sample_does_not_bring_the_samples_inside_its_folder(self):
        self.download(PARENT)
        self.assertEqual(self.saved(), [f"{PARENT}/SOFTWARE", app.RECORD])

    def test_line_ending_settings_change_nothing(self):
        config = Path(self.save.parent) / "gitconfig"
        config.write_text("[core]\n\tautocrlf = true\n", encoding="utf-8")
        with mock.patch.dict(os.environ, {"HOME": str(config.parent), "XDG_CONFIG_HOME": str(config.parent)}):
            shutil.copy(config, config.parent / ".gitconfig")
            self.assertEqual(set(self.statuses(self.download(CHILD)).values()), {app.MATCH})

    def test_the_record_says_where_each_file_came_from(self):
        self.download(CHILD)
        entry = app.read_record(self.save)[CHILD]
        self.assertEqual(entry["files"]["SYSTEM"], digest(FILES[f"{CHILD}/SYSTEM"]))
        self.assertRegex(entry["commit"], "^[0-9a-f]{40}$")
        self.assertEqual(entry["permission"], "Made for the tests")

    def test_a_file_the_person_changed_is_left_alone(self):
        self.download(CHILD)
        path = self.save / CHILD / "SYSTEM"
        path.write_bytes(b"mine")
        results = self.download(CHILD)
        self.assertEqual(results[f"{CHILD}/SYSTEM"].status, app.DIFFERENT)
        self.assertEqual(results[f"{CHILD}/SYSTEM"].actual, digest(b"mine"))
        self.assertEqual(path.read_bytes(), b"mine")

    def test_a_file_that_was_there_before_is_left_alone(self):
        path = self.save / CHILD / "SYSTEM"
        path.parent.mkdir(parents=True)
        path.write_bytes(b"from somewhere else")
        self.assertEqual(self.download(CHILD)[f"{CHILD}/SYSTEM"].status, app.DIFFERENT)
        self.assertEqual(path.read_bytes(), b"from somewhere else")

    def test_replacing_a_changed_file_keeps_the_persons_copy(self):
        self.download(CHILD)
        path = self.save / CHILD / "SYSTEM"
        for number in (b"one", b"two"):
            path.write_bytes(number)
            results = self.download(CHILD, replace=[f"{CHILD}/SYSTEM"])
            self.assertEqual(results[f"{CHILD}/SYSTEM"].status, app.MATCH)
        self.assertEqual(Path(f"{path}.old").read_bytes(), b"one")
        self.assertEqual(Path(f"{path}.old2").read_bytes(), b"two")

    def test_replacing_a_file_that_matches_makes_no_copy(self):
        self.download(CHILD)
        self.download(CHILD, replace=[f"{CHILD}/SYSTEM"])
        self.assertFalse((self.save / CHILD / "SYSTEM.old").exists())

    def test_a_full_disk_does_not_hide_the_results(self):
        with mock.patch.object(app, "write_record", side_effect=OSError(28, "No space left on device")):
            results = self.download(CHILD)
        self.assertEqual(set(self.statuses(results).values()), {app.MATCH})
        self.assertIn("No space left", self.job.stopped)

    def test_a_file_that_changed_in_the_museum_is_updated(self):
        self.download(CHILD)
        self.files[f"{CHILD}/SYSTEM"] = b"newer"
        self.publish()
        self.assertEqual(self.download(CHILD)[f"{CHILD}/SYSTEM"].status, app.MATCH)
        self.assertEqual((self.save / CHILD / "SYSTEM").read_bytes(), b"newer")
        self.assertFalse((self.save / CHILD / "SYSTEM.old").exists())

    def test_a_missing_file_is_downloaded_again_and_the_others_are_not(self):
        self.download(CHILD)
        (self.save / CHILD / "SYSTEM").unlink()
        self.log.clear()
        self.assertEqual(set(self.statuses(self.download(CHILD)).values()), {app.MATCH})
        self.assertEqual([line for line in self.log if line.startswith("Saved")], [f"Saved {CHILD}/SYSTEM"])

    def test_a_file_that_does_not_match_the_museums_list_is_not_saved(self):
        self.publish(wrong=[f"{CHILD}/SYSTEM"])
        results = self.download(CHILD)
        self.assertEqual(results[f"{CHILD}/SYSTEM"].status, app.NOT_SAVED)
        self.assertEqual(results[f"{CHILD}/Inner folder/a&b.txt"].status, app.MATCH)
        self.assertFalse((self.save / CHILD / "SYSTEM").exists())

    def test_a_file_that_left_the_museum_is_reported(self):
        samples = self.samples()
        del self.files[f"{CHILD}/SYSTEM"]
        self.publish()
        with mock.patch.object(self, "samples", return_value=samples):
            self.assertEqual(self.download(CHILD)[f"{CHILD}/SYSTEM"].status, app.MISSING)

    def test_a_file_that_vanishes_after_it_was_saved_is_reported(self):
        place = app.Download.place

        def vanish(job, item, *rest):  # as an antivirus would
            place(job, item, *rest)
            if item[1] == "SYSTEM":
                (self.save / item[3]).unlink()
        with mock.patch.object(app.Download, "place", vanish):
            result = self.download(CHILD)[f"{CHILD}/SYSTEM"]
        self.assertEqual(result.status, app.MISSING)
        self.assertIn("antivirus", result.note)

    def test_damage_on_the_disk_is_found(self):
        place = app.Download.place

        def damage(job, item, *rest):
            place(job, item, *rest)
            (self.save / item[3]).write_bytes(b"damaged")
        with mock.patch.object(app.Download, "place", damage):
            self.assertEqual(set(self.statuses(self.download(CHILD)).values()), {app.DIFFERENT})

    def test_stopping_keeps_the_finished_files(self):
        cancel, place = threading.Event(), app.Download.place

        def stop_after_one(job, *rest):
            place(job, *rest)
            cancel.set()
        with mock.patch.object(app.Download, "place", stop_after_one):
            results = self.download(CHILD, PARENT, cancel=cancel)
        self.assertEqual(sorted(self.statuses(results).values()), [app.MATCH, app.MISSING, app.MISSING])
        self.assertTrue(self.job.stopped)
        self.assertEqual(len(self.saved()), 2)
        self.assertEqual(set(self.statuses(self.download(CHILD, PARENT)).values()), {app.MATCH})

    def test_losing_the_connection_keeps_the_finished_files(self):
        fetch, calls = app.Git.fetch, []

        def lose(git, blobs, progress=None):
            calls.append(blobs)
            if len(calls) == 3:  # the hash lists, the first file, then this
                raise app.Problem("The connection was lost.")
            fetch(git, blobs, progress)
        with mock.patch.object(app.Git, "fetch", lose), mock.patch.object(app, "BATCH_FILES", 1):
            results = self.download(CHILD)
        self.assertEqual(sorted(self.statuses(results).values()), [app.MATCH, app.MISSING])
        self.assertEqual(self.job.stopped, "The connection was lost.")

    def test_nothing_temporary_is_left(self):
        self.download(CHILD)
        with self.assertRaises(app.Problem):
            app.Download(self.samples(), self.save, url=(self.museum.parent / "nothing").as_uri()).run()
        self.assertEqual(sorted(p.name for p in self.save.iterdir()), ["Windows", app.RECORD])

    def test_names_that_windows_cannot_save_are_reported(self):
        for name in ("../../outside.txt", "C:/outside.txt", "con.txt", "ends with a dot."):
            sample = {**self.samples()[0], "contents": [[name, 1, "0" * 64]]}
            result = app.Download([sample], self.save, url=self.url).run()[0]
            self.assertEqual(result.status, app.NOT_SAVED, name)
        self.assertEqual(self.saved(), [])
        for name in ("Windows/$Recycle.Bin/Win10/a", ".hidden/Ü 1.txt", "Offline Files/x"):
            self.assertTrue(app.safe_path(name), name)

    def test_long_paths(self):
        name = f"{CHILD}/a long folder name inside the sample that makes/the whole path too long for old programs/and a long file name.txt"
        self.files[name] = b"deep"
        self.publish()
        self.save = self.save / ("long name " * 20)[:app.LONGEST_FOLDER - 1 - len(str(self.save))].replace(" ", "-")
        self.assertEqual(len(str(self.save)), app.LONGEST_FOLDER)
        self.assertGreater(len(str(self.save / name)), 260)
        self.assertEqual(self.download(CHILD)[name].status, app.MATCH)

    def test_a_link_out_of_the_folder_is_not_used(self):
        outside = self.save.parent / "outside"
        outside.mkdir()
        (self.save / "Windows").mkdir(parents=True)
        link = self.save / "Windows" / "Registry"
        if os.name == "nt":
            subprocess.run(["cmd", "/c", "mklink", "/J", str(link), str(outside)], check=True, capture_output=True)
        else:
            link.symlink_to(outside)
        self.assertEqual(set(self.statuses(self.download(CHILD)).values()), {app.NOT_SAVED})
        self.assertEqual(list(outside.iterdir()), [])
        link.rmdir() if os.name == "nt" else link.unlink()

    def test_a_record_that_cannot_be_read_is_not_replaced(self):
        self.save.mkdir()
        for text in ("not json", '{"version": 2, "samples": {}}', '{"version": 1, "samples": {"a": {}}}'):
            (self.save / app.RECORD).write_text(text, encoding="utf-8")
            with self.assertRaises(app.Problem):
                self.download(CHILD)
            self.assertEqual((self.save / app.RECORD).read_text(encoding="utf-8"), text)

    def test_the_report_lists_every_file(self):
        self.download(CHILD)
        (self.save / CHILD / "SYSTEM").write_bytes(b"mine")
        results = list(self.download(CHILD).values())
        path = self.save.parent / "report.csv"
        app.write_report(path, results, self.job.commit, "You stopped the download.")
        with open(path, encoding="utf-8-sig", newline="") as file:
            rows = list(csv.DictReader(file))
        self.assertEqual([r["Result"] for r in rows], [r.status for r in results] + ["Stopped early"])
        self.assertIn(digest(b"mine"), [r["Your SHA-256"] for r in rows])

    def test_compare_with_the_museum(self):
        self.download(CHILD, PARENT, "iOS/Photos/iOS15")
        (self.save / PARENT / "SOFTWARE").write_bytes(b"mine")
        self.files[f"{CHILD}/SYSTEM"] = b"newer"
        del self.files["iOS/Photos/iOS15/Photos.sqlite"]
        states = {row[0]: row[2] for row in app.compare(self.save, self.samples())}
        self.assertEqual(states, {CHILD: app.UPDATE, PARENT: app.CHANGED, "iOS/Photos/iOS15": app.GONE})
        self.files = dict(FILES)
        (self.save / PARENT / "SOFTWARE").unlink()
        states = {row[0]: row[2] for row in app.compare(self.save, self.samples())}
        self.assertEqual(states, {CHILD: app.CURRENT, PARENT: app.UPDATE, "iOS/Photos/iOS15": app.CURRENT})


class PartsTest(unittest.TestCase):
    def test_sizes(self):
        self.assertEqual(app.exact_size(0), "0 bytes")
        self.assertEqual(app.exact_size(1023), "1,023 bytes")
        self.assertEqual(app.exact_size(1048576), "1,048,576 bytes | 1,024.00 KB | 1.00 MB")
        self.assertEqual(app.exact_size(150000000), "150,000,000 bytes | 146,484.38 KB | 143.05 MB | 0.14 GB")
        self.assertEqual([app.size_text(n) for n in (1, 1024, 99 * 1024, 5 * 1024 ** 3)], ["1 byte", "1.00 KB", "99.00 KB", "5.00 GB"])

    def test_find_does_not_mix_the_names_of_different_files(self):
        sample = {"title": "LNK", "os": "Windows", "os_version": "Windows 10", "source": "Test", "folder": "Windows/LNK", "contents": [["prefetch.lnk", 1, ""], ["11.lnk", 1, ""]],
                  "tools": "not a list"}
        self.assertTrue(app.matches(app.words_of(sample), ["lnk", "10"]))
        self.assertTrue(app.matches(app.words_of(sample), ["prefetch", "lnk"]))
        self.assertFalse(app.matches(app.words_of(sample), ["prefetch", "11"]))

    def test_versions(self):
        self.assertTrue(app.newer("1.10", "1.9"))
        self.assertFalse(app.newer("1.0", "1.0"))
        self.assertFalse(app.newer("0.9", "1.0"))
        with mock.patch.object(app, "read_web", return_value=b'import os\nVERSION = "2.3"\n'):
            self.assertEqual(app.latest_version(), "2.3")
        source = Path(app.__file__).read_bytes()
        with mock.patch.object(app, "read_web", return_value=source):
            self.assertEqual(app.latest_version(), app.VERSION)

    def test_a_list_the_app_cannot_use(self):
        good = {"folder": "a/b", "os": "a", "title": "b", "os_version": "1", "source": "s", "permission": "p", "contents": [["f", 1, "0" * 64]]}
        self.assertEqual(app.read_samples(json.dumps({"version": 1, "samples": [good], "more": 1})), [good])
        for bad in ("<html>", "[]", '{"version": 1}', json.dumps({"version": 1, "samples": [{**good, "contents": [["f", 1, "short"]]}]})):
            with self.assertRaises(app.Problem):
                app.read_samples(bad)
        with self.assertRaisesRegex(app.Problem, "latest version"):
            app.read_samples('{"version": 2, "samples": []}')

    def test_no_connection(self):
        with mock.patch.object(app, "urlopen", side_effect=app.URLError("no")), self.assertRaisesRegex(app.Problem, "connection"):
            app.get_samples()
        self.assertIn("connection", app.Git.explain(["fatal: unable to access 'x': Could not resolve host: github.com"]))

    def test_git_is_missing_or_old(self):
        with mock.patch("shutil.which", return_value=None), mock.patch("os.path.isfile", return_value=False), self.assertRaisesRegex(app.Problem, "not found"):
            app.find_git()
        old = mock.Mock(stdout="git version 2.20.1")
        with mock.patch("subprocess.run", return_value=old), self.assertRaisesRegex(app.Problem, "too old"):
            app.find_git()

    def test_lists_of_samples(self):
        self.assertEqual(app.read_list("# a note\nWindows/LNK/Win10\n\n  iOS/Photos/iOS15 \n"), ["Windows/LNK/Win10", "iOS/Photos/iOS15"])


class WindowTest(Museum):
    """Goes through the steps in a real window. Skipped where there is no screen."""

    def setUp(self):
        super().setUp()
        try:
            self.root = app.tk.Tk()
        except (AttributeError, getattr(app.tk, "TclError", AttributeError)) as error:
            self.skipTest(f"no window: {error}")
        self.faults = []
        self.root.report_callback_exception = lambda *fault: self.faults.append(fault)
        self.version = app.VERSION
        self.window = app.App(self.root, self.save.parent / "settings.json", lambda: self.samples(), lambda: self.version, self.url)
        self.window.ask, self.said = lambda *_: True, []
        self.window.tell = lambda *text: self.said.append(text)
        self.wait(lambda: self.window.samples)
        self.window.folder.set(str(self.save))
        self.addCleanup(self.finish)

    def finish(self):
        try:
            self.root.update()
            self.root.destroy()
        except app.tk.TclError:
            pass  # the test closed it
        self.assertEqual(self.faults, [])

    def wait(self, ready):
        end = time.monotonic() + 30
        while not ready():
            self.assertLess(time.monotonic(), end, "timed out")
            self.root.update()
            time.sleep(0.01)

    def get(self, *folders):
        self.window.choose_folders(folders)
        self.window.show("save")
        self.assertFalse(self.window.go.instate(["disabled"]))
        self.window.go.invoke()
        self.wait(lambda: self.window.step == "results")

    def test_choose_download_and_check(self):
        window = self.window
        self.assertTrue(window.go.instate(["disabled"]))
        window.find.set("testvm")
        self.assertEqual(window.table.get_children(), (CHILD,))
        window.toggle(CHILD)
        self.assertIn("1 sample chosen, 2 files", window.footer["text"])
        self.assertEqual(window.table.set(CHILD, "Size"), app.exact_size(app.total(window.picked())))
        self.assertEqual(window.go["text"], "Next: Save folder")  # the same as the name of the step
        window.go.invoke()
        self.assertEqual(window.step, "save")
        window.go.invoke()
        self.wait(lambda: window.step == "results")
        self.assertEqual({r.status for r in window.results}, {app.MATCH})
        self.assertIn("MATCH", window.details.get("1.0", "end"))
        window.switch()
        self.assertEqual(len(window.table.get_children()), 2)

    def test_problems_come_first_and_can_be_fixed(self):
        self.get(CHILD)
        (self.save / CHILD / "SYSTEM").write_bytes(b"mine")
        self.get(CHILD)
        self.assertEqual(self.window.results[0].status, app.DIFFERENT)
        self.window.replace_different()
        self.wait(lambda: self.window.step == "results")
        self.assertEqual({r.status for r in self.window.results}, {app.MATCH})

    def test_download_is_off_until_the_folder_can_be_used(self):
        self.window.choose_folders([CHILD])
        for folder in ("", "no full path", str(self.save / ("x" * app.LONGEST_FOLDER)), str(self.museum / "iOS" / "Photos" / app.LIST)):
            self.window.folder.set(folder)
            self.window.show("save")
            self.assertTrue(self.window.go.instate(["disabled"]), folder)

    def test_updates(self):
        self.get(CHILD)
        self.files[f"{CHILD}/SYSTEM"] = b"newer"
        self.files[f"{PARENT}/NEW"] = b"new"
        self.publish()
        self.version = "99.0"
        self.window.settings["seen"] = [CHILD, "iOS/Photos/iOS15"]
        self.window.check_updates()
        self.wait(lambda: self.window.updates)
        self.assertEqual(self.window.new, {PARENT})
        self.assertEqual([s["folder"] for s in self.window.update_rows], [CHILD])
        self.window.update_samples()
        self.wait(lambda: self.window.step == "results")
        self.assertEqual((self.save / CHILD / "SYSTEM").read_bytes(), b"newer")
        self.window.show_new()
        self.assertEqual(self.window.table.get_children(), (PARENT,))

    def test_closing_during_a_download_stops_it_first(self):
        stopped = []

        def run(job):
            job.cancel.wait(20)
            stopped.append(job.cancel.is_set())
            return []
        self.window.choose_folders([CHILD])
        with mock.patch.object(app.Download, "run", run):
            self.window.start()
            self.window.ask = lambda *_: False
            self.window.close()
            self.assertFalse(self.window.cancel.is_set())
            self.window.ask = lambda *_: True
            self.window.close()
            with self.assertRaises(app.tk.TclError):
                self.wait(lambda: not self.root.winfo_exists())
        self.assertEqual(stopped, [True])

    def test_no_connection_can_be_tried_again(self):
        def fail():
            raise app.Problem("There is no connection.")
        window, get = self.window, self.window.get
        window.samples, window.get = [], fail
        window.load()
        self.wait(lambda: window.list_problem)
        self.assertTrue(window.go.instate(["disabled"]))
        window.get = get
        window.load()
        self.wait(lambda: window.samples)
        self.assertEqual(window.list_problem, "")

    def test_samples_in_a_list_that_are_not_in_the_museum_are_named(self):
        self.window.choose_folders([CHILD, "Windows/Nothing"])
        self.assertEqual(self.window.chosen, {CHILD})
        self.assertIn("Windows/Nothing", self.said[0][1])


if __name__ == "__main__":
    unittest.main()
