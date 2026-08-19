"""Pass 7 (mechanical half) — Route: build the room and file into it.

Consumes _migration/decisions.csv and executes its `file` rows: create the
tree, COPY each document to its final path and name (the input is read-only
and never written — no move, no rename, no delete; execution_rules Part VIII,
proven afterwards by reconcile_run.py's re-walk), write the companion beside
it, and compile 03_Index/document_registry.csv from the filed rows (generated,
never hand-edited — P17).

What this script does NOT do is the rest of Pass 7 — the room's
routing_sections.md authored from the approved proposal, 04_Rulebook/
assembly, stamped READMEs, the root entry contract. Those are authored
artifacts (stamp_readmes.py installs the copies); a mover has no business
writing law.

The decisions.csv contract (regenerated wholesale by the brain on every
iteration — E3; every census row appears EXACTLY once — E8):

  sha256, original_path      key back to the census
  outcome                    file | duplicate | exclude-junk | exclude-by-rule
                             | needs-human   (exclude-by-rule: the routing law
                             decided and it wasn't junk — e.g. an empty email
                             transmittal wrapper; reason required)
  duplicate_of               original_path of the canonical copy (duplicate rows)
  reason                     why, for every non-`file` outcome
  level, asset               D1;  category, interior   D3-D5
  final_path                 room-relative directory (file rows)
  final_filename             per the naming convention (file rows)
  document_type, domain, counterparties, document_date,
  summary, tags, master_agreement
                             the registry fields the companion carries
                             (file_path is computed from placement)

Dry-run by default: validates and prints the plan. --execute moves nothing
and copies everything. Existing destination files are a hard error — this
script never overwrites.

Usage:
  python migrate.py --input CORPUS_ROOT --output ROOM_ROOT [--execute]
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import shutil
import sys
from pathlib import Path

OUTCOMES = {"file", "duplicate", "exclude-junk", "exclude-by-rule", "needs-human"}
DECISION_COLS = ["sha256", "original_path", "outcome", "duplicate_of", "reason",
                 "level", "asset", "category", "interior",
                 "final_path", "final_filename",
                 "document_type", "domain", "counterparties", "document_date",
                 "summary", "tags", "master_agreement"]
REGISTRY_COLS = ["file_path", "document_type", "domain", "counterparties",
                 "document_date", "summary", "tags", "master_agreement"]


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def validate(rows: list[dict]) -> list[str]:
    errors: list[str] = []
    filed_paths: dict[str, str] = {}
    by_original = {r["original_path"]: r for r in rows}
    if len(by_original) != len(rows):
        errors.append("duplicate original_path rows — every census row appears exactly once")
    for r in rows:
        o = r["outcome"]
        if o not in OUTCOMES:
            errors.append(f"{r['original_path']}: unknown outcome '{o}'")
            continue
        if o == "file":
            if not r["final_path"] or not r["final_filename"]:
                errors.append(f"{r['original_path']}: outcome=file without final placement")
                continue
            dest = (Path(r["final_path"]) / r["final_filename"]).as_posix()
            if dest in filed_paths:
                errors.append(f"placement collision: {dest} <- {r['original_path']} "
                              f"AND {filed_paths[dest]}")
            filed_paths[dest] = r["original_path"]
            if not r["document_type"]:
                errors.append(f"{r['original_path']}: filed without a document_type")
        elif o == "duplicate":
            canon = by_original.get(r["duplicate_of"])
            if canon is None or canon["outcome"] != "file":
                errors.append(f"{r['original_path']}: duplicate_of does not resolve "
                              f"to a filed row: '{r['duplicate_of']}'")
        elif not r["reason"]:
            errors.append(f"{r['original_path']}: outcome={o} without a reason")
    return errors


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--input", type=Path, required=True,
                    help="corpus root — read-only, never written")
    ap.add_argument("--output", type=Path, required=True,
                    help="room root holding _migration/; the tree is built here")
    ap.add_argument("--execute", action="store_true",
                    help="copy and write; default is a validating dry run")
    args = ap.parse_args()

    migration = args.output / "_migration"
    decisions_csv = migration / "decisions.csv"
    if not decisions_csv.is_file():
        print(f"FATAL: {decisions_csv} not found — run derivation first (Pass 5/6 "
              "writes it; E7: the structure is derived on paper before anything is built)")
        return 1
    rows = list(csv.DictReader(decisions_csv.open(encoding="utf-8")))
    for r in rows:
        for c in DECISION_COLS:
            r.setdefault(c, "")

    errors = validate(rows)
    tally = {o: sum(1 for r in rows if r["outcome"] == o) for o in sorted(OUTCOMES)}
    print(f"migrate: {len(rows)} decision rows — " +
          "  ".join(f"{o}={n}" for o, n in tally.items()))
    if errors:
        print(f"\nFAIL — {len(errors)} problem(s):")
        for e in errors[:40]:
            print(f"  - {e}")
        if len(errors) > 40:
            print(f"  ...and {len(errors) - 40} more")
        return 1
    if not args.execute:
        print("dry run OK — decisions validate; re-run with --execute to file")
        return 0

    md_dir = migration / "markdown"
    filed = 0
    for r in rows:
        if r["outcome"] != "file":
            continue
        src = args.input / r["original_path"]
        dest_dir = args.output / r["final_path"]
        dest = dest_dir / r["final_filename"]
        if dest.exists():
            print(f"FATAL: destination exists, never overwritten: {dest}")
            return 1
        dest_dir.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, dest)
        if sha256_file(dest) != r["sha256"]:
            print(f"FATAL: copy integrity failure at {dest}")
            return 1

        companion = dest.with_suffix(".md")
        if companion.exists():
            print(f"FATAL: companion collision, never overwritten: {companion}")
            return 1
        body_src = md_dir / f"{r['sha256']}.md"
        body = (body_src.read_text(encoding="utf-8") if body_src.is_file()
                else "_No companion body — conversion was flagged; see the census._")
        front = [
            "---",
            f"file_path: {(Path(r['final_path']) / r['final_filename']).as_posix()}",
        ]
        for c in REGISTRY_COLS[1:]:
            front.append(f"{c}: {r[c]}")
        # Naming rule 7: the companion records the name the file arrived under —
        # people search by what they remember (P19). Companion-only; never a
        # registry column.
        front.append(f"original_filename: {Path(r['original_path']).name}")
        front.append("---\n")
        companion.write_text("\n".join(front) + body + "\n", encoding="utf-8")
        filed += 1

    # `00_Inbox/` is created without evidence — the one exception to P6, and not
    # really an exception at all: it is not a conditional category awaiting a
    # document, it is the room's front door for documents that have not arrived
    # yet. Empty-at-rest is its health metric, so empty is its correct state.
    (args.output / "00_Inbox").mkdir(exist_ok=True)

    # `_custodian/` is the custodian's own home — morning reports, pending
    # proposals, the watchlist, the rename ledger. Room metadata (underscore
    # convention, like `_migration/`), outside the taxonomy, excluded from
    # every cut; pre-created so the first sweep has somewhere to write, and
    # self-describing from birth: the package's custodian/README.md installs
    # with the folder (the runnable payload arrives at the handover).
    (args.output / "_custodian" / "reports").mkdir(parents=True, exist_ok=True)
    (args.output / "_custodian" / "proposals").mkdir(parents=True, exist_ok=True)
    # Package root by marker (the box travels as a unit; scripts may sit at
    # any depth inside it — never count parents).
    here = Path(__file__).resolve().parent
    box_root = next((c for c in (here, *here.parents)
                     if (c / "custodian").is_dir()), here)
    custodian_readme = box_root / "custodian" / "README.md"
    if custodian_readme.is_file():
        (args.output / "_custodian" / "README.md").write_text(
            custodian_readme.read_text(encoding="utf-8"),
            encoding="utf-8", newline="\n")
    else:
        print("WARN: package custodian/README.md not found — _custodian/ was "
              "created without its self-description")

    index_dir = args.output / "03_Index"
    index_dir.mkdir(parents=True, exist_ok=True)
    reg_rows = sorted(
        ({"file_path": (Path(r["final_path"]) / r["final_filename"]).as_posix(),
          **{c: r[c] for c in REGISTRY_COLS[1:]}}
         for r in rows if r["outcome"] == "file"),
        key=lambda x: x["file_path"])
    with (index_dir / "document_registry.csv").open("w", newline="",
                                                    encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=REGISTRY_COLS)
        w.writeheader()
        w.writerows(reg_rows)

    print(f"filed {filed} documents with companions; registry rows={len(reg_rows)}")
    print("remaining Pass 7 outputs (routing sections, 04_Rulebook, READMEs, "
          "root README) are authored artifacts — see execution_rules Pass 7")
    return 0


if __name__ == "__main__":
    sys.exit(main())
