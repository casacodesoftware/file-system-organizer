"""Pass 1 — Convert: produce markdown for every document, page markers preserved.

The only stage that is external, metered and fallible, so it owns its own
resume and its own record of what it could not read. The markdown cache is
keyed on sha256, never on path (execution_rules Part III): byte-identical
copies convert once no matter how often they appear, and a re-run converts
nothing at all.

Routing (Part IV): PDF and Word -> parse service; Excel and PowerPoint ->
local structural summary. The parse service is an OPTIONAL upgrade, not a
dependency (Part VIII): with no key configured the chain falls straight to
local extractors, and anything that still comes back empty is flagged
`needs-model` for the operating agent to read directly. This script never
calls a model — flagging is where its job ends.

The chain, per document:
  parse service (if configured) -> local extractor -> needs-model -> unreadable
A document that cannot be converted is still described, still placed, still
counted (E8) — it simply has no companion body, and the census says why.

Page markers: `<!-- page: N -->` at each boundary, which is what turns
"somewhere in the fuel supply agreement" into "section 4.2, page 7". Local
Word extraction has no page geometry, so .docx bodies carry no markers —
an honest limit of the local chain, not a bug.

Census columns written back (E8): converted (handler used, or a flag),
conversion_note (reason when flagged or degraded). Values apply per hash,
stamped onto every census row sharing it.

Usage:
  python convert.py --input CORPUS_ROOT --output ROOM_ROOT
                    [--parse-service-key KEY]   (or env LLAMA_CLOUD_API_KEY)
"""

from __future__ import annotations

import argparse
import csv
import html
import os
import re
import sys
from pathlib import Path

# ---------------------------------------------------------------- extractors


def extract_pdf(path: Path) -> str | None:
    try:
        from pypdf import PdfReader
    except ImportError:
        return None
    try:
        reader = PdfReader(str(path))
        parts = []
        for i, page in enumerate(reader.pages, start=1):
            parts.append(f"<!-- page: {i} -->")
            parts.append((page.extract_text() or "").strip())
        text = "\n".join(parts).strip()
        return text if re.search(r"[A-Za-z0-9]", text) else ""
    except Exception:
        return ""


def extract_docx(path: Path) -> str | None:
    try:
        import docx
    except ImportError:
        return None
    try:
        d = docx.Document(str(path))
        parts = [p.text for p in d.paragraphs if p.text.strip()]
        for t in d.tables:
            for row in t.rows:
                parts.append(" | ".join(c.text.strip() for c in row.cells))
        return "\n".join(parts).strip()
    except Exception:
        return ""


SHEET_CHAR_BUDGET = 20_000


def extract_xlsx(path: Path) -> str | None:
    """Structural summary (Part IV): sheet names, headers, dimensions,
    notable values — not a cell dump.

    Rows are kept until a per-sheet character budget is spent, rather than to a
    fixed row count. A document whose entire content IS a list — a data-room
    index, an exhibit schedule, a fixed-asset register — has to arrive whole, or
    the rules that read it (foreign-catalog mining, closed-set records) cannot
    run. Where a sheet genuinely is too large, the cut is stated loudly enough
    that a downstream pass treats the text as partial instead of complete.
    """
    try:
        import openpyxl
    except ImportError:
        return None
    try:
        wb = openpyxl.load_workbook(str(path), read_only=True, data_only=True)
        parts = []
        for ws in wb.worksheets:
            parts.append(f"## Sheet: {ws.title} ({ws.max_row} rows x {ws.max_column} cols)")
            spent, kept, seen = 0, 0, 0
            for row in ws.iter_rows(values_only=True):
                seen += 1
                cells = ["" if v is None else str(v) for v in row]
                if not any(c.strip() for c in cells):
                    continue
                line = " | ".join(cells).rstrip(" |")
                if spent + len(line) > SHEET_CHAR_BUDGET:
                    parts.append(
                        f"**TRUNCATED** — {kept} of {ws.max_row} rows converted; "
                        f"the rest exceed this sheet's character budget and were "
                        f"NOT read. Treat this text as partial: if the full list "
                        f"is what matters, read the source file directly."
                    )
                    break
                parts.append(line)
                spent += len(line)
                kept += 1
        wb.close()
        return "\n".join(parts).strip()
    except Exception:
        return ""


def extract_pptx(path: Path) -> str | None:
    try:
        import pptx
    except ImportError:
        return None
    try:
        pres = pptx.Presentation(str(path))
        parts = []
        for i, slide in enumerate(pres.slides, start=1):
            parts.append(f"<!-- page: {i} -->")
            for shape in slide.shapes:
                if shape.has_text_frame and shape.text_frame.text.strip():
                    parts.append(shape.text_frame.text.strip())
        return "\n".join(parts).strip()
    except Exception:
        return ""


TAG_RE = re.compile(r"<[^>]+>")


def extract_text_sniff(path: Path) -> str | None:
    """Last local resort for anything else: if the bytes decode as text,
    take them (stripping tags if it reads as HTML). Binary -> None."""
    raw = path.read_bytes()
    if b"\x00" in raw[:4096]:
        return None
    for enc in ("utf-8", "cp1252"):
        try:
            text = raw.decode(enc)
            break
        except UnicodeDecodeError:
            text = ""
    if not text:
        return None
    printable = sum(1 for c in text[:4096] if c.isprintable() or c in "\r\n\t")
    if printable < 0.85 * min(len(text), 4096):
        return None
    if re.search(r"<(!doctype|html|body|div|p|table)\b", text[:2048], re.I):
        text = html.unescape(TAG_RE.sub(" ", text))
        text = re.sub(r"[ \t]+", " ", text)
        text = re.sub(r"\n\s*\n+", "\n\n", text)
    return text.strip()


# Part IV conversion routing. The sniffer backs everything else — a .msg is
# not junk (an email is sometimes the record), and if its bytes are readable
# text the chain reads them; a true OLE binary falls through to needs-model.
LOCAL_HANDLERS = {
    ".pdf": ("local-pdf", extract_pdf),
    ".docx": ("local-docx", extract_docx),
    ".xlsx": ("local-xlsx", extract_xlsx),
    ".xlsm": ("local-xlsx", extract_xlsx),
    ".pptx": ("local-pptx", extract_pptx),
}
PARSE_SERVICE_EXTS = {".pdf", ".docx", ".doc"}


def parse_service_convert(path: Path, key: str) -> str | None:
    """Parse-service leg of the chain. Thin on purpose: if the client
    library is absent the chain falls through to local, which is the
    designed degradation, not an error."""
    try:
        from llama_parse import LlamaParse  # noqa: F401
    except ImportError:
        return None
    try:
        parser = LlamaParse(api_key=key, result_type="markdown")
        docs = parser.load_data(str(path))
        parts = []
        for i, d in enumerate(docs, start=1):
            parts.append(f"<!-- page: {i} -->")
            parts.append(d.text.strip())
        return "\n".join(parts).strip()
    except Exception:
        return ""


# ---------------------------------------------------------------------- run


def convert_one(path: Path, ext: str, key: str | None) -> tuple[str, str, str]:
    """Returns (markdown_text, handler, note). Empty text + flag handler
    means no companion body — still described, still counted."""
    if key and ext in PARSE_SERVICE_EXTS:
        text = parse_service_convert(path, key)
        if text:
            return text, "parse-service", ""
        note = "parse service unavailable or returned empty; fell back local"
    else:
        note = ""

    handler, fn = LOCAL_HANDLERS.get(ext, ("local-text", extract_text_sniff))
    text = fn(path)
    if text is None and fn is not extract_text_sniff:
        text = extract_text_sniff(path)
        handler = "local-text"
    if text:
        return text, handler, note
    return "", "needs-model", (note + "; " if note else "") + \
        "no local extractor produced text — agent must read the file directly"


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--input", type=Path, required=True,
                    help="corpus root — read-only, never written")
    ap.add_argument("--output", type=Path, required=True,
                    help="room root holding _migration/")
    ap.add_argument("--parse-service-key", default=os.environ.get("LLAMA_CLOUD_API_KEY"),
                    help="optional; absent -> local chain (the designed fallback)")
    args = ap.parse_args()

    census_csv = args.output / "_migration" / "census.csv"
    if not census_csv.is_file():
        print(f"FATAL: {census_csv} not found — run census.py first (Pass 0 "
              "precedes Pass 1; the cache is keyed on its hashes)")
        return 1
    md_dir = args.output / "_migration" / "markdown"
    md_dir.mkdir(parents=True, exist_ok=True)

    rows = list(csv.DictReader(census_csv.open(encoding="utf-8")))
    for r in rows:
        r.setdefault("converted", "")
        r.setdefault("conversion_note", "")

    seen: dict[str, tuple[str, str]] = {}  # sha -> (handler, note)
    converted = cached = 0
    by_handler: dict[str, int] = {}

    for r in rows:
        if r["junk"]:
            continue
        sha = r["sha256"]
        if sha in seen:
            r["converted"], r["conversion_note"] = seen[sha]
            continue
        md_path = md_dir / f"{sha}.md"
        if md_path.is_file() and r.get("converted"):
            seen[sha] = (r["converted"], r["conversion_note"])
            cached += 1
            continue
        src = args.input / r["original_path"]
        text, handler, note = convert_one(src, r["extension"], args.parse_service_key)
        if text:
            md_path.write_text(text, encoding="utf-8")
            converted += 1
        r["converted"], r["conversion_note"] = handler, note
        seen[sha] = (handler, note)
        by_handler[handler] = by_handler.get(handler, 0) + 1

    with census_csv.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["original_path", "size_bytes", "extension",
                                          "sha256", "junk", "converted",
                                          "conversion_note"])
        w.writeheader()
        w.writerows(rows)

    print(f"convert: {converted} converted, {cached} already cached "
          f"({len(seen)} distinct hashes)")
    for h in sorted(by_handler):
        print(f"  {h}: {by_handler[h]}")
    flagged = [r["original_path"] for r in rows
               if r["converted"] == "needs-model" and not r["junk"]]
    if flagged:
        print(f"  needs-model ({len(set(flagged))} distinct paths — the agent "
              "reads these directly):")
        for p in sorted(set(flagged))[:20]:
            print(f"    - {p}")
    print(f"  -> {md_dir}  (census updated in place)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
