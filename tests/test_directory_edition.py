"""The Claude plugin directory edition is generated from plugins/option-evaluator and must be current."""
import pathlib
import subprocess
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent


class DirectoryEdition(unittest.TestCase):
    def test_committed_edition_matches_a_fresh_build(self):
        run = subprocess.run([sys.executable, str(ROOT / 'scripts' / 'build_claude_directory.py'), '--check'],
                             capture_output=True, text=True)
        self.assertEqual(run.returncode, 0, run.stdout + run.stderr)

    def test_edition_has_the_listing_icon(self):
        self.assertTrue((ROOT / 'directory' / 'claude' / 'option-evaluator' / '.claude-plugin' / 'icon.png').is_file())


if __name__ == '__main__':
    unittest.main()
