# Execution Rules — How a Mess Becomes the System

The method file of the rulebook — the one that turns rules into a procedure. [principles](principles.md) carries the *why*; [filing_standard](filing_standard.md) carries the generic rules every room obeys; [document_universe](document_universe.md) and [hephaestus_routing_sections](hephaestus_routing_sections.md) carry the **prior** — the IPP research and the worked-example room the derivation harmonizes against. None of them says how you get from a drive nobody has curated in nine years to a finished room with its own routing law. This file does.

**Who reads this:** the organizing agent, on its first contact with a corpus it has never seen; the custodian, every time a document arrives afterward; and humans changing how discovery works — every change to the method is an edit here, nowhere else.

**The shape of the answer.** A corpus is read once, per document, into a fixed schema. Everything after that — grouping, taxonomy derivation, placement, naming — runs against that schema and never against the documents again. That single property is what makes the method affordable at 5,000 documents and iterable at any size.

**The prior seeds; the corpus decides.** Derivation starts warm — vocabulary and grouping harmonize against the shipped prior and extend where the corpus demands, with every deviation logged. The prior is never obeyed: the category-worthiness criteria still gate every category, and the corpus overrules the prior only by showing evidence. Harmonize-and-extend, never copy.

**Machine conventions:** execution principles are numbered **E1–E8** so they never collide with [principles](principles.md)' **P1–P29**. Derivation steps are **D1–D6**. Runtime stages are **Passes 0–8** — not to be confused with any project milestone.

---

## Part I — The method principles

These are principles of *derivation*. [principles](principles.md)' twenty-nine describe what makes a file system good and would hold if a human did the filing; these describe what makes the process of getting there correct, and they only matter because an agent is doing it.

**E1 — Extract once, against every decision you will have to make.**
The per-document schema is designed backwards from its consumers: placement level, category, interior, version state, series membership, naming, registry. A field no decision needs is surplus. A decision with no field means re-reading the corpus. At scale the read is the expensive pass and you get exactly one.

**E2 — Workers observe; brains decide.**
The test for whether something belongs in the observation schema: *can this be answered from this document alone, knowing nothing about the rest of the corpus?* Anything requiring corpus-wide knowledge is a decision, and decisions are made once, centrally, with everything in view. A worker must not be able to produce an answer that later needs reconciling — the schema is what makes that structurally impossible rather than a coordination problem.

**E3 — Observations are written once; decisions are rewritten freely.**
Observations are immutable after Pass 2. Decisions are regenerated in full on every iteration. This is what makes convergence affordable: re-deriving the taxonomy ten times re-reads the observation table ten times and the documents zero times.

**E4 — Constrain the schema, not the vocabulary.**
Fixed fields, written field definitions, worked examples; free values. Parallel readers do not diverge dangerously on synonyms — they diverge on *granularity* ("contract" versus "ISDA Master dated 2019 between X and Y"), and only a fixed shape prevents that. The prior enters at **harmonization** (D2), never at observation: a worker who has memorized a code list stops reporting what the document says and starts pattern-matching to the list, which is how a prior quietly becomes an answer key.

**E5 — Make it collide before you make it think.**
Finding duplicates by reading is a pairwise question asked of a linear mechanism: it degrades at hundreds of documents and fails at thousands. Hash and fingerprint first so identical and near-identical documents collide mechanically, then hand a model only the collisions. What can be proven is never guessed.

**E6 — Converge on placement, never on vocabulary.**
Two labels that route to the same folder are not a disagreement worth resolving — the difference is invisible in the output. Merge labels only where the merge changes where a document goes. The vocabulary is an intermediary; the file system is the goal, and it is the only thing convergence is measured against.

**E7 — Derive on paper before anything is built.**
The structure is proposed as a document — categories, boundaries, interiors, referees — while every file is still where it started, and the proposal ships in `_migration/` as the run's explanation. The run does not pause there: the input is read-only and the output is copies, so nothing irreversible ever happens, and a built room is a better review surface than an abstract taxonomy — review it standing, and reject it by re-deriving (decisions are rewritten freely, E3) and re-routing. An operator who wants a pre-build checkpoint stops after Pass 6 and reads the proposal; the artifact is identical either way.

**E8 — Nothing is deleted and nothing is silently dropped.**
Every file present at the start has exactly one recorded outcome at the end: filed here, duplicate of that, excluded for this reason, or flagged for a human. Redundancy is excluded with a reason, never removed. A file the method cannot read is still described, still placed, and still accounted for.

---

## Part II — The observation schema

Fixed. It does not vary by corpus, asset count, or corpus size — a hundred documents in one asset and five thousand across six use the same fields. One observation per **distinct document** — byte-identical copies share it, keyed on `sha256`; the census carries every copy's path, and decisions still give each copy its own outcome. YAML frontmatter, one file per hash, written to `_migration/observations/`.

### Block A — OBSERVED

Written by a worker from that document alone. **Never revised.**

| field | definition | example |
|---|---|---|
| `original_path` | Where the file was found, relative to the input root, verbatim | `Aetna/Contracts/FW_ PPA for signature.pdf` |
| `original_filename` | The name it arrived under. People search by what they remember (P19) | `FW_ PPA for signature.pdf` |
| `sha256` | Content hash of the source file, written by the census |  |
| `doctype_label` | What this document **is**, in the worker's own words. Free text — no code list is imposed at this stage | `power purchase agreement` |
| `doctype_evidence` | The phrase in the document that establishes the label. Makes every classification auditable and every later merge checkable | `"POWER PURCHASE AGREEMENT, dated as of December 15, 2023, by and between…"` |
| `topic` | What it is **about**, free text. Harmonized into a domain later | `offtake` |
| `executing_entity` | The entity that signed or issued it, **verbatim as the document names it** | `Aetna Energy Center, LLC` |
| `counterparties` | Every other named party, primary first | `DTE Energy Trading, Inc.` |
| `allocation_evidence` | The **operative** clause saying whose paper this is, **verbatim** — an allocation, agency, or account designation. Never recitals, background references, or party descriptions. Empty when the document is silent. Feeds the allocation tags and pointer stubs ([filing_standard](filing_standard.md), the cross-reference layer) — allocation is metadata about a document, never its address | `"allocated in full to Lemnos Energy LLC under the Energy Management Agreement"` |
| `document_date` | The date the document **declares for itself**. Never inferred, never taken from the file system (P20) | `2023-12-15` |
| `date_basis` | Which date that is: `execution` · `issue` · `as-of` · `none`. `none` means a living document and no date in the name | `execution` |
| `period_covered` | The period a recurring document **reports on** — never a contract's delivery period, term, or effective dates. The primary series signal | `2025-10` |
| `version_marker` | What the document calls itself: `draft-N` · `conformed` · `executed` · `amd-N` · `none` | `executed` |
| `execution_evidence` | Whether it is actually signed — signature blocks present or absent, dates filled or still blank | `signature blocks complete; execution date filled` |
| `summary` | Two sentences. The grep payload that makes a binary findable (P16) |  |
| `confidence` | `high` · `medium` · `low` — the worker's own read of its own answer | `high` |

Two fields carry more weight than their size suggests, and both exist because working backwards from a decision exposed a gap:

- **`executing_entity`** is the referee that appears three times — it decides the placement level, the folder, and the name's code slot (P2). A finished system omits it because the path already encodes it; **during discovery there is no path yet**, so the one fact that determines placement would have had nowhere to live. Discovery-time fields are a superset of registry fields, not the same set. One seam, learned by running: on paper **issued or countersigned to** the portfolio — permits, certificates, authorizations, counterparty-issued statements — the worker still reports the issuer verbatim, but placement and the name's code slot follow **the entity whose paper it is** (the permittee, the certificate holder, the account owner); the issuer lands in `counterparties`. Whose paper decides; who stamped it does not.
- **`execution_evidence`** is what separates a final draft from its executed version when the two are 99.5% identical — a fee number and a signature block. That difference is semantic, not numeric, so it is captured as a **field, not a threshold**.

`asset` is deliberately **not** a Block A field. Mapping *"Aetna Energy Center, LLC"* to the code `aetna` requires the asset roster, and during discovery the roster is itself being discovered. The worker reports the entity verbatim; one brain builds the entity→asset map once, over the distinct entity list.

### Block B — DECIDED

Written later, by a brain, into the same file. **Rewritten on every iteration without re-reading any document.**

| field | assigned by |
|---|---|
| `document_type` | D2 — the canonical code, after harmonization against the seed vocabulary. `doctype_label` remains beside it, so every merge stays auditable |
| `domain` | D2 — canonical topic from the domain vocabulary (the prior's fifteen, extended only through the change protocol) |
| `asset` · `asset_members` | D1 — an asset code, `portfolio`, or `multi` |
| `level` | D1 — portfolio-wide or asset |
| `category` · `interior` | D3–D5 |
| `final_path` · `final_filename` | Route |

### Worked example

```yaml
---
# Block A — observed, never revised
original_path: Aetna/Contracts/FW_ PPA for signature.pdf
original_filename: FW_ PPA for signature.pdf
sha256: 3f5272b9808414b1…
doctype_label: power purchase agreement
doctype_evidence: "POWER PURCHASE AGREEMENT, dated as of December 15, 2023,
  by and between Aetna Energy Center, LLC and DTE Energy Trading, Inc."
topic: offtake
executing_entity: Aetna Energy Center, LLC
counterparties: DTE Energy Trading, Inc.
allocation_evidence:
document_date: 2023-12-15
date_basis: execution
period_covered:
version_marker: executed
execution_evidence: signature blocks complete; execution date filled
summary: Twenty-year fixed-price power purchase agreement for the full output
  of the Aetna facility. Contains the change-of-control consent relied on at
  the 2023 acquisition.
confidence: high

# Block B — decided, rewritten freely
document_type: ppa
domain: offtake_revenue
asset: aetna
level: asset
category: 02_Contracts
interior: Offtake
final_path: 02_Assets/aetna/02_Contracts/Offtake/
final_filename: aetna_ppa_dte_2023-12-15_executed.pdf
---
```

---

## Part III — The nine passes

| | pass | runner | exit condition |
|---|---|---|---|
| **0** | **Census** — walk the input tree; record path, size, extension, `sha256` for every file. Junk identified by the closed list (Part IV) | script | every file has a row |
| **1** | **Convert** — produce markdown for every document, page markers preserved | external service + local extractors | every document has markdown or a recorded reason it does not |
| **2** | **Describe** — one observation file per document, Block A only | fan-out, cheap model | every document has an observation |
| **3** | **Collide** — hash groups, similarity bands, series candidates | script | a cluster list |
| **4** | **Adjudicate** — rule on each cluster: duplicate · version chain · series · unrelated | strong model, one context | every cluster resolved |
| **5** | **Derive** — D1–D6 (Part VI) | strong model | a structure proposal, on paper |
| **6** | **Converge** — re-fit and revise until placement is stable | loop | Part VII |
| **7** | **Route** — build the room and file into it: the tree, the documents, and the room's own metadata layer (below) | script + model | every filed document in place; the room self-describing |
| **8** | **Reconcile** — every census row carries exactly one outcome | script | count in equals count out |

**After Pass 8 comes the handover (Part VIII):** the run closes by installing the room's custodian — or recording the owner's explicit deferral. The build makes the room true once; the custodian is what keeps it true.

**Census runs before Convert, and the order is load-bearing.** The parse cache is keyed on `sha256`, never on path, so byte-identical copies convert **once** no matter how many times they appear, and a re-run converts nothing at all. On a corpus with ordinary duplication that is a meaningful fraction of the conversion cost removed before anything clever happens; it is also what makes the convergence loop free.

**The pass numbers order dependencies, not the clock.** Collide needs only the census and the markdown, and should run as soon as Convert finishes — before Describe — because the describe fan-out consults its output: hash groups, so byte-identical copies are described once, and series candidates, so a recurring stream is sampled instead of read end to end. Adjudication stays after Describe — one strong context, everything in view.

**Convert earns its own pass** because it is the only stage that is external, metered, rate-limited and fallible. It needs its own retry, its own resume, and its own record of what it could not read.

**The markdown is produced once and used twice** — as Pass 2's input, and again at Route, where it becomes the companion filed beside the document with the registry fields prepended as frontmatter. The conversion is not an added cost; it is the read the method was already paying for, with a permanent artifact as its by-product.

**Passes 0, 3 and 8 use no model at all.** They are arithmetic, and arithmetic is what the trust claims rest on.

**Passes are context boundaries.** The artifacts in `_migration/` are the only memory the method needs: an operating agent starts each model pass from a fresh context that reads that pass's inputs — Pass 2's workers read markdown, Pass 4 reads the clusters and the colliding documents, Passes 5–6 read the derivation projections and the priors — never from an accumulated transcript of everything that came before. A context never shrinks, so cost is context × turns and **the turn count is the larger term**: a bounded pass is cheap mostly because it finishes. On an expensive pass, ask what would let it conclude before asking what could be shaved from its inputs. The design pays for the artifacts precisely so the context can be dropped (E1, E3).

### Pass 7, in full — the room describes itself

Route builds more than a tree of filed documents. A finished room is self-describing, and every self-describing artifact is produced here, in one pass:

1. **The tree** — skeleton categories pre-created, conditionals only where evidence exists (P6), `_migration/` already standing, and **`_custodian/` pre-created beside it with its own README** (the package's `custodian/README.md`, installed with the folder so it self-describes from birth) — the custodian's home for morning reports, pending proposals, the watchlist, and the rename ledger ([filing_standard](filing_standard.md), the custodian section). Before the run closes, **`_custodian/watchlist.md` is seeded with the run's deferred decisions** — they must survive `_migration/`'s deletion, and the watchlist is the artifact that outlives it.
2. **The documents** — copied (never moved — the input is read-only), renamed per the naming convention, each with its **companion** beside it: the Pass-1 markdown with the registry fields prepended as frontmatter.
3. **`03_Index/`** — `document_registry.csv` compiled from the companions, and `MAP.md` generated from the registry. Generated, never hand-edited (P17).
4. **The room's routing sections** — the structure proposal rewritten as operative law: one section per folder carrying path, `stamp:` flag, `applies:` tag, Belongs / Not, the referees D6 wrote, and the folder's `Doctypes:` line. **This is how the shipped general rules become instance-specific rules**: [filing_standard](filing_standard.md) is copied as-is; the room's own `routing_sections.md` is *authored from the proposal* in the same section format as [hephaestus_routing_sections](hephaestus_routing_sections.md), which serves as the template and the worked example.
5. **`04_Rulebook/`** — the room's law, assembled: stamped copies of `principles.md` and `filing_standard.md`, the room's `routing_sections.md` (its doctype vocabulary is the union of the sections' `Doctypes:` lines), and the onboarding guide. Not the prior, and not this file — the package keeps what runs, the room keeps what governs it, `_migration/` keeps what happened.
6. **Stamped READMEs** — every `stamp: yes` section becomes its folder's `README.md`, at decision density (P10), per the stamp semantics in [filing_standard](filing_standard.md).
7. **The root `README.md`** — the entry contract (P26), authored last, pointing at the registry, the map, `04_Rulebook/`, and the inbox protocol.

---

## Part IV — The mechanical rules

### Junk — a closed list, deliberately short

`Thumbs.db` · `.DS_Store` · `desktop.ini` · `~$*` lock files · `.lnk` shortcuts · zero-byte files.

Nothing else is junk. Everything the list does not name is **unclassified**, not disposable, and goes to a model. Note what is *not* on the list: `.msg` files are not junk, because an email is sometimes the record rather than a wrapper around one. Junk is excluded with a reason and never deleted (E8).

### Email residue — dispositioned, never parked

An email saved to disk is all the method will ever have: no agent re-enters a mailbox to re-save the chain, so the disposition is made from the file alone plus what the corpus already holds. Three cases, none requiring a human:

| the saved email... | disposition |
|---|---|
| **is the record** — a thread, a notice, negotiated terms in the body | filed as correspondence, like any document |
| **wraps cargo the corpus holds** — its subject or body names a document already filed | excluded by rule: *wrapper of that document* — the redundancy family, by reference instead of by hash |
| **is an empty transmittal, cargo absent** — "see attached", nothing attached, nothing matching filed | excluded by rule — and the absence is a **finding** (`_migration/findings.csv`): the run reports every referenced-but-missing document, because the wrapper is the only trace that it once arrived |

`exclude-by-rule` is the outcome that says *the routing law decided, and it was not junk* — recorded with its reason like every exclusion (E8). Flagging email for a human merely for being email is friction, not caution.

### Foreign catalogs — one room, one registry

A corpus accumulates documents that point at other documents: transmittal wrappers (above), and **catalogs** — a seller's data-room index, a legacy drive inventory, a hand-kept "documents list". The room keeps exactly one catalog, the generated registry (P17); a rival catalog describing a container that is not this room is a stale map the moment it arrives (P15). Two cases, neither requiring a human:

| the catalog describes... | disposition |
|---|---|
| **a closed set the corpus holds as a record** — a closing-binder index beside its closing set, an exhibit list inside its agreement | filed — it is part of the record it enumerates |
| **a container that is not this room** — a dissolved data room, a legacy share drive, someone's manual inventory | **excluded by rule** — after being *mined*: its entries are cross-referenced against the corpus **by document identity**, and every referenced-but-missing document joins the run's findings (`_migration/findings.csv`), the same channel as absent email cargo |

**Mine on identity, never on filename.** A catalog names documents by the names they carried in a room that no longer exists; the corpus holds them under whatever they were called when someone dragged them out of it. Matching entry strings against census paths therefore reports documents as missing that are sitting in the next folder — and a false missing-document finding is worse than none, because it sends someone hunting for something they already have. The cross-reference is made against the **observations** — doctype, counterparty, date, executing entity — which is also why mining is not a census-time operation: a catalog cannot be mined until the corpus has been described.

The distinction is the described set's lifespan, not the word "index": a closing index describes a set fixed at a moment, filed as a unit, and stays true forever; a data-room index describes a tree that stopped existing when the deal closed. Filing the second kind enshrines a map of a room nobody can enter — exactly the maintenance debt P15 exists to refuse — and its residual value, the names of things the drive no longer holds, is extracted by the mining, not by the filing.

### Similarity — one safe band, and only one

| | |
|---|---|
| **Hash-identical** | Duplicate. The **only** safe automatic merge |
| **60% – 99.9%** | Always goes to a model. No exceptions |
| **Below 60%** | Unrelated; nobody looks |

There is no percentage that separates a duplicate from a version, because **the band where drafts live and the band where trivially-different duplicates live are the same band.** A final draft and its executed counterpart can differ by one number and one signature image. A hash covers the whole file's bytes, so any such change produces a completely different hash — which means hashing never wrongly merges a draft into its executed version, and equally means it misses genuine duplicates that were re-saved. Both errors run in the safe direction: it never merges what it should not, it only ever asks for a second look.

### The four cluster types

| type | what it means | what happens |
|---|---|---|
| `duplicate` | Same document, filed more than once | One canonical copy filed; the rest excluded with a reason |
| `version-chain` | Drafts, conformed copies and the executed version of one instrument | All filed, adjacent, qualifiers per the naming convention |
| `series` | One recurring report filed many times | Sampled (below), then filed to its date shards |
| `unrelated` | Collided on a fingerprint, nothing more | Nothing |

**Which duplicate is canonical:** the copy filed with the most intent. A copy inside a structured, topical tree outranks one in a dump folder (`Misc/`, `Old/`, a person's working folder), which outranks an archive copy; exact ties break lexicographically on path. Judged from the original paths, decided per group, logged. The choice never touches content — the copies are byte-identical — it only decides which `original_path` the provenance trail remembers.

### Series — the case that decides whether the method scales

A folder of near-identical documents on a regular cadence is not redundancy; it is a healthy stream, and misreading it as three thousand duplicates is the single most damaging classification error available.

**Detection:** structural similarity with differing values, plus a regular date cadence, plus folder context — a directory of sequentially dated files with one shape is most of the answer before anything is read.

**Handling:** read the first, the last, and a spread of roughly ten in between — enough to learn the template. Generate the remaining observations from the template plus each document's own date and period. **Any document whose similarity falls outside the series band is read individually.** It is not blind sampling: read the outliers, template the rest. Nine years of a daily report costs about twelve reads instead of three thousand.

### Conversion routing

| source | handler | body |
|---|---|---|
| PDF | parse service | full text |
| Word | parse service | full text |
| Excel | local | sheet names, headers, dimensions, notable values |
| PowerPoint | local | slide titles and body text |

**Page markers are preserved.** A `<!-- page: N -->` marker at each boundary is what turns *"somewhere in the fuel supply agreement"* into *"section 4.2, page 7."* Both the parse service and the local extractors know where pages end; the only way to lose that is to discard it.

**The fallback chain**, because conversion fails on something in every real corpus: parse service → local extractor → model reading the pages directly → flagged unreadable. **A document that cannot be converted is still described, still placed, and still counted** — it simply has no companion body, and the reason is recorded in the census (E8).

**Every format gets a companion**, including spreadsheets and decks. A `.xlsx` is a zip of XML and is exactly as unsearchable as a scan; the body differs by format, the existence of the companion does not.

---

## Part V — The migration folder

**`<output_root>/_migration/`** — one underscore-prefixed folder inside the delivered system, created first, in an otherwise empty output root, with the organized tree growing around it. Not a second output location: the user names one destination and everything appears inside it.

```
_migration/
  README.md              what this folder is; safe to archive or delete
  run-manifest.md        the run's inputs: tool version, rulebook file versions,
                         arguments, date, and a snapshot of the prior as used
  census.csv             every source file: path, size, extension, sha256
  markdown/<sha256>.md   converted text, keyed by content hash
  observations/          one file per document — Block A, then Block B
  observations.csv       compiled from observations/ by the operating agent
                         (generated, P17 — arithmetic only; no packaged tool)
  clusters.csv           hash groups, similarity pairs, series candidates, verdicts
  vocabulary.md          the working vocabulary and the merge log (the room's FINAL
                         vocabulary lives in 04_Rulebook/routing_sections.md)
  structure-proposal.md  the derived structure and its reasoning — the run's
                         explanation, and the checkpoint for an operator who
                         chooses to pause before Route
  decisions.csv          regenerated on every iteration
  exclusions.csv         every duplicate and junk file, with its reason
  findings.csv           what the run learned that the room cannot show
  reconciliation.csv     every census row and its single outcome
  report.md              the end-of-run report (Part VII) — the run's last words
```

**`findings.csv` is where the run reports what it knows and cannot file.** A transmittal whose cargo never arrived and a data-room index listing documents the drive no longer holds are the same discovery wearing different clothes: the corpus names a document it does not contain. Excluding the wrapper by rule is the correct disposition and would, on its own, throw that knowledge away — so the naming survives the exclusion, in one table:

| column | |
|---|---|
| `finding` | the kind — `referenced-document-missing` or `reference-unresolvable` (below) |
| `referenced` | the document as the source names it, verbatim — a subject line, an index row, an exhibit label |
| `source_path` | the census path of the file that named it |
| `source_outcome` | how that file was dispositioned, so a reader can see the finding came out of an exclusion |
| `evidence` | the quoted text the reference was read from |
| `searched` | what the run looked for in the census before concluding absence |

**Two kinds, because "gone" and "can't tell" are different claims.** A reference specific enough to search — a document type with a period, a counterparty, or a date — that matches nothing is `referenced-document-missing`, and the run says so plainly. A reference carrying no identifying detail beyond a bare noun ("the confirm", "executed copy attached") is `reference-unresolvable`: the cargo may well be filed under a name that cannot be linked back, and the run does not know. Both exclude their wrapper by rule; only the first asserts a loss. Collapsing them would make the method claim knowledge it does not have, in the one artifact whose whole value is that it doesn't.

Findings are **not** an exception ledger and never gate a run: nothing here is waiting on a human, and a finding is not a failure of the method — it is the method reporting on the corpus. The end-of-run report reads from this table, which is why it is a table.

**The run manifest is what makes the folder a complete audit record.** The outputs alone answer *what was decided*; a future reader asking *why* needs the inputs — and the prior as it stood during this run is the one input not otherwise recoverable from the room, because the package it came from may have moved on and a version stamp in a downloaded copy points at nothing retrievable. Snapshotting it here inherits the folder's lifespan: history, correctly deletable.

**Why observations are files and decisions are a table.** Observations are written once, by many workers in parallel — one file each removes write contention entirely and makes a crash cost one document rather than a batch. Decisions are rewritten wholesale by one brain on every iteration — one table is regenerated in a moment, where rewriting thousands of files ten times would not be. The asymmetry follows from the writer count and the rewrite frequency, not from taste.

**Lifespan is the owner's call**, stated plainly in its README: *this is the record of how your system was built — archive or delete it once you are satisfied.* Nothing in it is copied into `03_Index/` or anywhere else in the taxonomy. The exclusion and reconciliation ledgers earn their trust at the moment of migration, when someone is deciding whether to believe the tool; two years later they describe a tree nobody remembers, and a catalog that describes a vanished tree is exactly the kind of maintenance promise P15 refuses to make.

---

## Part VI — Derivation

The step that turns a pile of described documents into a file system. It is not one problem — it is three nested ones, and solving them out of order is what produces a taxonomy that fits the corpus and nothing else.

### Derivation reads projections, never the observation table

Every question here is an aggregate: D1 the distinct entities, D2 the distinct labels with counts, D3–D4 which types appear under which entities, D5 what recurs and how often. None needs a document's summary — and `summary`, the evidence fields and the hashes are **two thirds of the table's bytes**. `project.py` emits the four projections. The saving is not paid once: whatever a pass loads is re-sent on every later turn of that pass.

**Cut what a pass reads about the corpus; never what it reads about how to think.** An aggregate of data answers aggregate questions; a summary of a principle is only a worse principle.

### D1 — Split by level

Every document is portfolio-wide or asset-owned, decided by its `executing_entity` (P2). Parent-entity paper goes up regardless of how many assets it touches; one ProjectCo's paper goes to that asset; paper executed jointly by several named ProjectCos goes to `_multi-asset/`.

This is first because **these are two separate taxonomy problems.** A HoldCo ISDA and an asset's PPA do not belong in the same category derivation, and mixing them produces categories that serve neither level.

The entity→asset map is built once, by one brain, over the list of distinct `executing_entity` values — never per document.

### D2 — Harmonize the doctype vocabulary, seeded by the prior

Collapse the observation table by `doctype_label` — a corpus of five thousand documents produces a few hundred distinct labels, and a few hundred labels fit comfortably in one context with counts and examples attached. **The taxonomy question operates on the type vocabulary, never on the document population.** That is what keeps derivation affordable at any corpus size.

**Harmonization starts from the seed vocabulary** — the prior's researched codes ([document_universe](document_universe.md)'s ~120 document types, [hephaestus_routing_sections](hephaestus_routing_sections.md)' `Doctypes:` lines). A strong model harmonizes the workers' free labels *toward* the seed: a label matching a known code takes it; semantically near labels are examined, with two or three example documents pulled where the evidence is thin. **A label no seed code covers becomes a candidate new code through the change protocol** — proposed with evidence, never silently minted and never forced into the nearest ill-fitting code. The seed is harmonized against, not obeyed: the corpus extends it wherever the corpus actually differs.

**Merge only where the merge would change routing** (E6). Two labels that land in the same folder cost nothing and are left alone. Where labels straddle a folder boundary, that is where the expensive thinking belongs.

Every merge and every extension is recorded in `vocabulary.md` with its evidence. `doctype_label` survives beside `document_type` in each observation, so no harmonization is unauditable.

### D3 — Derive the category set, per level

Group the harmonized doctypes into candidate categories — **consulting the prior's groupings as the anchor** (the worked example's category set is a defensible answer for a corpus like the one it was derived from) — and test each candidate against the category-worthiness criteria ([principles](principles.md), CW1–CW6). Output per candidate: **name · Belongs / Not · member doctypes · document count.**

**The domain taxonomy is a grouping prior, not a folder plan — and it gets misread as neither.** *Domains are not folders* governs **documents**: it forbids a document's topic choosing its location. D3 groups **types**, and [document_universe](document_universe.md)'s fifteen domains are types grouped by commercial function, each carrying a level marker — a researched answer to this exact question. Fourteen of the fifteen land on a category in the worked example. Consult it.

The folder set still departs from the domain list four ways: a tree adds **containers** a flat list has none of (five contract-side domains under one `02_Contracts/` is a depth decision, P8); **orientation, correspondence and work-product** are no domain's business; **the level cut runs across domains** (parent and project financing are one domain, two folders); and **CW gates on volume** — a three-document domain earns metadata, a sixty-document sub-family earns its own wall.

**The criteria gate; the prior only anchors.** A category the prior carries still fails if this corpus can't fill it (CW3), and a category the prior lacks is still born if this corpus demands it (P7 → the misfit review). Every divergence from the prior's set is logged with its reason — that log is the honest record of what this corpus actually is.

The criteria operate on **doctype groups, never on individual documents.** The chain is: document → doctype → doctype group → folder. A category is a claim about a group of types, not about a pile of files.

### D4 — Test universality

For each asset-level category, count the assets it appears on.

- Present on **every** asset → the skeleton, pre-created for all (P6, CW6).
- Present on **some** → conditional; materialized only where evidence exists.

**Numbers are assigned at the portfolio grain and survive the conditionals.** The category set is numbered once, densely, across the union; a conditional keeps its number on every asset it materializes on, so the same number means the same category on every asset. An asset without the category shows a gap — and the gap is information (*this asset has no hedge book*), never an error. Renumbering per asset to close it would make the same number mean different things on different assets, which defeats the cross-asset habit the numbering exists to build. Root-level categories are numbered densely at birth; gaps appear there only the way the numbering rule allows — a deletion leaves its gap (filing_standard, change protocol).

**Universality is judged at portfolio scope; conditionality at asset scope.** A single-asset solar operator correctly derives a skeleton with no fuel anything. A mixed portfolio derives the union across its assets as the skeleton, and each asset materializes its own interior from its own evidence.

**This resolves by counting, not by domain knowledge.** The agent never needs to know that solar plants do not burn gas. It needs one rule — evidence the conditional (P6) — and a solar asset with no fuel-supply documents never grows a fuel-supply folder. The `applies:` tags in the room's routing sections are a **validator**, not a constructor: if a fuel folder ever appears on a solar asset, the tag catches it.

Note the honest limit: with few assets, "appears on every asset" is weak evidence. Where the count is low, prefer conditional and let the structure review promote a category later (P12) rather than pre-creating on thin grounds.

### D5 — Derive interiors

Within each category, subdivide only where volume and decision density warrant it (CW3, P10). A category holding six documents gets no subfolders. A category holding sixty across four cleanly separable kinds gets four.

**This is where technology-specific structure actually lives.** Categories are universal; their interiors flex (P14) — the same `09_Engineering/` grows turbine specs and heat balances on a CCGT and augmentation plans and capacity-fade tests on a battery, and both share grid-intertie material. `Fuel-Supply/` is born inside `02_Contracts/` on a gas asset and never on a solar one, and neither outcome required knowing anything about generation technology.

Date shards (`YYYY/` or `YYYY/MM/`) are partitions, not structure, and do not count against depth (P13).

### D6 — Write the referees

Every boundary that required a judgment call becomes a written Belongs / Not rule (P9). If a category's boundary cannot be stated in two sentences with at most one referee, it fails CW2 and returns to D3 — an unstatable boundary is a vibe, not a category.

**These referees are the raw material of the room's own law.** At Route, Pass 7 rewrites the proposal — categories, boundaries, referees, `Doctypes:` lines — into the room's `routing_sections.md`, section by section, in the format [hephaestus_routing_sections](hephaestus_routing_sections.md) demonstrates. D6 is where instance-specific rules are *derived*; Pass 7 is where they are *installed*.

**Output of derivation: `structure-proposal.md`** — levels, categories with their boundaries, per-asset conditionals, interiors, and the referee rules, with counts. Nothing has been built yet (E7). This is the artifact that explains the room — and the review surface for an operator who chooses to pause before Route.

### The extension test

Before the proposal is accepted, paper-test it against an asset type absent from the corpus: *where does a wind farm's avian study go? a battery's fire-safety inspection? a hydro license renewal?* If the answer is obvious, the structure generalizes. If it is not, the structure has been fitted to the corpus in front of it, and a category boundary needs widening before anything is filed.

It costs nothing and it is the only guard against deriving something that serves this corpus and no other.

---

## Part VII — Stopping rules

Two loops, and conflating them is how "is it finished?" becomes a matter of opinion.

**The convergence loop — during derivation.** Fit every document into the D3–D5 proposal. What does not fit is the **residue**, and only the residue drives revision: a new category, a widened boundary, or a misfile. Re-fit and repeat.

**Stop when the number of documents changing folder between iterations reaches zero**, or a small stable set that is explicitly flagged for a human. Two supporting signals, both worth reporting rather than hiding:
- The **new-category proposal rate** should decay sharply. A rate that stays flat means the vocabulary is not converging and the corpus is more heterogeneous than one taxonomy can serve — a finding, not a failure.
- **Order sensitivity.** Running derivation with the observation order shuffled should produce the same structure. Where corpus size permits, run it twice.

Iteration is affordable because it re-reads observations, never documents (E3).

**The accounting gate — once, at the end.** Every row in `census.csv` has exactly one row in `reconciliation.csv`: filed at this path, duplicate of that file, excluded for this reason, or flagged. **Count in equals count out.** It is arithmetic, not judgment, and it is what allows *"nothing was lost"* to be said and meant.

### The end-of-run report

What the accounting gate produces for the human: five sections, roughly twenty lines, written to `_migration/report.md` **and** delivered verbatim as the run's final message. The accounting line leads, because it is the claim everything else rests on.

```
THE RUN — <input> → <output>
  <N> files in → <N> accounted: <f> filed · <d> duplicates excluded ·
  <r> excluded by rule · <j> junk · 0 lost
  Your originals: untouched — re-hashed after the run, verified identical.

THE ROOM — <f> documents · <assets> · <k> governed folders
  <top-level folders and per-asset lines, one each, with counts>
  Full tree: 03_Index/MAP.md

FINDINGS (<n>) — documents your corpus names but does not contain
  <top five, one line each, with the naming source>
  (+ <k> more: _migration/findings.csv)

FLAGGED FOR YOU (<n>) — awaiting a yes
  <proposals and interim placements, one line each>

NEXT — read the room's README first · question the room with qa_prompt.md ·
  the handover that follows this report installs the custodian (its home
  explains itself: _custodian/README.md) · the complete build record is
  _migration/ (its README explains each file; yours to archive or delete)
```

Deviations from the prior do **not** appear in the report — they are method-internals to a first-time reader, and they remain fully recorded in `structure-proposal.md` and `vocabulary.md` for anyone who asks.

---

## Part VIII — The handover: installing the custodian

The build's last act, after the report is delivered. A room without its custodian is a room whose registry starts rotting the day the run ends — the sweep is the guarantee (P22) — so **the run is complete when the room is built, reconciled, reported, and its custodian is installed or the owner has explicitly deferred it.** The agent offers and prepares; the owner decides; nothing is ever scheduled without their hands on it.

**Two questions route the installation:**

1. **Is there an IT team — anyone who manages scheduled jobs or servers?** Yes → generate `_custodian/it_handoff.md` from the template below, filled with the room's real details, alongside the artifacts in step 2 — IT schedules the launcher and the handover is done. No ↓
2. **Does this machine have full read/write access to the whole room?** Yes → install locally: write the artifacts below, then present the one `schtasks /Create` command (daily ~11pm, or `/SC ONLOGON` for a machine that sleeps — the sweep is idempotent, so at-logon just catches up each morning) **explained line by line, for the owner to run.** No → the custodian must run from wherever full access lives (typically the manager's machine); permissions are the one thing this design never works around — Tier 2 inherits the user's, Tier 1 needs it all.

**The artifacts.** The room's `_custodian/` already carries its own README, installed with the folder at Pass 7. The handover adds the runnable set, the same in every route:

- **`_custodian/daily_prompt.md`** and **`_custodian/monthly_prompt.md`** — the package's `custodian/` briefs copied in with `<room path>` **and `<package path>`** filled: the briefs run from the room, but the gates they invoke live in the package clone, so the scheduled account needs read access to both. Re-running the handover refreshes them.
- **`_custodian/run_daily.bat`** and **`_custodian/run_monthly.bat`** — the launchers: the package's `custodian/` templates copied in with `<room path>` filled, the same motion as the briefs. Each changes directory to the room, pipes its brief into a headless agent (`claude -p`), and appends the transcript to `_custodian/logs/`.
- **Schedules:** the daily is the one to register (`/SC DAILY /ST 23:00`, or `/SC ONLOGON` for a machine that sleeps). The monthly is optional to schedule (`/SC MONTHLY /D 1`) — its pass produces the review packet and changes nothing, so it may equally run on demand when the morning report notes it is due; the rulings are always a session with the owner.

**Two things an unattended run needs pinned:**

- **Permissions.** A headless run cannot click "allow," so permissions are pre-granted. Under a dedicated service account whose access is the room and nothing else, grant the agent full permissions (Claude Code: `--dangerously-skip-permissions` on the launcher line) — **the account, not the prompt, is the sandbox**. Under the owner's own profile, prefer the agent's saved-permissions allowlist.
- **Model access.** A service account has no subscription login — a scheduled run under one needs `ANTHROPIC_API_KEY` in the account's environment. At-logon under the owner's own profile rides their existing login.

**The IT handoff template:**

```
CUSTODIAN — IT HANDOFF
What:      a daily maintenance agent for the document room at <room path>.
Schedule:  once daily (~11pm local), after the day's filing.
Account:   a service account with full read/write on the room folder and
           read access to the organizer package clone — nothing else. No
           interactive login required.
Job:       run _custodian\run_daily.bat daily (installed at handover — it
           pipes _custodian\daily_prompt.md into the agent CLI, headless).
           Optionally also _custodian\run_monthly.bat on the 1st — the
           monthly review packet; a human rules on it, the job just writes it.
Model:     ANTHROPIC_API_KEY in the account's environment.
Output:    a morning report at _custodian/reports/<date>.md. No human
           action needed unless the report raises a proposal.
Egress:    nothing leaves the machine unless a parse-service key is
           deliberately configured.
```

What the custodian does night to night, what the owner reads, and the monthly cadence are the room's own law ([filing_standard](filing_standard.md), the custodian section) — and the folder explains itself to its owner: every room's `_custodian/README.md`, installed with the room.

---

## Part IX — The interface contract

**Three required inputs and one optional:**

| | |
|---|---|
| `input_path` | The corpus to organize. **Opened read-only and never written** — no observation, no marker, no companion is ever placed beside a source document. Provable by hashing the input tree before and after |
| `output_path` | Where the organized system is built, including `_migration/` |
| model access | The operating agent's credentials — a subscription session, or an API key (`ANTHROPIC_API_KEY`) billed per token. Same run either way; only the meter differs. On a large corpus a subscription session may pause at usage caps and resume from `_migration/` when they reset (passes are context boundaries — nothing is lost); **extra usage (where the plan offers it) or an API key is the uninterrupted meter**. Nothing in the package reads this credential — it belongs to the agent, not the tool |
| *parse service key* | **Optional.** Upgrades extraction quality. Absent it, conversion falls back to local extractors with the model reading directly anything that returns empty |

The parse service is an **upgrade, not a dependency**. Requiring it would put a third-party signup between a user and their first run, and would mean every document leaving their network — a real objection for a portfolio whose contracts are the asset.

**Two gates before anything is spent:**
1. **A cost estimate** — files, pages, and estimated cost — presented before conversion begins.
2. **An explicit egress confirmation** where an external parse service is used: *these documents will be uploaded to a third party.*

**The agent gathers its inputs conversationally at kickoff** — the paths, the optional parse key — verifies them, runs the census (free, local), and may present both gates as **one** confirmation; the user's yes is the last input the run needs.

**Those are the only pauses.** Past them the run goes end-to-end — derive, route, reconcile — and review happens on the built room, with `structure-proposal.md` beside it as the explanation (E7). Rejection is cheap by construction: the originals were never touched, decisions regenerate freely (E3), and re-routing rebuilds the tree. An operator who prefers to approve on paper stops the run after Pass 6; the method permits it and never requires it.

**Deterministic freedom applies throughout** (P27). This method is a strong default, not a straitjacket. Where a corpus demands a deviation, the agent takes it and logs it with its reason. A structure that can only be copied was never understood.

---

## Related

- [principles](principles.md) — the principles (P1–P29) and category-worthiness criteria (CW1–CW6) this method applies
- [filing_standard](filing_standard.md) — the generic rules every room the method builds obeys
- [document_universe](document_universe.md) — the IPP research prior D2/D3 seed from
- [hephaestus_routing_sections](hephaestus_routing_sections.md) — the worked-example room's routing law: the template Pass 7 authors each new room's sections in
