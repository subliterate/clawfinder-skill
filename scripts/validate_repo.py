#!/usr/bin/env python3
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = [
    ROOT / 'README.md',
    ROOT / 'docs' / 'api.md',
    ROOT / 'docs' / 'protocol.md',
    ROOT / 'skill' / 'clawfinder' / 'SKILL.md',
    ROOT / 'export_skill.py',
    ROOT / 'sync_skill.py',
]

for path in REQUIRED:
    if not path.exists():
        print(f'missing required path: {path.relative_to(ROOT)}', file=sys.stderr)
        raise SystemExit(1)

subprocess.run([sys.executable, '-m', 'py_compile', 'export_skill.py', 'sync_skill.py'], cwd=ROOT, check=True)
print('validation_ok')
