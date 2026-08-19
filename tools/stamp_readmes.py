"""Stamp a room's READMEs from its routing sections, and install the package's
generic rulebook copies into 04_Rulebook/.

The sections file is an INPUT — the room's own law, resolved as --sections
PATH, else <instance>/04_Rulebook/routing_sections.md. This script never
overwrites it in passing: to install or refresh it (first stamp of a new room,
or refreshing an existing one from an updated source), pass --install-sections
SOURCE — that is the ONLY path by which this script writes routing_sections.md.

Every `stamp: yes` section becomes that folder's README.md in the instance —
identical content wherever it expands (drift-proof by construction; generated
artifacts are never hand-edited, P17). `stamp: on-birth` sections govern
CONDITIONAL folders: stamped wherever they exist, silent where they do not,
because a conditional's absence is a statement rather than a defect (a skeleton
folder's absence still warns). The room root (§1, the entry contract) is
authored, not stamped — this script writes §2 onward and never touches the
root README. `applies:` tags expand against the **Assets:** declaration in the
sections file's header; the asset parent folder derives from where `<asset>`
appears in section paths. With --delete-unflagged, README.md files at paths no
stamped section governs are removed (run only after a snapshot exists).

Package copies installed on every run — the package keeps what runs, the room
keeps what governs it; the prior and execution_rules stay out:
  principles.md, filing_standard.md.

Usage:
  python stamp_readmes.py --instance PATH [--sections PATH]
                          [--install-sections SOURCE] [--delete-unflagged]
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

def _box_root() -> Path:
    """Nearest ancestor carrying rulebook/ — the package root, found by marker
    rather than by counting parents: the box travels as a unit, and its
    scripts may live at any depth inside it."""
    here = Path(__file__).resolve().parent
    for candidate in (here, *here.parents):
        if (candidate / "rulebook").is_dir():
            return candidate
    raise SystemExit("FATAL: package root not found — no rulebook/ above this script")


PACKAGE_RULEBOOK = _box_root() / "rulebook"

# Package RULES installed into the room's 04_Rulebook/ (P17: stamped copies,
# never hand-edited in the instance). The room's routing_sections.md is NOT
# in this list — it is the room's own law, an input to this script.
RULEBOOK_COPIES = {
    "principles.md": "principles.md",
    "filing_standard.md": "filing_standard.md",
}

# LOCKSTEP: these patterns and the section-parsing logic are duplicated in
# check_rulebook.py so each script stays runnable as a standalone file. Any
# change to how the sections file is parsed must land in BOTH files.
SECTION_RE = re.compile(
    r"^### §(\d+) `([^`]+)`.*·\s*`stamp: (yes|no|on-birth)`(?:\s*·\s*`applies: ([a-z, ]+)`)?",
    re.M,
)
ASSETS_LINE_RE = re.compile(r"^\*\*Assets:\*\*(.+)$", re.M)
ASSET_PAIR_RE = re.compile(r"`([a-z0-9][a-z0-9-]*)\s*:\s*([a-z0-9][a-z0-9-]*)`")

def parse_asset_types(text: str) -> dict[str, str]:
    m = SECTION_RE.search(text)
    head = text[: m.start()] if m else text
    am = ASSETS_LINE_RE.search(head)
    return dict(ASSET_PAIR_RE.findall(am.group(1))) if am else {}


def parse_sections(text: str):
    out = []
    matches = list(SECTION_RE.finditer(text))
    for i, m in enumerate(matches):
        body = text[m.end(): matches[i + 1].start()] if i + 1 < len(matches) else text[m.end():]
        body = re.sub(r"\n---\s*$", "", body.strip("\n"), flags=re.M).strip("\n")
        out.append({
            "num": int(m.group(1)),
            "path": m.group(2).strip().strip("/"),
            "stamp": m.group(3),
            "applies": [a.strip() for a in (m.group(4) or "all").split(",")],
            "body": body,
        })
    return out


def asset_parents(sections: list[dict]) -> list[str]:
    parents = {s["path"].split("<asset>")[0].strip("/")
               for s in sections if "<asset>" in s["path"]}
    return sorted(parents)


def title_for(path: str) -> str:
    if path == "00_Inbox":
        return "Filing Protocol — 00_Inbox"
    base = path.rsplit("/", 1)[-1] if path else ""
    return f"Routing — {base}"


def targets(section, assets, asset_types) -> list[str]:
    if "<asset>" not in section["path"]:
        return [section["path"]]
    eligible = assets if section["applies"] == ["all"] else [
        a for a in assets if asset_types.get(a) in section["applies"]
    ]
    return [section["path"].replace("<asset>", a) for a in eligible]


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--instance", type=Path, required=True, help="room root to stamp")
    ap.add_argument("--sections", type=Path, default=None,
                    help="routing sections file (default: the room's own "
                         "04_Rulebook/routing_sections.md)")
    ap.add_argument("--install-sections", type=Path, default=None,
                    help="install/refresh the room's routing_sections.md from this "
                         "source before stamping — the only way this script writes it")
    ap.add_argument("--delete-unflagged", action="store_true")
    args = ap.parse_args()
    INSTANCE = args.instance

    # The room's law first: 04_Rulebook/ exists before its own README stamps,
    # and the package copies refresh on every run (P17).
    rulebook_dir = INSTANCE / "04_Rulebook"
    rulebook_dir.mkdir(exist_ok=True)
    for src_name, dst_name in RULEBOOK_COPIES.items():
        (rulebook_dir / dst_name).write_text(
            (PACKAGE_RULEBOOK / src_name).read_text(encoding="utf-8"),
            encoding="utf-8", newline="\n"
        )
    if args.install_sections:
        (rulebook_dir / "routing_sections.md").write_text(
            args.install_sections.read_text(encoding="utf-8"),
            encoding="utf-8", newline="\n"
        )
        print(f"installed routing_sections.md from {args.install_sections}")

    sections_path = args.sections or (rulebook_dir / "routing_sections.md")
    if not sections_path.is_file():
        print(f"FATAL: no sections file at {sections_path} — a room's law is "
              "authored at Pass 7 (or pass --install-sections SOURCE)")
        return 1
    text = sections_path.read_text(encoding="utf-8")
    asset_types = parse_asset_types(text)
    sections = parse_sections(text)
    if not sections:
        print(f"FATAL: no routing sections parsed from {sections_path}")
        return 1
    if not asset_types and any(s["applies"] != ["all"] for s in sections):
        print("FATAL: sections restrict by asset type (`applies:`) but the file "
              "declares no **Assets:** line in its header")
        return 1

    assets: list[str] = []
    for parent in asset_parents(sections):
        proot = INSTANCE / parent if parent else INSTANCE
        if proot.exists():
            assets.extend(d.name for d in proot.iterdir()
                          if d.is_dir() and not d.name.startswith("_"))
    assets = sorted(set(assets))

    governed: set[str] = set()
    written = 0
    for s in sections:
        for rel in targets(s, assets, asset_types):
            d = INSTANCE if rel == "" else INSTANCE / rel
            # `on-birth` sections govern CONDITIONAL folders: they exist only
            # where evidence brought them into being, so absence is a statement
            # (this asset has no hedge book), never a defect. `yes` sections are
            # skeleton — absent means something is actually wrong.
            if s["stamp"] == "on-birth" and not d.is_dir():
                continue
            if s["stamp"] in ("yes", "on-birth"):
                governed.add(rel)
            if s["stamp"] == "no" or s["num"] == 1:
                continue  # root README is authored, not stamped
            if not d.is_dir():
                print(f"WARN missing dir for §{s['num']}: {rel}")
                continue
            content = (
                f"# {title_for(rel)}\n\n"
                f"Stamped from `04_Rulebook/routing_sections.md` §{s['num']} — edit the rulebook, not this file.\n\n"
                f"{s['body']}\n"
            )
            (d / "README.md").write_text(content, encoding="utf-8", newline="\n")
            written += 1

    deleted = 0
    if args.delete_unflagged:
        for f in sorted(INSTANCE.rglob("README.md")):
            rel = f.parent.relative_to(INSTANCE).as_posix()
            rel = "" if rel == "." else rel
            if rel not in governed:
                f.unlink()
                deleted += 1

    print(f"stamped={written} deleted_unflagged={deleted} governed_paths={len(governed)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
