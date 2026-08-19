"""Completeness gate for a room's rulebook.

Validates the coupling between a room's routing sections file and the room on
disk. The sections file is an INPUT — resolution order:

  1. --sections PATH                                  (explicit)
  2. <instance>/04_Rulebook/routing_sections.md       (the room's own law)
  3. this package's rulebook/hephaestus_routing_sections.md
     (the shipped worked example — reachable so --sections-only can validate
      the prior itself without any instance)

Everything instance-specific is DECLARED IN the sections file, never in code:

  **Assets:** `code: type` ...      the asset roster + technology types that
                                    `applies:` tags expand against
  **Shared-doctypes:** `code` ...   codes deliberately owned by more than one
                                    section (the level referee decides)
  `<asset>` in section paths        marks where assets live; the asset parent
                                    folder(s) derive from these templates

Checks:
  1. Section integrity   — section paths are unique; every section declares a stamp flag.
  2. Doctype uniqueness  — every doctype code belongs to exactly one section
                           (deliberate shares are declared in **Shared-doctypes:**).
  3. Stamp <-> disk      — every `stamp: yes` section (asset-expanded) exists on disk
                           and carries a README.md; every `stamp: on-birth` section
                           carries one WHERE THE FOLDER EXISTS, its absence being a
                           statement rather than a defect; no README.md exists where no
                           stamped section governs; every directory either has its
                           own section or is governed by a parent section (on-demand
                           substructure), never orphaned. `_migration/` is skipped —
                           its own section puts it outside the taxonomy.
  4. applies: <-> disk   — no directory exists on an asset its own section's `applies:`
                           tag excludes (a solar asset has no Fuel-Supply folder), and
                           every asset folder on disk is declared in **Assets:**.
  5. doctype <-> registry — every registry `document_type` is a vocabulary code, and every
                           filename's doctype slot equals it. One value in three places:
                           the name, the row, and the rulebook. Checks 1-4 never read a
                           document, so a corpus can satisfy all of them while 40% of its
                           rows carry a code the rulebook has never heard of.
  6. registry <-> disk    — every row's file exists on disk, and every document on disk
                           has a row (the sweep guarantee, checked both ways). Scope:
                           files under folders whose governing section declares a
                           `Doctypes:` line — a section without one homes no registered
                           documents (the index, the rulebook, the inbox, `_migration/`).

Usage:
  python check_rulebook.py --instance PATH [--sections PATH]   # full check
  python check_rulebook.py --sections-only [--sections PATH]   # no disk
"""

from __future__ import annotations

import argparse
import csv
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


MODULE_PRIOR = _box_root() / "rulebook" / "hephaestus_routing_sections.md"

# LOCKSTEP: SECTION_RE / ASSETS_LINE_RE / ASSET_PAIR_RE and the section-parsing
# logic are duplicated in stamp_readmes.py so each script stays runnable as a
# standalone file. Any change to how the sections file is parsed must land in
# BOTH files — two parsers of the law disagreeing is the worst gate bug.
SECTION_RE = re.compile(
    r"^### §(\d+) `([^`]+)`.*·\s*`stamp: (yes|no|on-birth)`(?:\s*·\s*`applies: ([a-z, ]+)`)?", re.M
)
DOCTYPE_LINE_RE = re.compile(r"^\*\*Doctypes:\*\*(.+)$", re.M)
CODE_RE = re.compile(r"`([a-z0-9][a-z0-9-]*)`")
ASSETS_LINE_RE = re.compile(r"^\*\*Assets:\*\*(.+)$", re.M)
ASSET_PAIR_RE = re.compile(r"`([a-z0-9][a-z0-9-]*)\s*:\s*([a-z0-9][a-z0-9-]*)`")
SHARED_LINE_RE = re.compile(r"^\*\*Shared-doctypes:\*\*(.+)$", re.M)

# Directory names that are partitions or on-demand substructure, never sectioned.
SHARD_RE = re.compile(r"^(19|20)\d{2}$|^(0[1-9]|1[0-2])$")


def resolve_sections(explicit: Path | None, instance: Path | None) -> Path:
    if explicit:
        return explicit
    if instance:
        own = instance / "04_Rulebook" / "routing_sections.md"
        if own.is_file():
            return own
    return MODULE_PRIOR


def parse_header(text: str) -> tuple[dict[str, str], set[str]]:
    """Instance declarations from the file header (before the first section)."""
    m = SECTION_RE.search(text)
    head = text[: m.start()] if m else text
    asset_types: dict[str, str] = {}
    am = ASSETS_LINE_RE.search(head)
    if am:
        asset_types = dict(ASSET_PAIR_RE.findall(am.group(1)))
    shared: set[str] = set()
    sm = SHARED_LINE_RE.search(head)
    if sm:
        shared = set(CODE_RE.findall(sm.group(1)))
    return asset_types, shared


def parse_sections(text: str):
    sections = []
    matches = list(SECTION_RE.finditer(text))
    for i, m in enumerate(matches):
        body = text[m.end(): matches[i + 1].start()] if i + 1 < len(matches) else text[m.end():]
        codes = []
        for line in DOCTYPE_LINE_RE.finditer(body):
            codes.extend(CODE_RE.findall(line.group(1)))
        sections.append({
            "num": int(m.group(1)),
            "path": m.group(2).strip().strip("/"),
            "stamp": m.group(3),
            "applies": [a.strip() for a in (m.group(4) or "all").split(",")],
            "codes": codes,
        })
    return sections


def asset_parents(sections: list[dict]) -> list[str]:
    """The folder(s) assets live under, derived from `<asset>` templates."""
    parents = {s["path"].split("<asset>")[0].strip("/")
               for s in sections if "<asset>" in s["path"]}
    return sorted(parents)


def _eligible(section: dict, asset_codes: list[str],
              asset_types: dict[str, str]) -> list[str]:
    if section["applies"] == ["all"]:
        return list(asset_codes)
    return [a for a in asset_codes if asset_types.get(a) in section["applies"]]


def expand(section: dict, asset_codes: list[str],
           asset_types: dict[str, str]) -> list[str]:
    path = section["path"]
    if "<asset>" not in path:
        return [path]
    return [path.replace("<asset>", a)
            for a in _eligible(section, asset_codes, asset_types)]


def expand_ineligible(section: dict, asset_codes: list[str],
                      asset_types: dict[str, str]) -> list[str]:
    """Paths this section would occupy on assets its `applies:` tag EXCLUDES.

    These must never exist: a solar asset has no Fuel-Supply folder, because it burns
    nothing. Without this, such a directory passes the orphan check — its parent
    (`02_Contracts/`) is governed, so it reads as ordinary on-demand substructure.
    """
    path = section["path"]
    if "<asset>" not in path:
        return []
    ok = set(_eligible(section, asset_codes, asset_types))
    return [path.replace("<asset>", a) for a in asset_codes if a not in ok]


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--instance", type=Path, default=None,
                    help="room root to check the sections file against")
    ap.add_argument("--sections", type=Path, default=None,
                    help="routing sections file (default: the room's own "
                         "04_Rulebook/routing_sections.md, else the packaged prior)")
    ap.add_argument("--sections-only", action="store_true",
                    help="rulebook-internal checks only, no disk")
    args = ap.parse_args()
    sections_only = args.sections_only
    if not sections_only and args.instance is None:
        ap.error("--instance PATH is required unless --sections-only")
    INSTANCE = args.instance

    sections_path = resolve_sections(args.sections, INSTANCE)
    if not sections_path.is_file():
        print(f"FATAL: sections file not found: {sections_path}")
        return 1

    errors: list[str] = []
    text = sections_path.read_text(encoding="utf-8")
    asset_types, allowed_shared = parse_header(text)
    sections = parse_sections(text)
    if not sections:
        print(f"FATAL: no routing sections parsed from {sections_path}")
        return 1
    if not asset_types and any(s["applies"] != ["all"] for s in sections):
        errors.append("sections restrict by asset type (`applies:`) but the file "
                      "declares no **Assets:** line in its header")

    # 1. Section integrity
    seen_paths: dict[str, int] = {}
    for s in sections:
        if s["path"] in seen_paths:
            errors.append(f"duplicate section path: {s['path']} (§{seen_paths[s['path']]} and §{s['num']})")
        seen_paths[s["path"]] = s["num"]

    # 2. Doctype uniqueness
    owner: dict[str, int] = {}
    for s in sections:
        for code in s["codes"]:
            if code in owner and code not in allowed_shared:
                errors.append(f"doctype `{code}` owned by §{owner[code]} and §{s['num']} "
                              "(declare in **Shared-doctypes:** if deliberate)")
            owner.setdefault(code, s["num"])

    print(f"sections={len(sections)}  doctype_codes={len(owner)}  "
          f"assets_declared={len(asset_types)}  shared_doctypes={len(allowed_shared)}")
    print(f"  [sections file: {sections_path}]")

    if not sections_only:
        if not INSTANCE.exists():
            errors.append(f"instance root not found: {INSTANCE}")
        else:
            assets: list[str] = []
            for parent in asset_parents(sections):
                proot = INSTANCE / parent if parent else INSTANCE
                if proot.exists():
                    assets.extend(d.name for d in proot.iterdir()
                                  if d.is_dir() and not d.name.startswith("_"))
            assets = sorted(set(assets))
            if asset_types:
                for a in assets:
                    if a not in asset_types:
                        errors.append(f"asset folder '{a}' on disk but not declared "
                                      "in the sections file's **Assets:** line")

            governed: dict[str, dict] = {}   # instance-relative dir path -> section
            forbidden: dict[str, dict] = {}  # path -> section whose applies: excludes this asset
            for s in sections:
                for p in expand(s, assets, asset_types):
                    governed[p] = s
                for p in expand_ineligible(s, assets, asset_types):
                    forbidden.setdefault(p, s)

            # 3a. every skeleton (stamp:yes) section exists on disk with a README.
            # `stamp: on-birth` is CONDITIONAL — present only where evidence brought
            # it into being, so absence is a statement, not a defect; where it does
            # exist it carries a README like any stamped folder.
            for rel, s in governed.items():
                d = INSTANCE if rel == "" else INSTANCE / rel
                if s["stamp"] == "yes":
                    if not d.is_dir():
                        errors.append(f"§{s['num']} stamp:yes but missing on disk: {rel or '/'}")
                    elif not (d / "README.md").is_file():
                        errors.append(f"§{s['num']} stamp:yes but no README.md at: {rel or '/'}")
                elif s["stamp"] == "on-birth" and d.is_dir():
                    if not (d / "README.md").is_file():
                        errors.append(f"§{s['num']} stamp:on-birth exists but has no "
                                      f"README.md: {rel}")

            # 3b/3c. walk the tree: READMEs only where a stamped section governs; no
            # orphan dirs. `_migration/` and `_custodian/` are skipped entirely — both
            # sit outside the taxonomy (nothing in them is filed, registered or
            # stamped): one is the build record, the other the custodian's own home
            # (reports, proposals, watchlist, rename ledger).
            for d in sorted(p for p in INSTANCE.rglob("*") if p.is_dir()):
                rel = d.relative_to(INSTANCE).as_posix()
                if rel.split("/", 1)[0] in ("_migration", "_custodian"):
                    continue
                sec = governed.get(rel)
                if (d / "README.md").is_file() and (
                    sec is None or sec["stamp"] not in ("yes", "on-birth")
                ):
                    errors.append(f"README.md present but no stamped section governs: {rel}")
                # 3d. a folder its own section's applies: tag forbids on this asset type
                if rel in forbidden:
                    s = forbidden[rel]
                    n = sum(1 for f in d.rglob("*") if f.is_file() and f.name != "README.md")
                    detail = f"{n} file(s) inside" if n else "empty"
                    errors.append(
                        f"§{s['num']} applies: {','.join(s['applies'])} — folder must not exist "
                        f"on this asset ({detail}): {rel}"
                    )
                    continue

                if sec is None:
                    if SHARD_RE.match(d.name):
                        continue  # date shard — partition, not structure
                    parent_rel = d.parent.relative_to(INSTANCE).as_posix() if d.parent != INSTANCE else ""
                    if parent_rel not in governed and not any(
                        rel.startswith(g + "/") for g in governed if g
                    ):
                        errors.append(f"orphan directory (no governing section in any ancestor): {rel}")

            # 5. doctype <-> registry: the name, the row and the rulebook agree
            registry = INSTANCE / "03_Index" / "document_registry.csv"
            if not registry.is_file():
                errors.append(f"registry not found: {registry}")
            else:
                rows = list(csv.DictReader(registry.open(encoding="utf-8-sig")))
                unknown, mismatched = [], []
                for r in rows:
                    dt = (r.get("document_type") or "").strip()
                    stem = Path(r["file_path"].replace("\\", "/")).stem
                    parts = stem.split("_")
                    tok = parts[1] if len(parts) > 1 else ""
                    if dt not in owner:
                        unknown.append(f"{stem}: '{dt}' is not a vocabulary code")
                    elif tok != dt:
                        mismatched.append(f"{stem}: filename says '{tok}', registry says '{dt}'")
                print(f"registry rows={len(rows)}  unknown doctypes={len(unknown)}  "
                      f"name/row mismatches={len(mismatched)}")
                errors.extend(unknown[:20])
                errors.extend(mismatched[:20])
                if len(unknown) > 20:
                    errors.append(f"...and {len(unknown) - 20} more unknown doctype(s)")
                if len(mismatched) > 20:
                    errors.append(f"...and {len(mismatched) - 20} more mismatch(es)")

                # 6. registry <-> disk: the sweep guarantee, checked both ways
                reg_paths = {r["file_path"].replace("\\", "/") for r in rows}
                missing_files = [p for p in sorted(reg_paths)
                                 if not (INSTANCE / p).is_file()]
                doc_dirs = {rel for rel, s in governed.items() if s["codes"]}
                strays = []
                for f in sorted(INSTANCE.rglob("*")):
                    if not f.is_file() or f.name == "README.md" or f.suffix == ".md":
                        continue
                    rel_dir = f.parent.relative_to(INSTANCE).as_posix()
                    probe = "" if rel_dir == "." else rel_dir
                    governed_by_docs = False
                    while probe:
                        if probe in doc_dirs:
                            governed_by_docs = True
                            break
                        probe = probe.rsplit("/", 1)[0] if "/" in probe else ""
                    if governed_by_docs:
                        rel = f.relative_to(INSTANCE).as_posix()
                        if rel not in reg_paths:
                            strays.append(rel)
                print(f"registry rows missing on disk={len(missing_files)}  "
                      f"disk documents with no registry row={len(strays)}")
                errors.extend(f"registry row's file not on disk: {p}"
                              for p in missing_files[:20])
                errors.extend(f"document on disk with no registry row: {p}"
                              for p in strays[:20])
                if len(missing_files) > 20:
                    errors.append(f"...and {len(missing_files) - 20} more missing file(s)")
                if len(strays) > 20:
                    errors.append(f"...and {len(strays) - 20} more stray(s)")

    if errors:
        print(f"\nFAIL — {len(errors)} problem(s):")
        for e in errors:
            print(f"  - {e}")
        return 1
    print("OK — rulebook complete and consistent" + ("" if sections_only else " with the instance"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
