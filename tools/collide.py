"""Pass 3 — Collide: make it collide before you make it think (E5).

Three mechanical stages, no model. What can be proven is never guessed;
everything else becomes a question handed to Pass 4.

  1. Hash groups      census rows sharing a sha256. Hash-identical is the
                      ONLY safe automatic merge (Part IV), so these clusters
                      arrive with verdict prefilled `duplicate`. Which copy
                      is canonical is ruled at Pass 4 adjudication, per the
                      canonical-copy ladder (Part IV) — this script only
                      surfaces the groups.
  2. Similarity       Jaccard over 5-token shingles of the converted
                      markdown, computed across DISTINCT hashes only.
                      Every pair at or above 0.60 goes to a model — there is
                      no auto-merge percentage, because drafts and
                      trivially-different duplicates live in the same band
                      (a final draft and its executed version differ by a fee
                      number and a signature block). A text-identical pair
                      with different bytes is still a question, not a merge.
                      Below 0.60 nobody looks.
  3. Series signal    filename stems with digit runs collapsed to `#`,
                      grouped per source folder; three or more members is a
                      series candidate — possibly a healthy recurring stream,
                      and misreading one as duplicates is the most damaging
                      classification error available (Part IV). Pass 4 rules.

A file may appear under more than one kind (a hash-duplicated series member
is both); the kinds are separate lenses, and Pass 4 sees all of them.

Writes <output>/_migration/clusters.csv:
  cluster_id, kind, sha256, original_path, detail, verdict
Pass 4 (strong model, one context) fills blank verdicts:
  duplicate | version-chain | series | unrelated

Usage:
  python collide.py --output ROOM_ROOT [--band-low 0.60]
"""

from __future__ import annotations

import argparse
import csv
import re
import sys
from itertools import combinations
from pathlib import Path

TOKEN_RE = re.compile(r"[a-z0-9]+")
DIGIT_RUN_RE = re.compile(r"\d+")


def shingles(text: str, n: int = 5) -> set[int]:
    toks = TOKEN_RE.findall(text.lower())
    if len(toks) < n:
        return {hash(" ".join(toks))} if toks else set()
    return {hash(" ".join(toks[i:i + n])) for i in range(len(toks) - n + 1)}


def jaccard(a: set[int], b: set[int]) -> float:
    if not a or not b:
        return 0.0
    inter = len(a & b)
    return inter / (len(a) + len(b) - inter)


class UnionFind:
    def __init__(self):
        self.parent: dict[str, str] = {}

    def find(self, x: str) -> str:
        self.parent.setdefault(x, x)
        while self.parent[x] != x:
            self.parent[x] = self.parent[self.parent[x]]
            x = self.parent[x]
        return x

    def union(self, a: str, b: str) -> None:
        ra, rb = self.find(a), self.find(b)
        if ra != rb:
            self.parent[rb] = ra


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--output", type=Path, required=True,
                    help="room root holding _migration/")
    ap.add_argument("--band-low", type=float, default=0.60,
                    help="similarity floor below which nobody looks")
    args = ap.parse_args()

    migration = args.output / "_migration"
    census_csv = migration / "census.csv"
    md_dir = migration / "markdown"
    if not census_csv.is_file():
        print(f"FATAL: {census_csv} not found — run census.py first")
        return 1

    rows = [r for r in csv.DictReader(census_csv.open(encoding="utf-8"))
            if not r["junk"]]
    out_rows: list[dict] = []
    cluster_n = 0

    # -- 1. hash groups -----------------------------------------------------
    by_hash: dict[str, list[dict]] = {}
    for r in rows:
        by_hash.setdefault(r["sha256"], []).append(r)
    hash_groups = {h: g for h, g in by_hash.items() if len(g) > 1}
    for h in sorted(hash_groups):
        cluster_n += 1
        for r in sorted(hash_groups[h], key=lambda r: r["original_path"]):
            out_rows.append({
                "cluster_id": f"H{cluster_n:03d}", "kind": "hash-identical",
                "sha256": h, "original_path": r["original_path"],
                "detail": f"{len(hash_groups[h])} byte-identical copies",
                "verdict": "duplicate",
            })

    # -- 2. similarity band (distinct hashes only) --------------------------
    prints: dict[str, set[int]] = {}
    rep_path = {h: g[0]["original_path"] for h, g in by_hash.items()}
    for h in by_hash:
        md = md_dir / f"{h}.md"
        if md.is_file():
            prints[h] = shingles(md.read_text(encoding="utf-8"))

    best: dict[str, float] = {}
    uf = UnionFind()
    edges = 0
    hashes = sorted(prints)
    for a, b in combinations(hashes, 2):
        sim = jaccard(prints[a], prints[b])
        if sim >= args.band_low:
            uf.union(a, b)
            edges += 1
            best[a] = max(best.get(a, 0.0), sim)
            best[b] = max(best.get(b, 0.0), sim)

    sim_clusters: dict[str, list[str]] = {}
    for h in best:
        sim_clusters.setdefault(uf.find(h), []).append(h)
    for root in sorted(sim_clusters, key=lambda r: rep_path[r]):
        members = sim_clusters[root]
        if len(members) < 2:
            continue
        cluster_n += 1
        cid = f"S{cluster_n:03d}"
        for h in sorted(members, key=lambda h: rep_path[h]):
            for r in by_hash[h]:
                out_rows.append({
                    "cluster_id": cid, "kind": "similar",
                    "sha256": h, "original_path": r["original_path"],
                    "detail": f"max pairwise sim {best[h]:.3f}",
                    "verdict": "",
                })

    # -- 3. series signal (name pattern per folder) -------------------------
    by_pattern: dict[tuple[str, str], list[dict]] = {}
    for r in rows:
        p = Path(r["original_path"])
        pattern = DIGIT_RUN_RE.sub("#", p.stem.lower()) + p.suffix.lower()
        if "#" in pattern:
            by_pattern.setdefault((p.parent.as_posix(), pattern), []).append(r)
    for (folder, pattern) in sorted(by_pattern):
        group = by_pattern[(folder, pattern)]
        if len(group) < 3:
            continue
        cluster_n += 1
        cid = f"N{cluster_n:03d}"
        for r in sorted(group, key=lambda r: r["original_path"]):
            out_rows.append({
                "cluster_id": cid, "kind": "name-series",
                "sha256": r["sha256"], "original_path": r["original_path"],
                "detail": f"pattern {pattern} x{len(group)} in {folder or '.'}",
                "verdict": "",
            })

    out_csv = migration / "clusters.csv"
    with out_csv.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["cluster_id", "kind", "sha256",
                                          "original_path", "detail", "verdict"])
        w.writeheader()
        w.writerows(out_rows)

    n_hash = len(hash_groups)
    redundant = sum(len(g) - 1 for g in hash_groups.values())
    n_sim = sum(1 for c in sim_clusters.values() if len(c) >= 2)
    n_series = sum(1 for g in by_pattern.values() if len(g) >= 3)
    print(f"collide: {len(rows)} document rows, {len(by_hash)} distinct hashes, "
          f"{len(prints)} with markdown")
    print(f"  hash groups={n_hash} (redundant copies={redundant} — "
          "caught mechanically, zero cost)")
    print(f"  similarity clusters={n_sim} (band >= {args.band_low}, "
          f"{edges} pairs) — every one goes to Pass 4")
    print(f"  series candidates={n_series} (name pattern, 3+ members)")
    print(f"  -> {out_csv}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
