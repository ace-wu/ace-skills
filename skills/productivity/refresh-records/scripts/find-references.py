#!/usr/bin/env python3
"""List every place in the repo that may hold a record's information, before judging it.

  find-references.py FILE... [--term TERM]...

For each FILE (`== path`), one block per needle (`-- name` or `-- term`): its name without the
extension, each `backticked` span in it, then each --term. Each block lists the matching lines
elsewhere in the repo as `path:line: text`; past 20 lines it lists every matching file with its
count instead. Searched: every file git tracks or would track (ignored files left out).
Exit 2, with the reason, outside a git repo or for a missing FILE.
"""
import argparse
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path


MAX_LINES = 20  # more hits than this for one term: list each file with its count instead


def repo_files(root):
    out = subprocess.run(["git", "-C", str(root), "ls-files", "-z", "--cached", "--others",
                          "--exclude-standard"], capture_output=True, text=True, check=True).stdout
    return sorted({p for p in out.split("\0") if p})


def die(text):
    print(f"find-references: {text}", file=sys.stderr)
    sys.exit(2)


def read_lines(path):
    try:
        return path.read_text(encoding="utf-8").splitlines()
    except (UnicodeDecodeError, OSError):
        return None


def key_terms(text):
    """Backticked spans of the record, in order of first appearance."""
    return list(dict.fromkeys(m.strip() for m in re.findall(r"`([^`\n]+)`", text) if m.strip()))


def main():
    top = subprocess.run(["git", "rev-parse", "--show-toplevel"], capture_output=True, text=True)
    if top.returncode != 0:
        die("not inside a git repo")
    root = Path(top.stdout.strip())
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("files", nargs="+", metavar="FILE")
    parser.add_argument("--term", action="append", default=[], help="another term to search, e.g. a name the repo uses for the record")
    args = parser.parse_args()
    files = repo_files(root)
    contents = {f: read_lines(root / f) or [] for f in files}
    for record in args.files:
        if not (Path.cwd() / record).is_file():
            die(f"no file {record}")
        rel = (Path.cwd() / record).resolve().relative_to(root).as_posix()
        own = contents.get(rel) or read_lines(root / rel) or []
        # (heading, text searched): a backticked span is searched bare and shown in backticks
        needles = [(f"name {Path(rel).stem}", Path(rel).stem)]
        needles += [(f"term `{t}`", t) for t in key_terms("\n".join(own))]
        needles += [(f"term {t}", t) for t in args.term]
        print(f"== {rel}")
        for heading, text in needles:
            hits = [(other, no, line.strip()) for other in files if other != rel
                    for no, line in enumerate(contents[other], 1) if text in line]
            if len(hits) <= MAX_LINES:
                print(f"-- {heading}")
                for other, no, line in hits:
                    print(f"{other}:{no}: {line}")
                continue
            counts = Counter(other for other, _, _ in hits)
            print(f"-- {heading}: {len(hits)} lines in {len(counts)} files, by file")
            for other, n in counts.items():
                print(f"{other}: {n} line{'s' if n != 1 else ''}")


if __name__ == "__main__":
    main()
