#!/usr/bin/env python3
"""Save the Burnt Rice: a three-step kitchen rescue.

Writes the entry text to entry.txt in the output directory.
Output resolution: --output flag, then MAKEFUN_OUTPUT_DIR,
then /output, falling back to ./output beside this file.
"""
import argparse
import os
import sys
from pathlib import Path

ENTRY = (
    "1. Off the heat, lid on: let the pot sit 5 minutes so steam loosens the good rice. "
    "2. Spoon only the top layer into a bowl, never scraping the scorched bottom. "
    "3. Drape a damp towel over the bowl 2 minutes; it pulls the burnt smell out and keeps grains fluffy."
)


def resolve_output(cli_value):
    if cli_value:
        path = Path(cli_value)
        return path if path.suffix else path / "entry.txt"
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return Path(env_dir) / "entry.txt"
    server_dir = Path("/output")
    try:
        server_dir.mkdir(parents=True, exist_ok=True)
        if os.access(server_dir, os.W_OK):
            return server_dir / "entry.txt"
    except OSError:
        pass
    return Path(__file__).resolve().parent / "output" / "entry.txt"


def main(argv=None):
    parser = argparse.ArgumentParser(description="Write the burnt-rice rescue entry.")
    parser.add_argument("--input", dest="input", default=None, help="Ignored; accepted for harness compatibility.")
    parser.add_argument("--output", dest="output", default=None, help="Output file or directory.")
    args = parser.parse_args(argv)

    assert len(ENTRY) <= 280, f"entry too long: {len(ENTRY)} chars"
    positions = [ENTRY.find(marker) for marker in ("1.", "2.", "3.")]
    assert all(pos >= 0 for pos in positions), "missing a numbered step"
    assert positions == sorted(positions), "steps out of order"

    out_path = resolve_output(args.output)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(ENTRY, encoding="utf-8")
    written = out_path.read_text(encoding="utf-8")
    assert written == ENTRY, "written entry does not match source text"
    print(f"wrote {out_path} ({len(written)} chars, 3 steps)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
