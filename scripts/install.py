#!/usr/bin/env python3
"""Link the complete suite into Claude Code without replacing existing skills."""

import argparse
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent.parent


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dest", type=Path, default=Path.home() / ".claude/skills")
    parser.add_argument("--uninstall", action="store_true", help="Only unlink skills owned by this checkout")
    args = parser.parse_args()
    dest = args.dest.expanduser()
    sources = sorted(p.parent for p in (ROOT / "skills").glob("video-*/SKILL.md"))
    links = [(src, dest / src.name) for src in sources]
    if args.uninstall:
        for src, link in links:
            if link.is_symlink() and link.resolve() == src:
                link.unlink()
                print("Unlinked", link)
        return
    conflicts = [link for src, link in links if (link.is_symlink() or link.exists())
                 and not (link.is_symlink() and link.resolve() == src)]
    if conflicts:
        sys.exit("Existing names left intact. No links added. Conflicts: " + ", ".join(map(str, conflicts)))
    dest.mkdir(parents=True, exist_ok=True)
    for src, link in links:
        if not link.is_symlink():
            link.symlink_to(src, target_is_directory=True)
        print("Linked", link)


if __name__ == "__main__":
    main()
