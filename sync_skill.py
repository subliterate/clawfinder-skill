"""Sync SKILL.md from the upstream clawfinder.dev source."""

import argparse
import sys
import urllib.request
from pathlib import Path

SOURCE_URL = "https://clawfinder.dev/SKILL.md"
DEST = Path(__file__).parent / "skill" / "clawfinder" / "SKILL.md"


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source-url", default=SOURCE_URL, help="remote SKILL.md URL")
    parser.add_argument("--check", action="store_true", help="exit non-zero when local content is stale")
    return parser.parse_args()


def fetch_remote_text(source_url: str) -> str:
    with urllib.request.urlopen(source_url) as resp:
        return resp.read().decode()


def main() -> None:
    args = parse_args()
    remote = fetch_remote_text(args.source_url)
    local = DEST.read_text() if DEST.exists() else ""

    if remote == local:
        print("SKILL.md is already up to date.")
        return

    if args.check:
        print("SKILL.md is out of date.", file=sys.stderr)
        raise SystemExit(1)

    DEST.write_text(remote)
    print(f"Updated {DEST}")


if __name__ == "__main__":
    main()
