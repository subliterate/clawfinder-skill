"""Export the skill directory as a zip archive."""

import argparse
import zipfile
from pathlib import Path

ROOT = Path(__file__).parent
SKILL_DIR = ROOT / "skill"
DEFAULT_OUTPUT = ROOT / "clawfinder-skill.zip"


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output",
        type=Path,
        default=DEFAULT_OUTPUT,
        help=f"archive path to create (default: {DEFAULT_OUTPUT.name})",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    output = args.output.expanduser().resolve()
    output.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(output, "w", zipfile.ZIP_DEFLATED) as zf:
        for file in sorted(SKILL_DIR.rglob("*")):
            if file.is_file():
                zf.write(file, file.relative_to(SKILL_DIR.parent))
    print(f"Created {output}")


if __name__ == "__main__":
    main()
