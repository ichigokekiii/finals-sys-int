import unittest
from pathlib import Path
from unittest import mock

import build_guides as bg


class KitBlockTests(unittest.TestCase):
    def test_block_has_branch_and_files(self):
        b = bg.kit_block("luis", "windows")
        self.assertTrue(b.startswith("```bash\n") and b.rstrip().endswith("```"))
        self.assertIn("git switch -C test/input-validation", b)
        self.assertIn("cat > validators.py <<'KIT_EOF'", b)
        self.assertIn("cat > test_validators.py <<'KIT_EOF'", b)
        self.assertIn("git push -f -u origin test/input-validation", b)
        self.assertIn("git add validators.py test_validators.py", b)

    def test_commit_and_push_only_after_passing_tests(self):
        b = bg.kit_block("luis", "windows")
        self.assertIn('-p "test_*.py" -v && \\\n  git add validators.py test_validators.py && \\\n', b)
        self.assertIn('  (git commit -m "test: add input validation', b)
        self.assertIn('\\\n   || echo "already committed") && \\\n  git push -f -u origin', b)

    def test_fence_lines_fit_96_chars(self):
        for m, p in (("luis", "windows"), ("emanuel", "windows"), ("john", "mac")):
            tail = bg.kit_block(m, p).split("<<'KIT_EOF'")[-1].split("KIT_EOF\n")[-1]
            for line in tail.split("\n"):
                self.assertLessEqual(len(line), 96, line)

    def test_block_uses_windows_python(self):
        b = bg.kit_block("luis", "windows")
        self.assertIn(".venv/Scripts/python", b)
        self.assertNotIn(".venv/bin", b)
        self.assertIn("cd ~/social-coding-app", b)

    def test_block_uses_mac_python(self):
        b = bg.kit_block("john", "mac")
        self.assertIn(".venv/bin/python", b)
        self.assertNotIn(".venv/Scripts", b)
        self.assertIn("cd ~/finals-sys-int/social-coding-app", b)

    def test_file_content_is_verbatim(self):
        text = (bg.KITS / "luis" / "validators.py").read_text().expandtabs(4)
        self.assertIn(text, bg.kit_block("luis", "windows"))

    def test_unknown_marker_raises(self):
        with self.assertRaises(ValueError):
            bg.expand("x {{KIT:nobody:windows}} y")
        with self.assertRaises(ValueError):
            bg.expand("x {{KIT:luis:linux}} y")

    def test_kit_line_equal_to_delimiter_rejected(self):
        real = Path.read_text

        def fake(self, *a, **k):
            return real(self, *a, **k) if self.name == "kit.json" else "a\nKIT_EOF\nb\n"

        with mock.patch.object(Path, "read_text", fake):
            with self.assertRaises(AssertionError):
                bg.kit_block("luis", "windows")

    def test_expand_replaces_marker(self):
        out = bg.expand("hi\n{{KIT:luis:windows}}\nbye")
        self.assertNotIn("{{KIT", out)
        self.assertIn("git push", out)


if __name__ == "__main__":
    unittest.main()
