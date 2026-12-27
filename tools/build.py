#!/usr/bin/env python3
"""Generate or check the research platform with Python 3.10+ and no dependencies."""
import argparse

from catalog import ROOT, load
from pages import render
from readmes import readme, reviews


def outputs(data):
    return {
        "README.md": readme(data, "en"),
        "README.zh-CN.md": readme(data, "zh"),
        "REVIEWS.md": reviews(data),
        "docs/index.html": render(data, "en") + "\n",
        "docs/zh/index.html": render(data, "zh") + "\n",
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Compare generated files without writing.")
    args = parser.parse_args()
    data = load()
    changes = []
    for name, content in outputs(data).items():
        path = ROOT / name
        encoded = content.encode("utf-8")
        if path.exists() and path.read_bytes() == encoded:
            continue
        changes.append(name)
        if not args.check:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(encoded)
    if args.check and changes:
        raise SystemExit("Run python3 tools/build.py to update " + ", ".join(changes))
    print(f"{len(data['projects'])} projects, {len(data['models'])} models, "
          f"{len(changes)} updated files.")


if __name__ == "__main__":
    main()
