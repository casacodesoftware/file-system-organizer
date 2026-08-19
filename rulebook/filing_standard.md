# Filing Standard — The Generic Rulebook

The operative rules every room obeys, independent of what corpus it holds: the registry schema, how controlled vocabularies work, the naming convention, the universal filing referees, the change protocol, cut profiles, the custodian guarantees, and stamp semantics. [principles](principles.md) carries the *why* behind every rule here; a room's own routing law — one section per folder, with its doctype vocabulary — is an **instance artifact** the agent derives per [execution_rules](execution_rules.md) and files at the room's `04_Rulebook/` ([hephaestus_routing_sections](hephaestus_routing_sections.md) is the worked example).

**Who reads this:** the organizing/custodian agent (with the room's routing sections, its instruction base), and humans changing the rules — every change to generic filing behavior is an edit here; every change to *this room's* routing is an edit to the room's sections file; instance READMEs are stamped artifacts and say so in their second line.

---

## The registry

One registry: **`03_Index/document_registry.csv`** — one row per filed document, **facts only, set once at filing** (never state: nothing in a row may require future maintenance to stay true). It is a generated view — compiled by the custodian from per-document companions (or, where a corpus is pipeline-built, emitted by the build pipeline) — and is never hand-edited.

| Column | Definition |
|---|---|
| `file_path` | Relative path from the room root — **the document's identity** and its provenance seam (`dim_source.source_uri` verbatim when a value is extracted to a database) |
| `document_type` | Kebab-case code from the room's controlled vocabulary (each routing section lists the codes it owns) |
| `domain` | The room's topical findability axis — a closed domain vocabulary (folders answer *where it lives*; the domain answers *what it's about*) |
| `counterparties` | Semicolon-separated list, primary first (the primary also appears in the filename; the full list lives only here) |
| `document_date` | The date the document declares for itself — execution / issue / as-of. Empty for living documents (see the date rule) |
| `summary` | One line — the grep payload that makes a binary file findable |
| `tags` | Optional, open vocabulary, kebab-case — adaptive annotation only; nothing load-bearing rides on tags |
| `master_agreement` | Only for instruments executed under a master: the master's `file_path` stem. Set once, pure navigation |

**Asset scope is derived from the path**, never stored: `02_Assets/<code>/…` → that asset; `01_Portfolio-Wide/…` → portfolio. The one exception is `02_Assets/_multi-asset/…`, where the path says *shared* and the companion's `asset_codes` list says which.

**Companions.** Every filed document carries a sibling markdown file (`<same-name>.md`): YAML frontmatter holding the registry fields plus companion-only facts (`original_filename`, `asset_codes` for multi-asset docs, full counterparty list), body holding **the document's converted text with its page boundaries preserved** (`<!-- page: N -->`), so a citation can name a page rather than gesture at a file. The body is format-appropriate: full text for documents, and for spreadsheets and decks a structural summary — sheet or slide inventory, headers, dimensions, notable values. Analyst notes append below it. The companion is a superset; the registry compiles only its core fields.

The companion is what makes a **scanned** document findable at all — a scan is an image, so without a text sibling no grep reaches it and every question would require re-reading the binary. That is the same property P16 claims for text adjacency, stated at full strength. The conversion pass that produces the body is defined in [execution_rules](execution_rules.md) (Pass 1).

Companions are born at first agent contact (discovery, inbox routing, or the sweep registering a direct-filed document); a bulk-loaded corpus gains them as the custodian first touches each file. Companions are excluded wholesale from any share or diligence cut (`*.md`).

**`03_Index/` contains exactly two files**: the registry and **`MAP.md`** — a generated overview (tree, per-folder counts, recent changes, the registry column key) refreshed by the sweep. Neither is ever hand-edited; the map cannot drift from the registry because it is computed from it.

**`04_Rulebook/` is `03_Index/`'s authored sibling** — the boundary is generated vs. authored: `03_Index/` holds facts about the corpus, rebuilt by every sweep, never hand-edited (P17); `04_Rulebook/` holds the rules the corpus is filed under — the stamped copies of this standard and the principles, the room's routing sections with its vocabulary, the onboarding guide — `dated: living`, edited only through the change protocol. One folder holding both edit disciplines is the confusion P17 exists to prevent.

---

## Controlled vocabularies — how they work

Every room runs on closed vocabularies with a change protocol (P18). The standard defines their mechanics; the **values** are the room's own, derived from its corpus and recorded in its routing sections (for an IPP portfolio, [document_universe](document_universe.md) carries the researched starting vocabulary — 15 domains, ~120 document types — that derivation harmonizes against).

**Domains** — the topical metadata axis, a closed list; adding one is a change-protocol event.

**Document types** — the room's doctype vocabulary is the union of the `Doctypes:` lines in its routing sections: each code belongs to exactly one section (its folder home), which is what makes the domain↔folder crosswalk complete and checkable. Codes are kebab-case. Two attributes qualify a code where the default doesn't hold:
- `dated: living` — the document maintains current state in place and **must not** carry a date in its name (default is point-in-time: the name transcribes the date the document declares).
- `applies:` — the asset types where the code occurs (default `all`; a battery has no `title-v-permit`).

**Qualifiers** (the optional final name slot): `executed` · `conformed` · `amd-1`, `amd-2`… · `draft-1`, `draft-2`… · a deal identifier. Every numbered qualifier hyphenates the same way. Semi-open — the sweep flags unrecognized patterns. See **Version history** below for what the version qualifiers mean and where those documents live.

---

## The naming convention

```text
[code]_[doctype]_[counterparty]_[YYYY-MM-DD]_[qualifier].[ext]

aetna_ppa_dte_2023-12-15_executed.pdf
hem_isda-confirm_macquarie_2025-03-21_sum25-hrco.pdf
hem_isda-master_macquarie_2021-03-10_executed.pdf
multi_om-agreement_naes_2024-01-15_executed.pdf
```

1. **`code` = the executing entity** — the same referee that places the file: an asset code for ProjectCo paper, the entity code for parent-entity paper, `multi` for documents executed jointly by/for multiple named assets (membership lives in the companion/registry — never enumerate asset codes in a filename). For paper **issued or countersigned to** an entity — permits, certificates, authorizations, counterparty-issued statements — the code is the entity **whose paper it is**; the issuer is the counterparty.
2. **`doctype`** from the room's controlled vocabulary.
3. **`counterparty`** — the primary counterparty only; the full list lives in the registry. Recurring streams drop it where redundant: `aetna_pjm-invoice_2026-06.pdf`, `aetna_daily-report_2026-07-15.pdf`.
4. **The date rule: the name never invents a date — it transcribes the one the document declares** (execution, issue, or as-of). A document that declares no date is a living document and takes no date. A recurring document names the **period it reports on** (as-of), never its issue date — July's report is a July document even when issued in August, because the period is what people search by. The doctype's `dated:` attribute is the sweep's expectation for anomaly flagging (an undated `ppa` → flag; a dated `contact-roster` → read as a snapshot exhibit). A point-in-time document whose date is genuinely unrecoverable: best-evidence date + flag.
5. **URI-safe, always**: lowercase, hyphens, no spaces, no `& # % ( )`. Paths must work verbatim as `dim_source.source_uri`.
6. **Amendments and versions file beside their parent** under `amd-N`/version qualifiers — never overwrite a filed document. Adjacency plus the documents' own effective-date language answer "which governs"; no index column is needed for it.
7. **The original filename is evidence**: renaming happens at filing, and the companion records `original_filename` — people search by what they remember, and the agent answers old names.

---

## Pointer stubs — the cross-reference layer

One document, one physical home, ever. When a document has more than one legitimate audience — a position traded at the entity level but allocated to an asset, a document executed jointly by several assets — the *other* audiences get a **generated pointer stub**: a markdown file at their would-be home (`_allocated-positions.md`, `_shared-documents.md`), one entry per document, each carrying a **relative link**, a one-line description, and the **basis** for the cross-reference. Stubs are maintained by the sweep from registry tags and are never hand-edited (P17) — regeneration is what lets a pointer promise currency when a hand-kept one could only rot (P15).

Why markdown and not filesystem shortcuts: a `.lnk` stores an absolute path (breaks the moment the room moves or is handed over), cannot carry the basis, is invisible to grep and diff, and exists only in Windows Explorer. Binary shortcuts remain on the junk list without exception.

**Evidence moves pointers, never files.** A stub entry is cheap and reversible, so it may rest on tiered evidence — an explicit clause, a separate allocation paper filed beside its subject, or corroborated secondary sources — with the tier recorded in the basis. Placement never rests on interpretation.

### Version history

**Drafts are documents, not duplicates.** A superseded draft answers a question the executed version cannot: *what did we give up, and when did we give it up?* Two years later that is what a negotiation post-mortem, a dispute, or a renewal reads. Superseded versions are therefore kept, filed, and registered like anything else — never deleted, never swept onto an exclusion ledger as redundancy.

- **Where.** Adjacent to the governing document, in the same folder. The shared `code_doctype_counterparty` prefix clusters the whole family in any sort order, so the negotiation history is visible at a glance without opening anything.
- **Which one governs.** The qualifier says so: `executed` governs; absent an execution, the latest dated version governs. `conformed` marks a clean copy incorporating executed amendments — it restates, it does not supersede.
- **Dates.** Each version transcribes *its own* declared date (rule 4), because a draft circulated in February is a February document. The executed version's date is not retroactively applied to the drafts that preceded it.
- **What is not version history.** Byte-identical copies of the same document in several folders are redundancy — one canonical copy is filed, the rest are excluded with a reason. The test is content, not filename: `PPA_FINAL_v2 (2).pdf` is a duplicate if its bytes match a filed document, and a version if they don't.

**Why this doesn't violate "catalog facts, not state" (P15).** *This document is draft 2* is true forever at write time — a draft never becomes executed; the executed version is a different document. What the rulebook refuses to record is a mutable `status` field that must be revised whenever the world moves, which is the promise that turns a finding aid into a failed contract-management system.

---

## Universal filing referees

The referees that hold in every room; a room's own cross-cutting referees (its blurred-boundary adjudications, P9) live in its routing sections:

- **Executing entity decides the level.** Parent-entity paper → `01_Portfolio-Wide/`, regardless of how many assets it touches. One ProjectCo → its asset. Executed jointly by/for multiple named ProjectCos → `02_Assets/_multi-asset/` (same category skeleton, materialized on demand). Never two copies of a document; relationships live in registry data.
- **Source vs. work-product.** What the world executed or issued files in the content categories; what the team made about it (models, memos, decks, decision analyses) files in `Work-Product/` — one folder to exclude in any share.
- **When no rule fits**, that is a signal, not a storage problem: file at the closest match, flag it, and let the misfit review decide whether a category is born or a line is redrawn. There is no Misc, no parking lot, no escape-hatch folder — anywhere, ever.

---

## The change protocol

- **New doctype**: discovery or the sweep meets a document no code fits → files it under the closest code and emits a **proposal** (suggested code, evidence, suggested folder home). Human approves → one edit to the room's routing sections (the code joins its section's `Doctypes:` line). Codes are never deleted — **deprecate with a successor** (`old → new` noted there); the sweep migrates companions and registry mechanically.
- **New folder**: nobody invents a folder. An unrecognized folder found by the sweep is flagged as a proposal, not adopted. A substantial misfit triggers a **category review**: apply the category-worthiness criteria ([principles](principles.md)), consider whether the birth redraws neighboring boundaries, and if structural —
- **Structure changes are migrations, not edits**: proposed → approved → executed by the custodian in one pass (folders, registry, companions, MAP, re-stamped READMEs) with a **rename ledger** re-pointing every citation.
- **Numbering: numbers order, paths identify. Additions append — never insert. Deletions leave their gap. Renumber only as a migration event (P12).**
- **Deferred decisions** go on the structure watchlist with a revisit trigger — never silently dropped, never accumulating forever.

---

## Cut profiles

A share or diligence cut is assembled by the agent from a named profile, reviewed by a human as a file manifest before anything ships. Confidentiality is not a per-document label (it doesn't discriminate — everything is confidential to outsiders; cuts are audience-relative); it is a profile.

| Always excluded, every profile | Why |
|---|---|
| All companions (`*.md` beside documents), `03_Index/`, `04_Rulebook/` | Internal metadata, rules + notes |
| `Work-Product/` (asset and portfolio) | What the team made — never ships by default |
| The correspondence category | Default-exclude; profile may include named items |

Starter profiles (tuned per event): **buyer** (full source set minus the always-excludes), **lender** (financing, offtake, fuel, interconnection, permits, insurance, financials as the credit agreement requires), **auditor** (financials, distributions, tax, plus named contracts). A profile names include/exclude by category and doctype; the manifest is the approval surface.

---

## The custodian and the sweep

The guarantees, stated once (the handover that installs the custodian: [execution_rules](execution_rules.md), Part VIII; the installed home explains itself — every room's `_custodian/README.md`): the registry's truth is **never human discipline** — a **custodian**, running daily (full-tree access; personal instances inherit each user's own permissions), drains `00_Inbox/`, diffs disk against registry (delta only: new/moved files), registers direct-filed documents, sanity-checks placements, **verifies every filed document has a companion and generates any that is missing**, regenerates the registry and `MAP.md`, re-stamps READMEs where the rulebook changed, checks watchlist triggers, and emits a **morning report** — filings made, flags raised, proposals awaiting a human yes. Humans review; agents work. The inbox is a convenience (the sanctioned handoff); the sweep is the guarantee; **empty-at-rest is the visible health metric**.

**The custodian's own artifacts live in `_custodian/`** — room metadata beside `_migration/`, pre-created when the room is built and excluded from every cut: `reports/` (the morning reports, one per run), `proposals/` (pending change-protocol proposals, one file each, removed when ruled), `watchlist.md` (deferred decisions with their revisit triggers), and `rename_ledger.csv` — appended on every approved move or rename of a filed document (date, old path, new path, the rule or approval behind it, citations re-pointed). The migration's reconciliation proves the build **once**; afterwards, steady-state truth is the gate plus the sweep, and the rename ledger is the chain of custody between them.

**The autonomy boundary** — what the custodian does alone, and what waits for a yes:

1. **Generated artifacts are autonomous.** The registry, `MAP.md`, stamped READMEs, pointer stubs, companions — the sweep regenerates them without asking (P17 as policy).
2. **Conforming any artifact to clear law is autonomous** — including renames of filed documents: rename ledger written, citations re-pointed mechanically, gates green in the same motion.
3. **Authored law is always a proposal.** Nothing in `04_Rulebook/` changes without a human yes; a proposal carries its evidence and a suggested edit.
4. **The guard.** Where the law is ambiguous or self-contradictory — or where the deviation might be evidence the *law* is wrong rather than the file — the custodian proposes instead of picking; any interim placement chooses **self-evidently wrong over plausibly wrong**, so the stopgap is visible instead of camouflaged.

**Two cadences.** Daily is the delta — the sweep above. **Monthly is the deep review**: a full registry↔disk reconciliation, the proposal backlog reviewed *with* the human, watchlist triggers checked, and the category-worthiness re-checks — has a conditional earned its wall, has a stream earned its shard? Facts change daily; structure changes monthly, and only as migrations (P12). The monthly's **mechanical pass** may itself run scheduled — it produces the review packet and changes nothing structural; **the rulings are always a session with the human**, and approved changes execute under the boundary.

---

## Stamp semantics

`stamp: yes` sections of the room's routing file become physical `README.md` files in the instance — **where a real routing decision or local convention lives** (containers, categories, decision-rich subfolders). Leaf folders whose name says it all, and date shards, carry no README; their one-line rules live in the parent's section (each README points exactly one level down, never two). Every stamped README opens:

```text
# <role line — e.g. "Routing — 02_Contracts">
Stamped from `04_Rulebook/routing_sections.md` §<n> — edit the rulebook, not this file.
```

**The three flag values, and what absence means.** `stamp: yes` — the folder is part of the room's skeleton: it exists everywhere its `applies:` tag reaches, so a missing folder is a defect and the stamper says so. `stamp: no` — no README; the rule lives one level up. `stamp: on-birth` — the folder is **conditional**: it comes into being only where evidence brings it, and it is stamped in that same motion. A conditional's absence is not a defect but a statement — *this asset has no hedge book* — so nothing warns.

That distinction is the skeleton/conditional split made declarable in a room's own law rather than left in a migration document that gets deleted. A room whose conditionals are flagged `yes` will warn forever about folders it is correct not to have; one whose skeleton is flagged `on-birth` will stay silent about a category that genuinely went missing. Getting it right is how the room keeps checking itself after the run that built it is forgotten.

---

## Related

- [principles](principles.md) — the 29 principles + category-worthiness criteria this standard operationalizes
- [hephaestus_routing_sections](hephaestus_routing_sections.md) — the worked-example room's routing law (instance artifact, carried as a prior)
- [document_universe](document_universe.md) — the IPP research prior: domains, document types, the example tree
- [execution_rules](execution_rules.md) — the method that derives a room's routing sections from its corpus
- `check_rulebook.py` — the completeness gate
