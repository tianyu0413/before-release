import io
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
import zipfile

SCRIPT = Path(__file__).resolve().parents[1] / "skills/before-release/scripts/audit.py"
HOME = "/" + "Users" + "/" + "fictional-user" + "/src/"
EMAIL = "fictional-user" + "@" + "example.invalid"


class TestAudit(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name).resolve()

    def audit(self, code, *args):
        result = subprocess.run([sys.executable, "-I", SCRIPT, *args], cwd=self.root,
                                capture_output=True, text=True)
        self.assertEqual(result.returncode, code, result.stderr + result.stdout[:300])
        self.assertNotIn("fictional-user", result.stdout + result.stderr)
        self.assertNotIn(str(self.root), result.stdout + result.stderr)
        return json.loads(result.stdout)

    def git(self, *args):
        env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
        env.update(GIT_CONFIG_NOSYSTEM="1", GIT_CONFIG_GLOBAL=os.devnull)
        return subprocess.check_output(["git", "-c", "core.hooksPath=/dev/null", *args],
                                       env=env, cwd=self.root, stderr=subprocess.DEVNULL)

    def test_binary_and_redaction(self):
        file = self.root / "fictional-user"
        file.write_bytes(b"\xcf\xfa\xed\xfe" + (b"\x00" + HOME.encode()) * 204)
        self.assertEqual(self.audit(1, "--artifact", file)["counts"]["home-path"], 204)
        file.write_bytes(EMAIL.encode("utf-16le"))
        self.assertIn("email", self.audit(1, "--artifact", file)["counts"])

    def test_boundary(self):
        file = self.root / "demo"
        file.write_text('"/home' + '/demo", "/work/demo"')
        # The first quoted path is now a valid standalone home directory.
        self.assertEqual(self.audit(1, "--artifact", file)["counts"], {"home-path": 1})

    def test_home_directory_and_json_slashes(self):
        f = self.root / "path"
        for value in (HOME.split("/src")[0], HOME.replace("/", r"\/"),
                      "/home" + "/fictional-user", r"C:" + r"\\Users\\fictional-user"):
            with self.subTest(kind="home"):
                f.write_text(json.dumps(value) if value.startswith("C:") else value)
                self.assertEqual(self.audit(1, "--artifact", f)["counts"]["home-path"], 1)

    def test_non_ascii_utf16(self):
        f = self.root / "encoded"
        for encoding in ("utf-16le", "utf-16be", "utf-16"):
            f.write_bytes(b"abc" + HOME.replace("fictional-user", "示例用户").encode(encoding))
            self.assertEqual(self.audit(1, "--artifact", f)["counts"]["home-path"], 1)

    @staticmethod
    def archive(name, data):
        buf = io.BytesIO()
        with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as z:
            z.writestr(name, data)
        return buf.getvalue()

    def test_deleted_archive_and_staged_archive(self):
        self.git("init", "-q")
        self.git("config", "user.name", "Demo")
        self.git("config", "user.email", "demo@users.noreply.github.com")
        f = self.root / "old.zip"
        f.write_bytes(self.archive("note.txt", EMAIL))
        self.git("add", "old.zip")
        self.git("commit", "-qm", "archive")
        self.git("rm", "-q", "old.zip")
        self.git("commit", "-qm", "remove")
        self.assertEqual(self.audit(1, "--repo", ".")["counts"], {"email": 1})
        f.write_bytes(self.archive("demo", HOME))
        self.git("add", "old.zip")
        f.write_bytes(self.archive("demo", "clean"))
        self.assertEqual(self.audit(1, "--repo", ".")["counts"], {"email": 1, "home-path": 1})

    def test_deleted_unsupported_archives(self):
        self.git("init", "-q")
        for name in ("old.tar.gz", "broken.zip"):
            (self.root / name).write_bytes(b"invalid")
        self.git("add", ".")
        self.git("-c", "user.name=Demo", "-c", "user.email=demo@users.noreply.github.com",
                 "commit", "-qm", "old archives")
        self.git("rm", "-q", "old.tar.gz", "broken.zip")
        counts = self.audit(2, "--repo", ".")["counts"]
        self.assertIn("incomplete:git-archive", counts)
        self.assertIn("incomplete:git-zip", counts)

    def test_nested_archive_budget(self):
        f = self.root / "demo.zip"
        data = self.archive("demo.txt", EMAIL)
        for i in range(3):
            data = self.archive("nested.zip", data)
            f.write_bytes(data)
            if i < 2:
                self.assertEqual(self.audit(1, "--artifact", f)["counts"], {"email": 1})
            else:
                self.assertIn("incomplete:archive-depth", self.audit(2, "--artifact", f)["counts"])

    def test_encrypted_member_flag(self):
        f = self.root / "demo.zip"
        data = bytearray(self.archive("demo", "nothing"))
        data[data.index(b"PK\x01\x02") + 8] |= 1
        f.write_bytes(data)
        self.assertIn("incomplete:encrypted", self.audit(2, "--artifact", f)["counts"])

    def test_media_needs_review(self):
        f = self.root / "preview.png"
        f.write_bytes(b"image")
        report = self.audit(2, "--artifact", f)
        self.assertEqual(report["summary"], {"matches": 0, "gaps": 1})
        self.assertIn("incomplete:visual-review", report["counts"])

    def test_shallow_clone(self):
        self.git("init", "-q")
        self.git("-c", "user.name=Demo", "-c", "user.email=demo@users.noreply.github.com",
                 "commit", "--allow-empty", "-qm", "start")
        self.git("clone", "-q", "--depth=1", self.root.as_uri(), "copy")
        self.assertIn("incomplete:shallow", self.audit(2, "--repo", "copy")["counts"])

    def test_archive(self):
        f = self.root / "archive.zip"
        with zipfile.ZipFile(f, "w", zipfile.ZIP_DEFLATED) as z:
            z.writestr("../outside", "ghp_" + "a" * 32)
            z.writestr("session/private.jsonl", EMAIL)
        counts = self.audit(1, "--artifact", f)["counts"]
        self.assertTrue({"email", "token", "sensitive-filename"} <= counts.keys())
        self.assertFalse((self.root.parent / "outside").exists())
        f.write_bytes(b"invalid")
        self.audit(2, "--artifact", f)

    def test_incomplete(self):
        self.audit(2, "--artifact", "missing")
        (self.root / "empty.dmg").touch()
        self.audit(2, "--artifact", "empty.dmg")
        (self.root / "link").symlink_to(self.root.parent)
        self.audit(2, "--artifact", "link")

    def test_nested_zip_and_redacted_output(self):
        with zipfile.ZipFile(self.root / "outer.zip", "w") as z:
            z.writestr("fictional-user/demo.zip", b"opaque")
            z.writestr("readme", EMAIL)
        counts = self.audit(2, "--artifact", "outer.zip")["counts"]
        self.assertIn("incomplete:zip", counts)
        self.assertIn("email", counts)

    def test_size_limit(self):
        with (self.root / "large").open("wb") as f:
            f.truncate(128 * 1024**2 + 1)
        self.assertIn("incomplete:limit", self.audit(2, "--artifact", "large")["counts"])

    def test_history_and_staging(self):
        self.git("init", "-q")
        self.git("config", "user.name", "Demo")
        self.git("config", "user.email", EMAIL)
        f = self.root / "demo"
        f.write_text(HOME)
        self.git("add", "demo")
        self.git("commit", "-qm", "first")
        self.git("config", "user.email", "demo@users.noreply.github.com")
        self.git("rm", "-q", "demo")
        self.git("commit", "-qm", "deleted")
        f.write_text("-----BEGIN " + "PRIVATE KEY-----")
        self.git("add", "demo")
        f.write_text("clean")
        before = self.git("status", "--porcelain")
        counts = self.audit(1, "--repo", ".")["counts"]
        self.assertEqual(counts, {"email": 2, "home-path": 1, "private-key": 1})
        self.assertEqual(before, self.git("status", "--porcelain"))
        self.assertEqual(f.read_text(), "clean")

    def test_readiness_distinguishes_index_from_disk(self):
        self.git("init", "-q")
        (self.root / "README.md").write_text("Demo")
        self.git("add", "README.md")
        (self.root / "LICENSE.txt").write_text("Draft")
        files = self.audit(0, "--repo", ".")["repository_files"]
        self.assertEqual(files["readme"], "index")
        self.assertEqual(files["license"], "untracked")
        self.assertEqual(files["gitignore"], "not-found")

    def test_agent_notes(self):
        (self.root / "SESSION.md").write_text("private handoff")
        result = self.audit(1, "--artifact", self.root)
        self.assertIn("sensitive-filename", result["counts"])

    def test_ignored_and_untracked(self):
        self.git("init", "-q")
        (self.root / ".gitignore").write_text("private/\n")
        (self.root / "private").mkdir()
        (self.root / "private/secret").write_text(EMAIL)
        self.audit(0, "--repo", ".")
        (self.root / "handoff.md").write_text("notes")
        self.audit(1, "--repo", ".")


if __name__ == "__main__":
    unittest.main()
