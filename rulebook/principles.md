# The Principles — What Makes a Document File System Work

The transferable core of the document architecture: twenty-nine principles in five families, plus the category-worthiness criteria. They describe what makes a document file system navigable by humans and reliably workable by AI agents — and they would hold if a human did the filing. The organizing agent derives structure by applying them to the corpus it finds ([execution_rules](execution_rules.md) is the method); [document_universe](document_universe.md) is the worked example they produced, carried as a prior, never a constraint. A structure that can only be copied was never understood.

Each principle carries its reasoning and a worked micro-example, because a rule whose rationale isn't visible can't be adapted sensibly (P11 — applied to the principles themselves).

## A. Placement — where things live

**P1 — The one-right-answer axis goes physical.**
A document has exactly one executing entity but many topics. A filesystem grants each document one physical spot, so that spot goes to the axis with one right answer; the many-answer axis (topic) is recorded as metadata, where every topical view is a query instead of a folder. *A tolling agreement is offtake AND fuel logistics — as metadata, both queries find it; as a location choice, one topic would have had to win and the other to lose.*

**P2 — The executing entity decides.**
Placement level, folder, and the filename's code slot all follow one referee: *which entity signed it?* Parent-entity paper (an ISDA master, the corporate insurance program) files at portfolio level; ProjectCo paper files at the asset; jointly-executed paper files at the multi-asset pseudo-asset. One referee, three appearances — coherence is what makes the system teachable. *The EEI master is `hephaestus_` paper in `01_Portfolio-Wide/`; the confirms executed under it are `aetna_` paper at the asset.*

**P3 — One canonical home.**
Never two copies of a document, anywhere, ever. Relationships (master↔confirm, shared-across-assets) live in registry data, never in duplication — copies are how version rot starts. *A confirm's registry row carries `master_agreement`; the master is filed once.*

**P4 — Both views are kept.**
Filing by asset doesn't reject the topic view — it moves it to metadata. Physicality goes to the view the world demands as a hand-over bundle: the sale, the audit, and the diligence request all say "everything on this plant" *as a folder*; nobody has ever asked for "the insurance folder" in a deal. The topic view is only ever consumed as answers to a question, and answers are what queries are for. *"Everything insurance touching aetna" = one registry filter across the whole tree.*

**P5 — Design for blast radius.**
Mistakes are inevitable; architecture chooses their cost. Below the asset, categories are topical — but a topical misfile there lands one folder over, still inside the asset: the bundle stays whole, the sale still ships complete, the registry still finds the file. Topic-first trees put the same mistake at the top, where it scatters documents away from their asset silently. *You can't keep topics out of a tree — you can only choose how much a wrong answer costs.*

**P28 — Evidence moves pointers, never files.**
A document has one physical home, decided by one provable referee (P2); every other legitimate audience gets a **generated pointer stub** — never a copy (P3), never the file itself. A pointer is cheap and reversible, so it may rest on tiered evidence — an explicit clause, separate paper filed beside its subject, corroborated secondary sources — with the basis recorded beside the link; a *placement* never rests on interpretation. *The trading entity signed the confirm, so the confirm files at the book. The asset whose risk it carries gets an entry in its generated allocations stub, basis attached — whose paper it is decides the folder; whose risk it is rides as information.*

## B. Structure lifecycle — how structure is born, evolves, dies

**P6 — Pre-create the universal; evidence the conditional.**
The category skeleton is identical for every asset and pre-created — it teaches the structure and builds muscle memory across assets and clients. Everything conditional (subfolders, the multi-asset pseudo-asset, per-counterparty folders) materializes only when a document demands it. An empty conditional folder is an invitation to dump. *`02_Contracts/` exists on day one; `_multi-asset/` is born the day a shared O&M arrives.*

**P7 — Misfit is a signal, not a storage problem.**
No Misc, no parking lots, no escape-hatch folders — anywhere. Miscellaneous means the categories gave up; an escape hatch is the first sign of structure breaking down. A substantial misfit triggers a **category review**: create, expand, or redraw the line, through the change protocol, deliberately. The system evolves; it never absorbs. *Five KYC-ish documents arriving isn't a reason to invent a junk drawer — it's a proposal for a Counterparties category.*

**P8 — Nobody invents a folder.**
If you don't know where something goes, ask the agent — it answers with the home and with what updates downstream. Structure born from habit is how trees rot; an unrecognized folder found by the sweep is flagged as a proposal, not adopted.

**P9 — Every blurred boundary gets a written referee.**
Where two categories genuinely overlap, the call is adjudicated once, in ink, and never re-litigated at filing time. Topic filing fails when the referee is whoever filed last. Written referees are also what make an agent deterministic where humans were subjective. *Tolling files as Offtake — the fuel it moves belongs to the toller. A VPPA files as Offtake by substance, even ISDA-papered.*

**P10 — Rules live where decisions live.**
Guidance is stamped at decision density — not everywhere (noise), not nowhere (chaos). The root is obvious, the deep leaf is obvious; the rules earn their keep in the middle, where the choices are. Each stamped rule covers its own folder and points exactly one level down, never two. *`02_Contracts/` carries the eight-family split and each child's referee; `Air/` needs no essay — its parent's one-liner covers it.*

**P11 — Non-obvious rules carry their Why.**
An agent (or a successor, or a stranger) can only adapt a rule sensibly if it knows why the rule exists. Any rule whose rationale isn't visible at first glance ships with it. *Work-Product's rule carries the diligence-exclusion reasoning — without it, co-locating analyses with their subjects looks equally sensible.*

**P12 — Structure changes are migrations, not edits.**
Day to day, numbers and paths are identity — no casual renumbering, ever. A structure review may reorganize and renumber — as a **versioned migration event**: proposed, approved, executed in one pass (folders, registry, companions, map, re-stamped rules) with a rename ledger re-pointing every citation. Append is the cheap default; migration is available when a review deems the disconnect worth it. No forever-disconnects, no orphaned references.

**P13 — Partitions aren't structure.**
Date shards (`YYYY/` · `YYYY/MM/`) are volume management inside a stream, not categories — they carry no rules, need no READMEs, and don't count against structural depth. The month folder is a bundle: the report and its supporting materials together. *Ten years of daily reports is 3,650 files — sharded, it's 120 month-bundles.*

**P14 — The database models differences; the file system shelves them.**
Schemas branch by technology because computation needs the distinctions; folder categories stay universal because retrieval doesn't. Type differences live in *which document types occur* and in **category interiors** — a CCGT's `09_Engineering/` grows turbine specs and heat balances, a battery's grows augmentation and capacity-fade records, both share the grid-intertie material. Same question, different layer, opposite answers, both right.

## C. Metadata — what gets recorded about documents

**P15 — Catalog facts, not state.**
A registry field must be true forever at the moment it's written: what it is, when it's dated, who signed it, where it lives. Anything whose truth changes over time — is it active? is it current? — is state, and state in a catalog is a forever-maintenance promise that decays finding aids into failed contract-management systems. State belongs to the database with provenance, or to the document read at query time. *"Is the PPA active?" — read the PPA, or ask the database that extracted its term with a citation; never trust a column someone once set.*
The line is finer than it first looks, and version qualifiers show where it falls: recording that a document **is draft 2** is a fact — a draft never becomes executed, and the executed version is a different document — while a `status` column that must be revised whenever the world moves is the forever-maintenance promise this principle refuses.

**P16 — Greppable beats clever.**
Agents navigate by grep, glob, and read; they follow links only when already in context, rarely query tag taxonomies, and read maps only when a contract forces them to. Design for text adjacency — a markdown companion beside every binary makes the corpus searchable where it lives — not for link graphs or tag ontologies that assume a reader the system doesn't have.

**P17 — Never hand-edit what can be generated.**
The registry compiles from companions; the map from the registry; the stamped rules from the rulebook. Generated artifacts are always recomputed, never touched by hand — so they *cannot* disagree with their source. Drift becomes impossible by construction instead of policed by diligence. Edits happen at the source; the views follow.

**P18 — Closed vocabularies with a change protocol.**
Open vocabularies rot per-contributor (`insurance` vs `ins` vs `risk`). Domains, document types, and category sets are closed — and alive: additions arrive as evidence-backed proposals, approvals are one edit in one file, retirements deprecate with a successor and never delete. The protocol is the deterministic-freedom valve: a new corpus proposes its own codes on day one, through the same gate.

**P19 — The filename is the only metadata that survives export.**
Emailed, zipped into a data room, copied to a desktop — the path context and the companion stay behind; the name travels. So the name carries the four triage facts (executing entity, type, counterparty, date) and stays URI-safe, because every path doubles as a stable provenance identifier (`dim_source.source_uri`).

**P20 — The name never invents a date — it transcribes the one the document declares.**
A document that declares its own date (execution, issue, as-of) is a point-in-time artifact: that date goes in the name. A document that declares none is a living document — maintained in place, always current — and a date in its name would lie. The classification is the document's own, not a filer's judgment and not a per-type law; the type's expectation exists only so the sweep can flag anomalies.

**P21 — Source vs. work-product.**
What the world executed or issued is a different class from what the team made about it. They co-locate by asset but never interleave: work-product lives in its own category, so a diligence cut is one exclusion instead of a scrubbing exercise, and extraction pipelines never mistake an internal model for a signed instrument. *Everything above the line is what the world gave you; Work-Product is what you made of it.*

## D. Maintenance — how it stays true

**P22 — The guarantee is reconciliation, never human discipline.**
Direct filing and template-copying are how work happens, not misbehavior. Any system that requires humans to follow protocol dies in week one. The registry's truth is guaranteed by the sweep: on a cadence, the agent diffs disk against record — new files registered, placements sanity-checked, vanished files flagged — touching only the delta, so cost scales with change rate, not corpus size.

**P23 — Full-access generation, permission-scoped consumption.**
One custodian process sees the whole tree and maintains truth centrally; every person's own agent inherits exactly the filesystem permissions that person already has. Nobody gains access through the system; nobody has to be trusted with more than they had. A person "in charge of filing" fails on both permissions (partial views) and reliability — the agent's whole edge is seeing the entire system at once, which no human ever could.

**P24 — Humans review; agents work.**
Nobody is in charge of filing. The custodian's morning report — what was filed, what's flagged, which proposals await a yes — is the human surface: five minutes of review, with structural decisions (new categories, migrations) gated on human approval. Accountability without labor.

**P25 — Sanction the handoff.**
One inbox — the designated place to put a document when you don't know or don't have time — bounded, visible, and mechanically drained. The lowest-friction *legitimate* act is what starves parking-lot creation. **Empty-at-rest is the health metric**: a full inbox at noon is a system failure you can see.

**P26 — Maps only work when reading them is a rule.**
An index nobody is required to consult is decoration. The room's root file is an entry contract — the file every agent is instructed to read first, pointing at the rulebook, the registry, and the map. Discovery by convention, not by hope.

**P29 — Clear law executes; unclear law legislates.**
Where an artifact disagrees with the room's written law, which side moves? Conforming reality to *clear* law — regenerating a stamped file, renaming a misnamed document, re-pointing citations — is **execution**: done alone, ledgered, gates green in the same motion. Changing the law is **legislation**: always a proposal, always a human yes. The guard between them: where the law is ambiguous or self-contradictory — or the deviation might be evidence the *law* is wrong rather than the file — propose, don't pick; and any interim placement chooses **self-evidently wrong over plausibly wrong**, so a stopgap stays visible instead of camouflaged. *A rename that would conform a file to a badly written rule entrenches the rule — the fix that was actually right bent the law to the file. The boundary exists because that case exists.*

## E. The meta-principle

**P27 — Principles are the product; the example is a prior.**
The agent derives structure by applying these principles to the corpus it actually finds. The worked example anchors judgment — it is not a template to force. Deviations are expected, reasoned, and logged; in an unseen environment there is a good chance a slightly different structure is better, and a rulebook that can't flex where reality differs was wrong about something else too. Never rigid, never black-and-white.

## Category-worthiness criteria

When a category review runs (P7), a candidate category earns existence by passing most of:

- **CW1 — Retrieval reach:** people ask for it *as a set* ("the hedges," "the permits") — it names a natural unit of reach, not a concept.
- **CW2 — Boundary statability:** its Belongs/Not fits in two sentences with at most one referee. If the boundary can't be stated, it's a vibe, not a category.
- **CW3 — Volume warrant:** enough members to justify the wall — and growth *inside* a category is the subdivision trigger. Depth is an output of volume × decision density, never a spec constant.
- **CW4 — Lifecycle coherence:** members share a rhythm — executed instruments, recurring streams, and living documents don't mix well in one folder.
- **CW5 — Partition discipline:** every document lands in exactly one category; persistent overlap means write the referee or merge.
- **CW6 — Universality (pre-creation only):** present in every instance → the skeleton; conditional → materialize on evidence (P6).

Triggers: **birth** via the misfit review (P7) · **split** when finding-within requires opening many (apply CW1–5 to the halves) · **merge** when a referee keeps firing in both directions, or one side starves.

---

## Related

- [filing_standard](filing_standard.md) — the generic operative standard these principles generate (registry schema, naming, tie-breakers, change protocol, custodian guarantees)
- [execution_rules](execution_rules.md) — the method: how an agent derives a structure from a corpus by applying these principles
- [document_universe](document_universe.md) — the worked example: the IPP domain research and the portfolio instantiation, carried as a prior (P27)
