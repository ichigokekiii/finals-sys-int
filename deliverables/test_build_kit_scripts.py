import os
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

import build_kit_scripts as bks

ROOT = Path(__file__).resolve().parent.parent
REPO = ROOT / "social-coding-app"
MEMBERS = {
    "emanuel": ("feature/route-directions", ["directions.py", "test_directions.py"]),
    "luis": ("test/input-validation", ["validators.py", "test_validators.py"]),
}


class RenderTests(unittest.TestCase):
    def test_url_variable_is_at_top_and_overridable(self):
        s = bks.render_script("emanuel")
        head = s.split("\n")[:12]
        self.assertTrue(any(l.startswith('REPO_URL="${KIT_REPO_URL:-https://github.com/ichigokekiii/social-coding-app.git}"') for l in head))
        self.assertEqual(s.count("ichigokekiii/social-coding-app.git"), 1)

    def test_script_is_ascii_lf_and_valid_bash(self):
        for m in MEMBERS:
            s = bks.render_script(m)
            self.assertNotIn("\r", s)
            s.encode("ascii")
            r = subprocess.run(["bash", "-n"], input=s, text=True, capture_output=True)
            self.assertEqual(r.returncode, 0, r.stderr)

    def test_contains_branch_and_every_kit_file(self):
        for m, (branch, files) in MEMBERS.items():
            s = bks.render_script(m)
            self.assertIn(f'BRANCH="{branch}"', s)
            self.assertIn('git switch -C "$BRANCH"', s)
            for f in files:
                self.assertIn(f"cat > {f} <<'KIT_EOF'", s)
            self.assertIn("push -f -u origin", s)

    def test_no_secret_words(self):
        for m in MEMBERS:
            s = bks.render_script(m).lower()
            for w in ("password", "token", "api_key", "secret"):
                self.assertNotIn(w, s)

    def test_unknown_member_rejected(self):
        with self.assertRaises(ValueError):
            bks.render_script("nobody")


@unittest.skipUnless((REPO / ".git").is_dir(), "no local social-coding-app")
class EndToEndTests(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.origin = self.tmp / "origin.git"
        subprocess.run(["git", "clone", "-q", "--bare", str(REPO), str(self.origin)], check=True)
        self.cfg = self.tmp / "gitconfig"
        self.cfg.write_text("[user]\n\tname = Test User\n\temail = test@example.com\n")
        self.work = self.tmp / "work"
        self.work.mkdir()

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    def run_script(self, member, cfg=None):
        path = self.work / f"{member}-kit.sh"
        path.write_text(bks.render_script(member), newline="\n")
        env = dict(os.environ, KIT_REPO_URL=str(self.origin), GIT_CONFIG_GLOBAL=str(cfg or self.cfg),
                   GIT_CONFIG_NOSYSTEM="1", GIT_TERMINAL_PROMPT="0")
        return subprocess.run(["bash", str(path)], cwd=self.tmp, env=env, text=True,
                              capture_output=True)

    def test_twice_each_is_harmless_and_pushes_branch(self):
        for m, (branch, files) in MEMBERS.items():
            for attempt in (1, 2):
                r = self.run_script(m)
                self.assertEqual(r.returncode, 0, f"{m} run {attempt}\n{r.stdout}\n{r.stderr}")
                self.assertIn(f"compare/main...{branch}", r.stdout)
            ls = subprocess.run(["git", "--git-dir", str(self.origin), "ls-tree", "--name-only", branch],
                                text=True, capture_output=True).stdout.split()
            for f in files:
                self.assertIn(f, ls)

    def test_refuses_without_identity(self):
        empty = self.tmp / "empty-config"
        empty.write_text("")
        r = self.run_script("luis", cfg=empty)
        self.assertNotEqual(r.returncode, 0)
        out = r.stdout + r.stderr
        self.assertIn('git config --global user.name "YOUR FULL NAME"', out)
        self.assertIn('git config --global user.email "YOUR-GITHUB-EMAIL"', out)
        self.assertFalse((self.work / "social-coding-app").exists())


if __name__ == "__main__":
    unittest.main()
