"""Pass 8 — Reconcile: every census row carries exactly one outcome.

The accounting gate, run once, at the end (execution_rules Part VII). It is
arithmetic, not judgment, and it is what allows "nothing was lost" to be said
and meant. Checks:

  1. Bijection      every census row has exactly one decisions row, and no
                    decisions row exists without a census row (E8).
  2. Junk agreement census junk rows carry outcome=exclude-junk and only they do.
  3. Hash agreement census and decisions agree on every sha256.
  4. Filed reality  every outcome=file row exists on disk at its final path,
                    byte-identical to the source (re-hashed), companion beside it.
  5. Duplicates     every duplicate_of resolves to a filed canonical.
  6. Non-destruction the input tree re-walked and re-hashed equals the census
                    exactly — nothing added, removed, renamed or altered
                    (the interface contract's provable read-only promise).

Writes:
  _migration/reconciliation.csv   original_path, sha256, outcome, resolved_to
  _migration/exclusions.csv       every duplicate, junk, rule-excluded and
                                  flagged file with its reason (E8: excluded,
                                  never removed)

Exit 0 only when count in equals count out and every check is green.

Usage:
  python reconcile_run.py --input CORPUS_ROOT --output ROOM_ROOT
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import sys
from pathlib import Path


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--input", type=Path, required=True)
    ap.add_argument("--output", type=Path, required=True)
    args = ap.parse_args()

    migration = args.output / "_migration"
    errors: list[str] = []

    census = list(csv.DictReader((migration / "census.csv").open(encoding="utf-8")))
    decisions = list(csv.DictReader((migration / "decisions.csv").open(encoding="utf-8")))
    by_original = {r["original_path"]: r for r in decisions}

    # 1-3. bijection, junk agreement, hash agreement
    for c in census:
        d = by_original.get(c["original_path"])
        if d is None:
            errors.append(f"census row with no decision: {c['original_path']}")
            continue
        if c["junk"] and d["outcome"] != "exclude-junk":
            errors.append(f"junk row not excluded as junk: {c['original_path']} "
                          f"(outcome={d['outcome']})")
        if not c["junk"] and d["outcome"] == "exclude-junk":
            errors.append(f"document excluded as junk (the closed list is closed): "
                          f"{c['original_path']}")
        if c["sha256"] != d.get("sha256", ""):
            errors.append(f"sha mismatch census vs decisions: {c['original_path']}")
    census_paths = {c["original_path"] for c in census}
    for d in decisions:
        if d["original_path"] not in census_paths:
            errors.append(f"decision row with no census row: {d['original_path']}")

    # 4. filed reality
    filed = [d for d in decisions if d["outcome"] == "file"]
    for d in filed:
        dest = args.output / d["final_path"] / d["final_filename"]
        if not dest.is_file():
            errors.append(f"filed but not on disk: {dest}")
            continue
        if sha256_file(dest) != d["sha256"]:
            errors.append(f"filed copy differs from source bytes: {dest}")
        if not dest.with_suffix(".md").is_file():
            errors.append(f"filed without a companion: {dest}")

    # 5. duplicates resolve
    for d in decisions:
        if d["outcome"] == "duplicate":
            canon = by_original.get(d["duplicate_of"])
            if canon is None or canon["outcome"] != "file":
                errors.append(f"duplicate_of unresolved: {d['original_path']} "
                              f"-> '{d['duplicate_of']}'")

    # 6. non-destruction — the input, re-walked and re-hashed
    walked = {p.relative_to(args.input).as_posix(): sha256_file(p)
              for p in sorted(args.input.rglob("*")) if p.is_file()}
    censused = {c["original_path"]: c["sha256"] for c in census}
    for path in sorted(set(censused) - set(walked)):
        errors.append(f"input file VANISHED since census: {path}")
    for path in sorted(set(walked) - set(censused)):
        errors.append(f"input file APPEARED since census: {path}")
    for path in sorted(set(walked) & set(censused)):
        if walked[path] != censused[path]:
            errors.append(f"input file ALTERED since census: {path}")

    # ledgers
    with (migration / "reconciliation.csv").open("w", newline="",
                                                 encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["original_path", "sha256", "outcome",
                                          "resolved_to"])
        w.writeheader()
        for c in census:
            d = by_original.get(c["original_path"], {})
            outcome = d.get("outcome", "MISSING")
            if outcome == "file":
                resolved = (Path(d["final_path"]) / d["final_filename"]).as_posix()
            elif outcome == "duplicate":
                resolved = d["duplicate_of"]
            else:
                resolved = d.get("reason", "")
            w.writerow({"original_path": c["original_path"], "sha256": c["sha256"],
                        "outcome": outcome, "resolved_to": resolved})

    with (migration / "exclusions.csv").open("w", newline="",
                                             encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["original_path", "outcome", "reason"])
        w.writeheader()
        for d in decisions:
            if d["outcome"] in ("duplicate", "exclude-junk", "exclude-by-rule",
                                "needs-human"):
                reason = d["reason"] or (f"byte-identical to {d['duplicate_of']}"
                                         if d["outcome"] == "duplicate" else "")
                w.writerow({"original_path": d["original_path"],
                            "outcome": d["outcome"], "reason": reason})

    tally = {}
    for d in decisions:
        tally[d["outcome"]] = tally.get(d["outcome"], 0) + 1
    print(f"reconcile: census rows={len(census)}  decision rows={len(decisions)}  -- " +
          "  ".join(f"{o}={n}" for o, n in sorted(tally.items())))
    print(f"  input re-walk: {len(walked)} files, "
          f"{'UNCHANGED' if not any('input file' in e for e in errors) else 'CHANGED'}")
    if errors:
        print(f"\nFAIL — {len(errors)} problem(s):")
        for e in errors[:40]:
            print(f"  - {e}")
        if len(errors) > 40:
            print(f"  ...and {len(errors) - 40} more")
        return 1
    print("OK — count in equals count out; nothing lost, nothing altered")
    return 0


if __name__ == "__main__":
    sys.exit(main())
