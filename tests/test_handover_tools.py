import importlib.util
import pathlib
import subprocess
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
def load(name):
    spec = importlib.util.spec_from_file_location(name, ROOT / "tools" / (name + ".py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod

class HandoverTests(unittest.TestCase):
    def test_inventory(self):
        inv = load("handover_inventory")
        with tempfile.TemporaryDirectory() as d:
            root = pathlib.Path(d)
            (root / "data.gguf").write_bytes(b"weights")
            (root / "secret.env").write_text("secret")
            (root / "manifest.json").write_text("{}")
            (root / "alias.gguf").symlink_to(root / "data.gguf")
            found, errors, complete = inv.walk([root])
            self.assertTrue(complete)
            self.assertFalse(errors)
            self.assertEqual({pathlib.Path(x["path"]).name for x in found}, {"data.gguf", "manifest.json"})
            self.assertTrue(all("sha256" not in x for x in found if x["path"].endswith(".gguf")))
            self.assertFalse(inv.walk([root], max_entries=1)[2])

    def test_export_commit_not_worktree(self):
        exp = load("export_handover")
        with tempfile.TemporaryDirectory() as d:
            root = pathlib.Path(d)
            def git(*args):
                subprocess.run(["git", "-C", d, *args], check=True, capture_output=True)
            git("init")
            (root / "README.md").write_text("original\n```\n")
            (root / "huge.json").write_text("x"*100)
            (root / "bin").write_bytes(b"\0")
            git("add", ".")
            git("-c", "user.name=Test", "-c", "user.email=test@example.invalid", "commit", "-m", "fixture")
            (root / "README.md").write_text("uncommitted")
            (root / "secret.env").write_text("untracked")
            entries = exp.export(root, "HEAD", root/"out", max_bytes=50)
            self.assertEqual(len(entries), 3)
            text = (root/"out"/exp.NAMES[0]).read_text()
            self.assertIn("original", text)
            self.assertNotIn("uncommitted", text)
            self.assertEqual({e["excluded"] for e in entries if "excluded" in e}, {"size_limit", "binary"})

    def test_group(self):
        exp = load("export_handover")
        self.assertEqual(exp.group("docs/ROADMAP.md"), 1)
        self.assertEqual(exp.group("docs/ENT_PILOT.md"), 2)
        self.assertEqual(exp.group("tests/test_core.py"), 4)

if __name__ == "__main__":
    unittest.main()
