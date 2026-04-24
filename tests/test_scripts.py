import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class ScriptSmokeTests(unittest.TestCase):
    def test_export_skill_supports_custom_output(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            output = Path(tmpdir) / 'nested' / 'clawfinder.zip'
            result = subprocess.run(
                [sys.executable, 'export_skill.py', '--output', str(output)],
                cwd=ROOT,
                check=True,
                capture_output=True,
                text=True,
            )
            self.assertTrue(output.exists())
            self.assertIn('Created', result.stdout)

    def test_sync_skill_check_mode(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            source = Path(tmpdir) / 'SKILL.md'
            source.write_text((ROOT / 'skill' / 'clawfinder' / 'SKILL.md').read_text(), encoding='utf-8')
            subprocess.run(
                [sys.executable, 'sync_skill.py', '--check', '--source-url', source.as_uri()],
                cwd=ROOT,
                check=True,
                capture_output=True,
                text=True,
            )
            source.write_text(source.read_text(encoding='utf-8') + '\nchange\n', encoding='utf-8')
            result = subprocess.run(
                [sys.executable, 'sync_skill.py', '--check', '--source-url', source.as_uri()],
                cwd=ROOT,
                capture_output=True,
                text=True,
            )
            self.assertNotEqual(result.returncode, 0)
            self.assertIn('out of date', result.stderr)


if __name__ == '__main__':
    unittest.main()
