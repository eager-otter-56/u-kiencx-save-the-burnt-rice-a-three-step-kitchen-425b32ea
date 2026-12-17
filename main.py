#!/usr/bin/env python3
"""Save the burnt rice: three-step kitchen rescue. Writes entry.txt."""
import argparse, os, pathlib, re, sys

ENTRY = '1. Off the heat, lid on: let the pot sit 5 minutes so steam loosens the good rice. 2. Spoon only the top layer into a bowl, never scraping the scorched bottom. 3. Drape a damp towel over the bowl 2 minutes; it pulls the burnt smell out and keeps grains fluffy.'

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--input", default=None)
    p.add_argument("--output", default=None)
    a=p.parse_args()
    out = pathlib.Path(a.output) if a.output else pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR","/output"))/"entry.txt"
    if out.suffix != ".txt":
        out = out/"entry.txt"
    # Gate checks: length and exactly three numbered steps, in order.
    if not 0 < len(ENTRY) <= 280:
        raise ValueError(f"entry length {len(ENTRY)} outside 1..280")
    steps = re.findall(r"(?:^|\s)([123])\.", ENTRY)
    if steps != ["1", "2", "3"]:
        raise ValueError(f"expected exactly steps 1,2,3 in order, got {steps}")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")
    print(f"wrote {out} chars={len(ENTRY)}")
    return 0

if __name__=="__main__":
    sys.exit(main())
