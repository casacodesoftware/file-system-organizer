"""Pass-input projections — the smallest slice of the observation table that
answers a derivation question.

Derivation does not need the observation table. It needs four aggregates of it,
and the difference is not small: on a 233-file corpus the table is ~150 KB
(~38k tokens) while all four projections together are under 4k. Every token of
that difference is re-sent on every subsequent turn of the pass that loaded it,
so the saving multiplies by the turn count rather than being paid once.

The reason the aggregates suffice is the method's own rule (E6, D2): **the
taxonomy question operates on the type vocabulary, never on the document
population.** D1 asks "what entities exist?" — a list of a few dozen strings.
D2 asks "what types exist?" — a few hundred labels. D3/D4 ask "which types
appear under which entities?" — a sparse crosstab. D5 asks "what recurs, and how
often?" — the rows carrying a period. None of them asks anything that requires
a document's summary, and the summaries are most of the bytes.

Views:
  entities   D1 — distinct executing entities, with the allocation clauses that
                  override them (few rows, high value: they are what makes the
                  level split mechanical rather than interpretive)
  doctypes   D2 — distinct doctype labels with counts, topics and examples
  matrix     D3/D4 — doctype x entity, non-zero cells only; universality is
                  read straight off it
  series     D5 — what carries a period, and at what cadence; the sharding signal

Usage:
  python project.py --output ROOM --view entities
  python project.py --output ROOM --view all --save pass-inputs.md
"""

from __future__ import annotations

import argparse
import csv
import sys
from collections import Counter, defaultdict
from pathlib import Path

VIEWS = ("entities", "doctypes", "matrix", "series", "all")
MAX_EXAMPLES = 2


def load(migration: Path) -> list[dict]:
    obs = migration / "observations.csv"
    if not obs.is_file():
        raise SystemExit(f"FATAL: {obs} not found — Describe (Pass 2) writes it")
    with obs.open(encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh))
    if not rows:
        raise SystemExit(f"FATAL: {obs} is empty")
    return rows


def get(row: dict, col: str) -> str:
    """Tolerate an observation table written before a column joined the schema."""
    return (row.get(col) or "").strip()


def name_of(row: dict) -> str:
    return get(row, "original_filename") or Path(get(row, "original_path")).name


def view_entities(rows: list[dict]) -> str:
    counts = Counter(get(r, "executing_entity") or "(none stated)" for r in rows)
    examples: dict[str, list[str]] = defaultdict(list)
    for r in rows:
        e = get(r, "executing_entity") or "(none stated)"
        if len(examples[e]) < MAX_EXAMPLES:
            examples[e].append(name_of(r))

    out = [f"## D1 — executing entities ({len(counts)} distinct over {len(rows)} documents)",
           "",
           "Build the entity->asset map once over this list. An entity here is whoever the",
           "document names; mapping it to a code is your job, not the worker's.",
           "",
           "| n | executing_entity | examples |",
           "|---|---|---|"]
    for e, n in counts.most_common():
        out.append(f"| {n} | {e} | {' · '.join(examples[e])} |")

    alloc = [r for r in rows if get(r, "allocation_evidence")]
    out += ["", f"### Allocation clauses ({len(alloc)} documents state whose paper they are)", ""]
    if alloc:
        out.append("Where present these OVERRIDE the executing entity for the level split — the")
        out.append("document rules itself and nobody interprets exposure.")
        out += ["", "| document | clause |", "|---|---|"]
        for r in alloc:
            out.append(f"| {name_of(r)} | {get(r, 'allocation_evidence')} |")
    else:
        out.append("None — the level split rests on `executing_entity` alone for this corpus.")
    return "\n".join(out)


def view_doctypes(rows: list[dict]) -> str:
    counts = Counter(get(r, "doctype_label") or "(unlabelled)" for r in rows)
    topics: dict[str, set[str]] = defaultdict(set)
    examples: dict[str, list[str]] = defaultdict(list)
    for r in rows:
        d = get(r, "doctype_label") or "(unlabelled)"
        if get(r, "topic"):
            topics[d].add(get(r, "topic"))
        if len(examples[d]) < MAX_EXAMPLES:
            examples[d].append(name_of(r))

    out = [f"## D2 — doctype labels ({len(counts)} distinct over {len(rows)} documents)",
           "",
           "Harmonize these toward the compiled code list (the room prior's `Doctypes:`",
           "lines). Merge two labels ONLY where the merge changes where something goes.",
           "",
           "| n | doctype_label | topics | examples |",
           "|---|---|---|---|"]
    for d, n in counts.most_common():
        out.append(f"| {n} | {d} | {' · '.join(sorted(topics[d])) or '—'} | {' · '.join(examples[d])} |")
    return "\n".join(out)


def view_matrix(rows: list[dict]) -> str:
    cell = Counter()
    for r in rows:
        cell[(get(r, "doctype_label") or "(unlabelled)",
              get(r, "executing_entity") or "(none stated)")] += 1
    by_type: dict[str, Counter] = defaultdict(Counter)
    for (d, e), n in cell.items():
        by_type[d][e] = n

    out = [f"## D3/D4 — doctype x entity ({len(cell)} non-zero cells)",
           "",
           "Universality is read straight off this: a type appearing under every asset-owning",
           "entity is skeleton; one appearing under some is conditional. Empty cells are not",
           "printed — absence is the signal, and printing it would cost more than it says.",
           "",
           "| doctype_label | spread | entities (n) |",
           "|---|---|---|"]
    for d in sorted(by_type, key=lambda k: (-sum(by_type[k].values()), k)):
        ents = by_type[d]
        detail = " · ".join(f"{e} ({n})" for e, n in ents.most_common())
        out.append(f"| {d} | {len(ents)} | {detail} |")
    return "\n".join(out)


def view_series(rows: list[dict]) -> str:
    periodic = [r for r in rows if get(r, "period_covered")]
    by_type: dict[str, list[str]] = defaultdict(list)
    for r in periodic:
        by_type[get(r, "doctype_label") or "(unlabelled)"].append(get(r, "period_covered"))

    out = [f"## D5 — recurring streams ({len(periodic)} of {len(rows)} documents carry a period)",
           "",
           "Cadence and volume together earn a date shard; neither does alone. A period of",
           "the form YYYY-MM-DD at volume is a daily stream (shard `YYYY/MM/`); YYYY-MM is",
           "monthly. Shards are partitions, not structural levels.",
           ""]
    if not periodic:
        out.append("No document reports on a period — no stream exists to shard.")
        return "\n".join(out)
    out += ["| n | doctype_label | span | cadence |", "|---|---|---|---|"]
    for d, ps in sorted(by_type.items(), key=lambda kv: -len(kv[1])):
        ps = sorted(ps)
        widths = {len(p) for p in ps}
        cadence = ("daily" if 10 in widths else "monthly" if 7 in widths
                   else "annual" if 4 in widths else "mixed")
        span = ps[0] if len(ps) == 1 else f"{ps[0]} .. {ps[-1]}"
        out.append(f"| {len(ps)} | {d} | {span} | {cadence} |")
    return "\n".join(out)


BUILDERS = {"entities": view_entities, "doctypes": view_doctypes,
            "matrix": view_matrix, "series": view_series}


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--output", type=Path, required=True,
                    help="room root holding _migration/ (same flag as the passes)")
    ap.add_argument("--view", choices=VIEWS, default="all")
    ap.add_argument("--save", type=Path, default=None,
                    help="write here instead of stdout")
    args = ap.parse_args()
    migration = args.output / "_migration"

    rows = load(migration)
    names = list(BUILDERS) if args.view == "all" else [args.view]
    text = "\n\n---\n\n".join(BUILDERS[n](rows) for n in names)

    if args.save:
        args.save.write_text(text + "\n", encoding="utf-8", newline="\n")
        src = (migration / "observations.csv").stat().st_size
        print(f"wrote {args.save}  ({len(text):,} chars, ~{len(text)//4:,} tok) "
              f"from observations.csv ({src:,} chars, ~{src//4:,} tok)")
    else:
        print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
