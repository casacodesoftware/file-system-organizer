"""Pass 0 — Census: walk the input tree and give every file a row.

Mechanical, no model, no judgment (execution_rules Part III: "Passes 0, 3 and 8
use no model at all. They are arithmetic, and arithmetic is what the trust
claims rest on"). For every file under --input: path relative to the input
root, size, extension, sha256. Junk is identified by the closed list (Part IV)
and flagged with a reason — never skipped, never deleted (E8): a junk row
still carries a hash and still counts at reconciliation.

Creates <output>/_migration/ if absent (Part V: the migration folder is born
first, in an otherwise empty output root, and the organized tree grows around
it) and writes census.csv there. The input is opened read-only and never
written (Part VIII).

Columns: original_path, size_bytes, extension, sha256, junk, converted,
conversion_note
  - junk: reason string, empty for real documents
  - converted / conversion_note are written empty here and filled by
    convert.py (E8); a census re-run PRESERVES them for unchanged files —
    orphaning them would silently re-convert (and, with a parse key,
    re-bill) the whole corpus

Deliberately absent: file-system dates. A document declares its own date
(P20); mtimes lie and are never recorded.

Usage:
  python census.py --input CORPUS_ROOT --output ROOM_ROOT
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import sys
from pathlib import Path

# The closed junk list (execution_rules Part IV). Nothing else is junk;
# everything the list does not name is unclassified, not disposable.
JUNK_NAMES = {"thumbs.db", "desktop.ini", ".ds_store"}


def junk_reason(path: Path, size: int) -> str:
    name = path.name.lower()
    if name in JUNK_NAMES:
        return "junk: system litter (" + path.name + ")"
    if path.name.startswith("~$"):
        return "junk: Office lock file"
    if path.suffix.lower() == ".lnk":
        return "junk: Windows shortcut"
    if size == 0:
        return "junk: zero-byte file"
    return ""


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--input", type=Path, required=True,
                    help="corpus root — read-only, never written")
    ap.add_argument("--output", type=Path, required=True,
                    help="room root — _migration/census.csv is written here")
    args = ap.parse_args()

    if not args.input.is_dir():
        print(f"FATAL: input root not found: {args.input}")
        return 1

    migration = args.output / "_migration"
    migration.mkdir(parents=True, exist_ok=True)
    out_csv = migration / "census.csv"

    prior: dict[str, dict] = {}
    if out_csv.is_file():
        for r in csv.DictReader(out_csv.open(encoding="utf-8")):
            prior[r["original_path"]] = r

    rows = []
    for p in sorted(args.input.rglob("*")):
        if not p.is_file():
            continue
        size = p.stat().st_size
        rel = p.relative_to(args.input).as_posix()
        sha = sha256_file(p)
        keep = prior.get(rel, {})
        if keep.get("sha256") != sha:
            keep = {}
        rows.append({
            "original_path": rel,
            "size_bytes": size,
            "extension": p.suffix.lower(),
            "sha256": sha,
            "junk": junk_reason(p, size),
            "converted": keep.get("converted", ""),
            "conversion_note": keep.get("conversion_note", ""),
        })

    with out_csv.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["original_path", "size_bytes",
                                          "extension", "sha256", "junk",
                                          "converted", "conversion_note"])
        w.writeheader()
        w.writerows(rows)

    docs = [r for r in rows if not r["junk"]]
    junk = len(rows) - len(docs)
    by_hash: dict[str, int] = {}
    for r in docs:
        by_hash[r["sha256"]] = by_hash.get(r["sha256"], 0) + 1
    groups = sum(1 for n in by_hash.values() if n > 1)
    redundant = sum(n - 1 for n in by_hash.values() if n > 1)

    print(f"census: {len(rows)} files, {sum(r['size_bytes'] for r in rows):,} bytes")
    print(f"  documents={len(docs)}  junk={junk}")
    print(f"  distinct document hashes={len(by_hash)}  "
          f"hash groups={groups}  redundant copies={redundant}")
    print(f"  -> {out_csv}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
