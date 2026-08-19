# file_system_organizer

An agent-operated method for turning an uncurated document drive into a
self-describing file system — derived from the corpus itself, never imposed.
The agent reads the rulebook below and runs the nine passes end-to-end: the
structure is derived **on paper first** (the proposal ships in `_migration/`
as the run's explanation), then the room is built and reconciled. Your
originals are never touched, so review the finished room — rejecting it costs
a re-derive, never your data. Built and validated with Claude Code; the
method is plain markdown, and any comparably capable agentic CLI can run it,
on either its subscription or API-key meter.

> **A note on the worked example.** The Hephaestus Energy portfolio that
> appears throughout this package — and its assets aetna, lemnos, volcana,
> and helios — is fictional: a fabricated demonstration corpus built to
> exercise this method, tied to no real company. Real-world company names
> (GE, DTE, Zurich, Macquarie, and others) appear as counterparties for
> realism only; every document referencing them is fabricated, and nothing
> in this package describes any real company, transaction, or set of facts.

## Start here

Two steps and one paste — the agent handles everything else, including
asking you for the paths and keys it needs.

1. **Open your agent where you already use Claude** — Claude Code is the
   natural fit (the agent needs to read your files and run this package's
   scripts; a chat window without file access cannot). Your regular
   subscription works: on a large corpus the run may pause when a session
   usage cap is reached and continue when it resets — every pass restarts
   from the `_migration/` record, so nothing is lost. To run uninterrupted
   instead, either **enable extra usage** on your plan (where offered) so
   the run bills through the cap rather than pausing, or launch Claude
   Code with an API key (`ANTHROPIC_API_KEY` in your environment) to bill
   per token from the start. Either way, the census-based estimate is
   shown before anything is spent.
2. **Paste this:**

```
You are the organizing agent. Turn an uncurated document drive into a
self-describing file system using the method shipped in this package.
Read rulebook/execution_rules.md first and follow it exactly — the nine
passes, the observation schema, derivation, the stopping rules.
principles.md and filing_standard.md are the law every room obeys;
document_universe.md and hephaestus_routing_sections.md are priors —
harmonize against them, never copy them, and log every deviation.

Start by asking me, one at a time, for what you need, then handle the
setup yourself:
1. The folder to organize. You will open it read-only and never write,
   move, rename, or delete anything in it — tell me so.
2. An empty destination folder for the organized room.
3. Whether I have a LlamaParse key (optional — it upgrades extraction of
   scanned documents, and documents would leave this machine; if I have
   never heard of it, tell me to ignore this — local extraction is the
   default and nothing leaves my machine).

Verify the paths, note which optional extractors are installed, run the
census (free and local), and come back to me once with: file and page
counts, the estimated cost at API rates, and — only if I gave a parse
key — the explicit confirmation that documents will be uploaded to a
third party. When I say proceed, run the method end to end with no
further pauses, each pass a fresh context working from the _migration/
artifacts. Finish with the gates green, the input re-hashed and proven
untouched, and the end-of-run report (execution_rules, Part VII) written
to _migration/report.md and delivered as the run's closing message. Then
complete the handover (execution_rules, Part VIII): offer to install the
custodian — two questions, artifacts generated for my approval, nothing
scheduled without me.
```

That is the whole interface. The sections below are the map of what you
just downloaded.

## What's in the box

| kind | files | what you do with it |
|---|---|---|
| **RULES** — obeyed | `rulebook/principles.md` · `rulebook/filing_standard.md` · `rulebook/execution_rules.md` | The law every derived room obeys, and the method that gets you there. Start with `execution_rules.md`. |
| **PRIORS** — harmonized against, never obeyed | `rulebook/document_universe.md` · `rulebook/hephaestus_routing_sections.md` | The IPP research and a complete worked-example room. They seed the derivation warm; your corpus overrules them by showing evidence. |
| **TOOL** — runnable | `census.py` · `convert.py` · `collide.py` · `project.py` · `migrate.py` · `reconcile_run.py` + the gates below | The mechanical passes. Arithmetic only — every judgment stays with the agent, in view. |
| **PROMPTS** — paste-able | the **Start here** block above · `qa_prompt.md` | Run the method end to end · question the finished room. |
| **CUSTODIAN** — installed into the room | `custodian/` — `README.md` + `daily_prompt.md` + `monthly_prompt.md` | The maintenance loop's payload: lands in your room's `_custodian/` (the README with the folder at build, the briefs at handover). The folder explains itself. |

## Inputs (the whole interface)

1. `--input` — the corpus to organize. **Opened read-only and never written**;
   proven at the end by a full re-hash.
2. `--output` — one destination, chosen **outside this package's folder**
   (your documents never belong inside the tool's own tree). `_migration/`
   (the run's complete audit record) is created there first and the
   organized tree grows around it.
3. Model access — the operating agent's credentials: a Claude subscription
   session, or an API key (`ANTHROPIC_API_KEY`) billed per token.
4. *Optional:* a parse-service key (`--parse-service-key` /
   `LLAMA_CLOUD_API_KEY`). An upgrade, not a dependency — without it,
   conversion falls back to local extractors and nothing leaves your machine.

## Requirements

- **Python 3.10+** on Windows or Linux. The core runs on the standard
  library alone.
- **Optional extractors** — install any subset; whatever is missing falls
  back down the conversion chain (parse service → local extractor → the
  model reading pages directly → flagged, still described, still filed):
  `pypdf` (PDF) · `python-docx` (Word) · `openpyxl` (Excel) ·
  `python-pptx` (PowerPoint) · `llama_parse` (the optional parse service).

## The run

```
python tools/census.py       --input CORPUS --output ROOM     # Pass 0  every file a row
python tools/convert.py      --input CORPUS --output ROOM     # Pass 1  markdown, page markers
    (agent) describe                                          # Pass 2  one observation per document
python tools/collide.py      --output ROOM                    # Pass 3  hash groups, similarity, series
python tools/project.py      --output ROOM                    # the aggregates derivation reads (D1-D5)
    (agent) adjudicate -> derive -> converge                  # Pass 4-6  ... structure-proposal.md
python tools/migrate.py      --input CORPUS --output ROOM --execute   # Pass 7  copy, rename, companions
python tools/reconcile_run.py --input CORPUS --output ROOM    # Pass 8  count in == count out
```

The **Start here** block above is the paste-able form of this run; the
end-of-run report your agent finishes with is specified in Part VII of
`rulebook/execution_rules.md`.

The full method — the observation schema, derivation D1-D6, stopping rules,
and the interface contract — is `rulebook/execution_rules.md`.

## The gates (run any time, after the room exists)

```
python tools/check_rulebook.py --instance ROOM  # law <-> disk <-> registry agree
python tools/stamp_readmes.py  --instance ROOM  # every governed folder's README
python tools/gen_map.py        --instance ROOM  # 03_Index/MAP.md from the registry
```

Everything specific to *your* room is declared in **your room's own law** —
`ROOM/04_Rulebook/routing_sections.md`, authored from the approved proposal at
Pass 7 (the worked example demonstrates the format): an `**Assets:**` header
line (asset codes + technology types that `applies:` tags expand against), a
`**Shared-doctypes:**` line (codes deliberately owned by more than one
section), and `<asset>` placeholders in section paths marking where assets
live. The tools carry no knowledge of any particular room; `--sections PATH`
overrides the default resolution.

## After the build — the custodian

An organized room stays organized because a daily agent keeps it that
way. The build's own last act installs it — the handover
(`rulebook/execution_rules.md`, Part VIII): two questions, then the agent
installs the `custodian/` payload into the room's `_custodian/` and you or
your IT team register the schedule. The folder explains itself — its
README travels with it, covering the morning report you'll read, the
monthly deep review, and everything that lives there. And `qa_prompt.md`
is how you question the finished room: paste, point, ask.

## Guarantees

- The input is never written, moved, renamed, or deleted — re-hashed and
  proven at Pass 8.
- Nothing is silently dropped: every file present at the start has exactly one
  recorded outcome at the end (filed / duplicate-of / excluded with reason /
  flagged for you).
- `_migration/` is the complete, self-contained audit record of how your
  system was built — and yours to archive or delete once you're satisfied.
