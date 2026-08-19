# Routing Sections — The Hephaestus Room (Worked Example)

_The Hephaestus portfolio in this file is a fictional exemplar — a fabricated corpus built to demonstrate the method. Real company names appear as counterparties for realism; all documents are fabricated._

**This file is an instance artifact, carried as a prior.** It is the routing law of one room — the Hephaestus portfolio instantiation — produced by applying [principles](principles.md) to that corpus: one section per folder, each carrying Belongs / Not / referees / doctype codes. It is **an example of a finished answer, never your answer** (P27). A new room's agent derives its own sections from its own corpus ([execution_rules](execution_rules.md) D6 and Pass 7) with this file as the anchor; the generic rules every room obeys live in [filing_standard](filing_standard.md).

**Two jobs:** the stamper turns every `stamp: yes` section into that folder's `README.md` in the instance, and the room's own copy lives at `04_Rulebook/routing_sections.md` — this room's law, editable only through the change protocol.

**Machine conventions:** each section declares its path (`<asset>` expands per asset folder), a `stamp:` flag (does this folder get a physical README?), and an `applies:` tag (`all` or an asset-type list). The room's **document-type vocabulary is the union of the `Doctypes:` lines** — each code belongs to exactly one section (its folder home), which is what makes the domain↔folder crosswalk complete and checkable. Two header declarations make the file self-contained for the gates — everything instance-specific lives here, never in tool code: **Assets:** names every asset code with its technology type (what `applies:` tags expand against; the asset parent folder derives from where `<asset>` appears in section paths), and **Shared-doctypes:** names the codes deliberately owned by more than one section (the level referee decides). `check_rulebook.py` validates: every tree node ↔ exactly one section, every doctype code ↔ exactly one section, stamped files on disk ↔ `stamp: yes` flags, every registry `document_type` a known code, every filename's doctype slot equal to its row.

**Assets:** `aetna: ccgt` · `lemnos: ccgt` · `volcana: ccgt` · `helios: solar`
**Shared-doctypes:** `analysis` · `model` · `memo` · `deck-draft`

---

## Cross-cutting referees

Referees that span folders — written once (P9), cited by the sections below:

- **Allocation never moves a confirm**: every financial instrument the marketing entity executes — confirms, long-form confirms, novations, margin/collateral statements — files at the trading level with its masters, because the executing entity decides the level (P2) and the counterparty nets one book. Whose *risk* a position carries is metadata: an allocation (in the confirm, papered separately beside it, or corroborated by secondary evidence) earns a registry tag and an entry in the asset's generated `_allocated-positions.md` pointer stub ([filing_standard](filing_standard.md), the cross-reference layer), each entry carrying its basis. Physical confirms still file by substance: power → `02_Contracts/Offtake/`, gas for a plant's account → `02_Contracts/Fuel-Supply/`. The registry's `master_agreement` column carries the master link.
- **Route-to-market vs. risk overlay** (the Offtake/Hedges seam): an agreement that *defines how the asset's output sells* files as offtake — which is why an ISDA-papered VPPA files under `Offtake/` by substance; a derivative *overlay on top of* the route to market files as a hedge.
- **Contract vs. evidence.** The instrument files in `02_Contracts/`; the technical or operational evidence it references files in `09_Engineering/` / `08_Operations/` (the EPC lives in EPC-Warranty; the performance test proving completion lives in Engineering).

---

## Routing sections

### §1 `/` — the room root · `stamp: yes` · `applies: all`
**Role:** the entry contract — the file any agent is instructed to read first. **Contains:** what this room is; pointers to `03_Index/document_registry.csv` + `MAP.md`, the room's rulebook in `04_Rulebook/`, and the filing protocol in `00_Inbox/`; the three standing rules (every file follows the naming convention · every filed document gets its registry row, compiled not hand-added · rules live in the rulebook, READMEs are stamped). **Why:** maps only work when reading them is a rule (P26) — this file is the rule.

### §2 `00_Inbox/` — the sanctioned handoff · `stamp: yes` · `applies: all`
**Belongs:** any unsorted arrival — email attachments, counterparty deliveries, scans, downloads — when the filer doesn't know or doesn't have time to find the home. Filing direct to a known home is equally legitimate; the sweep registers both.
**Protocol (agent or human):** identify the type (the folder READMEs + this rulebook map every type to its home) → rename per the convention → move to the single correct folder; the companion + registry row are created by the agent in the same motion.
**Rules:** drained daily by the custodian and on demand; **empty at rest** — a full inbox at noon is a visible system failure, not a home. No other folder may hold unsorted material.
**Why:** the lowest-friction *legitimate* act is what starves parking-lot creation (P25).

### §3 `01_Portfolio-Wide/` — above the assets · `stamp: yes` · `applies: all`
**Belongs:** what the parent entities (HoldCo, trading entity, manager) execute or maintain — governance, trading masters, the insurance program, fund reporting, entity regulatory life. The rule: **file at the level of the executing entity** — when in doubt, ask *which entity signed it?* A parent-entity document that governs asset-level instruments lives here; the registry's `master_agreement` link carries the relationship down, never file copies.
**Not:** anything attributable to one plant (→ `02_Assets/<code>/`); anything executed jointly by multiple ProjectCos (→ `02_Assets/_multi-asset/`).
**Children:** `01_Corporate-Governance` · `02_Financing` · `03_Trading` · `04_Insurance-Program` · `05_Regulatory` · `06_Market-Reference` · `07_Financial-Reporting` · `08_Counterparties` · `09_Work-Product`.

### §4 `01_Portfolio-Wide/01_Corporate-Governance/` · `stamp: yes` · `applies: all`
**Belongs** (per-entity subfolders as the chain grows): certificates of formation + foreign qualifications, LLC/operating agreements + amendments, membership-interest purchase agreements, minutes + written consents, officer/incumbency certificates, good-standing certificates, org charts, KYC/beneficial-ownership files (W-9s, EIN letters, BOI), affiliate services agreements.
**Not:** financing documents even when entity-level (→ `02_Financing/`); asset-level permits or registrations (→ the asset).
**Doctypes:** `certificate-of-formation` · `foreign-qualification` · `llc-agreement` · `mipa` · `minutes` · `written-consent` · `incumbency-certificate` · `good-standing` · `org-chart` (`dated: living`) · `kyc-file` · `affiliate-services`.

### §5 `01_Portfolio-Wide/02_Financing/` · `stamp: yes` · `applies: all`
**Belongs:** HoldCo/platform-level facilities and credit support — parent guaranties, equity contribution agreements + capital call notices, HoldCo credit agreements + their amendments/waivers.
**Not:** project-level financing — the ProjectCo signed it (→ `02_Assets/<code>/04_Financing/`).
**Doctypes:** `guaranty` · `equity-contribution` · `capital-call` · `holdco-credit-agreement`.

### §6 `01_Portfolio-Wide/03_Trading/` · `stamp: yes` · `applies: all`
**Belongs** (the entity book, in three parts): the risk-management/hedge policy at the root; **`Masters/<counterparty>/`** — ISDA Masters + Schedules + CSAs, EEI masters + cover sheets, NAESB base contracts + special provisions (WSPP where western markets apply), trading guaranties/LCs, FCM/clearing agreements, broker agreements, master novations, and each counterparty's margin/collateral statements; **`Confirms/`** — every financial instrument the marketing entity executes under those masters: ISDA confirms, long-form confirms, novations.
**Not:** physical power confirms (→ the asset's `02_Contracts/Offtake/`); gas confirms (→ the asset's `02_Contracts/Fuel-Supply/`); whose *risk* a position carries — that is metadata, never placement: a registry tag plus the asset's generated `_allocated-positions.md` stub (the allocation referee above; P28). The registry's `master_agreement` column carries the parent link.
**Why:** the executing entity decides the level (P2) and the counterparty nets one book — allocation never moves a confirm. Entity-level masters with their instruments beside them is what keeps every confirm parented (P9); scattering instruments to assets was the #1 filing error in real IPP shares.
**Doctypes:** `isda-master` · `csa` · `eei-master` · `naesb-base` · `wspp` · `trading-guaranty` · `fcm-agreement` · `broker-agreement` · `hedge-policy` · `master-novation` · `isda-confirm` · `long-form-confirm` · `novation` · `margin-statement`.

### §7 `01_Portfolio-Wide/04_Insurance-Program/` · `stamp: yes` · `applies: all`
**Belongs:** the corporate insurance program — property/machinery-breakdown + BI policy sets, GL/excess/umbrella, D&O/E&O, the annual renewal cycle (broker proposals, binders, endorsements), program-level claims + loss runs.
**Not:** asset-issued certificates, risk-engineering site surveys, asset-specific claims (→ `02_Assets/<code>/11_Insurance/`).
**Doctypes:** `property-policy` · `bi-schedule` · `liability-policy` · `do-policy` · `renewal-package` · `loss-run` · `program-claim`.

### §8 `01_Portfolio-Wide/05_Regulatory/` · `stamp: yes` · `applies: all`
**Belongs:** entity-level FERC material — MBR applications/orders/triennials + change-in-status notices, EWG determinations, §203/§204 authorizations, EQR filing records — plus ISO membership agreements/registrations and the shared NERC compliance program.
**Not:** asset-level registrations, attestations, audits, CIP, state siting (→ the asset's `05_Regulatory/`); ISO market/settlement paper (→ the asset's `07_Market-Participation/`).
**Doctypes:** `mbr-filing` · `ewg-determination` · `ferc-authorization` · `eqr-record` · `iso-membership` · `nerc-program`.

### §9 `01_Portfolio-Wide/06_Market-Reference/` · `stamp: yes` · `applies: all`
**Belongs:** the shared reference library — ISO tariffs, manuals, business-practice documents. Material that applies to every asset in the ISO and that nobody signed. Keep the current version; archive superseded manuals.
**Not:** anything executed; anything asset-specific.
**Doctypes:** `iso-tariff` · `iso-manual` · `market-rules-guide`.

### §10 `01_Portfolio-Wide/07_Financial-Reporting/` · `stamp: yes` · `applies: all`
**Belongs:** consolidated and fund-level reporting — parent-entity audited financials, board/investor decks, consolidated packages, partnership returns + K-1s, entity-level MTM/hedge-accounting reports.
**Not:** asset-level financials (→ `02_Assets/<code>/10_Financials/`).
**Doctypes:** `entity-audit` · `investor-deck` · `consolidated-package` · `partnership-return` · `k1` · `mtm-report`.

### §11 `01_Portfolio-Wide/08_Counterparties/` · `stamp: yes` · `applies: all`
**Belongs** (one subfolder per counterparty — a local convention worth stating): the relationship file — KYC packets exchanged, W-9s received, credit reviews, guaranty status summaries, contact sheets. The *who are we facing* record that spans assets and contracts.
**Not:** executed agreements (→ `03_Trading/` or the asset's contract folders — the registry's `counterparties` field ties them together); matter-specific correspondence (→ the asset's `12_Correspondence/`).
**Doctypes:** `counterparty-kyc` · `credit-review` · `guaranty-status` (`dated: living`) · `counterparty-contact-sheet` (`dated: living`).

### §12 `01_Portfolio-Wide/09_Work-Product/` · `stamp: yes` · `applies: all`
**Belongs** (subfolders by subject on demand): portfolio-level work the team made — portfolio valuations, fund-level analyses, strategy memos, board-deck drafts.
**Not:** anything the world executed or issued (→ categories `01`–`08`); asset-scoped work-product (→ the asset's `Work-Product/`).
**Why:** source vs. work-product — what the world gave us vs. what we made (P21). Segregation makes every share cut a one-folder exclusion instead of a scrubbing exercise. Registry rows: yes — work-product is findable, never shipped by default.
**Doctypes:** `analysis` · `model` · `memo` · `deck-draft`.

### §13 `02_Assets/` — one folder per asset · `stamp: yes` · `applies: all`
**Belongs:** one folder per asset, each carrying the identical common base (`01_Asset-Profile` … `12_Correspondence` + `13_Work-Product`), so muscle memory and automation generalize. Category interiors flex by technology (a CCGT's `09_Engineering/` grows turbine material; a battery's grows augmentation records); the categories themselves never do. **`_multi-asset/`** — a pseudo-asset carrying the same category logic, materialized on demand — holds documents executed jointly by/for multiple named assets; at each member asset's would-be home, the sweep maintains a generated `_shared-documents.md` pointer stub.
**Scaffolds** hold the frame before an asset's build round: file nothing into a scaffold until its key facts land in `01_Asset-Profile/`.
**Not:** parent-entity paper (→ `01_Portfolio-Wide/`).

### §14 `02_Assets/<asset>/` — the asset root · `stamp: yes` · `applies: all`
**Role:** the asset's identity card — technology, capacity, market, ownership chain pointer — plus the section map (one line per category). File naming uses this asset's code. Every filed document gets its registry row, compiled by the custodian.
**Children:** `01_Asset-Profile` · `02_Contracts` · `03_Hedges` · `04_Financing` · `05_Regulatory` · `06_Environmental` · `07_Market-Participation` · `08_Operations` · `09_Engineering` · `10_Financials` · `11_Insurance` · `12_Correspondence` · `13_Work-Product`.

### §15 `02_Assets/<asset>/01_Asset-Profile/` · `stamp: yes` · `applies: all`
**Belongs:** the key-facts sheet (technology, capacity, COD, counterparty roster, entity chain), site overview, contact lists, responsibility charts — the folder a new analyst or agent reads first. Orientation summaries only, each pointing at the authoritative documents elsewhere.
**Not:** anything executed or issued.
**Doctypes:** `key-facts` (`dated: living`) · `contact-roster` (`dated: living`) · `site-overview` (`dated: living`).

### §16 `02_Assets/<asset>/02_Contracts/` · `stamp: yes` · `applies: all`
**Belongs:** the asset's signed paper, split by commercial family — `Offtake/` (how power sells) · `Fuel-Supply/` (fuel purchases) · `Fuel-Transport/` (pipeline capacity + logistics) · `Interconnection/` (the grid tie) · `Asset-Services/` (O&M, AMA, EMA, BOP) · `LTSA/` (the OEM service agreement — volume earns its own folder) · `EPC-Warranty/` (the build era) · `Land/` (site tenure + property tax).
**Rules:** amendments file beside their parent under `amd-N` qualifiers — never overwrite; counterparty *masters* live in `01_Portfolio-Wide/03_Trading/Masters/`, only asset-executed instruments file here.
**Not:** financial hedge confirms (→ Portfolio-Wide `03_Trading/Confirms/`), financing (→ `04_Financing/`), permits (→ `05_Regulatory/` / `06_Environmental/`).

### §17 `02_Assets/<asset>/02_Contracts/Offtake/` · `stamp: yes` · `applies: all`
**Belongs:** PPAs (fixed/indexed), tolling agreements, VPPAs (**by substance, even when ISDA-papered** — the registry links the master), bilateral capacity sales + per-planning-year confirms, REC purchase & sale agreements, physical power confirmations under the EEI master, offtaker consents/estoppels, term sheets + amendments.
**Not:** financial hedge confirms (→ Portfolio-Wide `03_Trading/Confirms/`), the EEI master itself (→ Portfolio-Wide `03_Trading/Masters/`).
**Why:** the seam with Hedges is **route-to-market vs. risk overlay** — an agreement that defines how the asset's output sells is offtake regardless of settlement mechanics; a derivative overlay on top of it is a hedge (P9).
**Doctypes:** `ppa` · `tolling-agreement` · `vppa` · `capacity-sale` · `rec-psa` · `power-confirm` · `offtake-consent` · `offtake-term-sheet` · `as-agreement`.

### §18 `02_Assets/<asset>/02_Contracts/Fuel-Supply/` · `stamp: yes` · `applies: ccgt`
**Belongs:** the long-form fuel/gas supply agreement (index + adders, legs, seasonality), gas transaction confirmations under the NAESB master, fuel management/agency agreements.
**Not:** the NAESB base + specials (→ Portfolio-Wide `03_Trading/Masters/`), pipeline capacity + logistics (→ `../Fuel-Transport/`), financial gas hedges (→ Portfolio-Wide `03_Trading/Confirms/`).
**Doctypes:** `fsa` · `gas-confirm` · `fuel-management-agreement`.

### §19 `02_Assets/<asset>/02_Contracts/Fuel-Transport/` · `stamp: yes` · `applies: ccgt`
**Belongs:** firm transportation agreements + negotiated/discount rate agreements, the operational balancing agreement, pipeline interconnect/tap + lateral agreements, storage/park-and-loan, capacity release records, pipeline tariff excerpts + critical notices (OFOs) that bind operations.
**Not:** the gas purchases (→ `../Fuel-Supply/`), daily nominations (→ `../../08_Operations/Fuel-Logistics/`).
**Doctypes:** `ft-agreement` · `negotiated-rate` · `oba` · `pipeline-interconnect` · `storage-agreement` · `capacity-release` · `pipeline-notice`.

### §20 `02_Assets/<asset>/02_Contracts/Interconnection/` · `stamp: yes` · `applies: all`
**Belongs:** the ISA (post-2023 cycles a single GIA) + amendments, the ICSA, queue-era studies (feasibility/SIS/facilities), network upgrade agreements + cost true-ups, shared/common facilities agreements, transmission service agreements if held.
**Notes:** substation agreements and TSAs are frequently, correctly absent in PJM — documented absence beats an empty search. Keep the study-to-ISA lineage traceable.
**Doctypes:** `isa` · `icsa` · `interconnection-study` · `upgrade-agreement` · `shared-facilities` · `tsa`.

### §21 `02_Assets/<asset>/02_Contracts/Asset-Services/` · `stamp: yes` · `applies: all`
**Belongs:** the O&M agreement (operator), asset management agreement (commercial/administrative), energy management agreement (market-facing agent), BOP service contracts, chemicals & consumables supply, spare parts purchase/pooling, site services, the CBA if site staff are unionized.
**The division of labor** (it confuses everyone): O&M runs the *plant*; the AMA runs the *company*; the EMA faces the *market*.
**Not:** the OEM LTSA (→ `../LTSA/` — volume earns its own folder).
**Doctypes:** `om-agreement` · `ama` · `ema` · `bop-contract` · `chemicals-supply` · `spares-agreement` · `site-services` · `cba`.

### §22 `02_Assets/<asset>/02_Contracts/LTSA/` · `stamp: yes` · `applies: ccgt`
**Belongs:** the long-term service agreement / CSA with the turbine OEM, its amendments and scope letters, and the running financial stream — invoices, factored-hours/EOH statements, milestone tracking.
**Why its own folder:** typically the largest O&M cost and the highest-touch contract in the building — its amendment + invoice volume swamps everything else in Asset-Services (CW3: volume earns the wall).
**Doctypes:** `ltsa` · `ltsa-amendment` · `ltsa-invoice` · `eoh-statement`.

### §23 `02_Assets/<asset>/02_Contracts/EPC-Warranty/` · `stamp: yes` · `applies: all`
**Belongs:** the EPC agreement + change orders + substantial/final completion certificates, equipment purchase agreements, EPC and equipment warranties. Historical but foundational — warranty claims and completion baselines read from here for the asset's whole life.
**Not:** performance test reports and technical documents (→ `../../09_Engineering/` — the *contract* lives here, the *evidence* lives there).
**Doctypes:** `epc-agreement` · `change-order` · `completion-certificate` · `equipment-purchase` · `warranty`.

### §24 `02_Assets/<asset>/02_Contracts/Land/` · `stamp: yes` · `applies: all`
**Belongs:** deed/ground lease, easements, title policy + commitments, ALTA survey, zoning + land-use approvals, host community/road use agreements, property tax assessments + appeals, the PILOT/tax stabilization agreement, crossing/encroachment agreements, water rights.
**Notes:** recorded documents arrive as messy county scans — that's normal; keep originals as received.
**Not:** the mortgage (a financing document → `../../04_Financing/`).
**Doctypes:** `deed` · `ground-lease` · `easement` · `title-policy` · `alta-survey` · `zoning-approval` · `host-agreement` · `property-tax` · `pilot-agreement` · `crossing-agreement` · `water-rights`.

### §25 `02_Assets/<asset>/03_Hedges/` · `stamp: yes` · `applies: all`
**Role** *(governed by the allocation referee above)*: the asset's window into the book. Contains the generated `_allocated-positions.md` pointer stub — one entry per position allocated to this asset, each with a relative link to the confirm at the trading level, one-line terms, and the allocation basis. Maintained by the sweep from registry tags; never hand-edited (P17). Its absence means *this asset carries no allocated positions* — the gap is information.
**Not:** filed instruments (→ the trading level, per the allocation referee); physical power confirms (offtake by substance); ISDA-papered VPPAs (Offtake).
**Doctypes:** *(none — the instruments' codes live at the trading level)*.

### §26 `02_Assets/<asset>/04_Financing/` · `stamp: yes` · `applies: all`
**Belongs:** the project credit agreement (+ common terms agreement where split), notes/indentures, security + pledge agreements (DACAs and UCC filings beside them), mortgage/deed of trust, intercreditor, depositary/accounts agreement, LCs + reimbursement agreements, amendments/waivers/consents, the closing set/index, lender diligence reports (IE, market, insurance), and the recurring streams: compliance certificates and lender reporting packages.
**Notes:** the closing set's index is often the best map of every other folder — file it prominently.
**Not:** parent guaranties and equity contribution (→ `01_Portfolio-Wide/02_Financing/`); the operating budget itself (→ `10_Financials/Budget/` — the copy *delivered to lenders* is lender reporting here).
**Doctypes:** `credit-agreement` · `note-purchase` · `security-agreement` · `mortgage` · `intercreditor` · `depositary-agreement` · `letter-of-credit` · `facility-amendment` · `closing-set` · `ie-report` · `market-report` · `insurance-report` · `compliance-certificate` · `lender-reporting`.

### §27 `02_Assets/<asset>/05_Regulatory/` · `stamp: yes` · `applies: all`
**Belongs:** the asset's regulatory life — MBR asset appendices, EWG determination, NERC GO/GOP registration, unit attestations + RSAWs, audit records + mitigation plans, CIP documentation, state siting certificates + conditions compliance, EIA-860/923 filing records, regulator correspondence/data requests.
**Notes:** ID coherence matters — docket numbers, NCR numbers, facility IDs minted once, reused verbatim.
**Not:** entity-level FERC authority + the shared NERC program (→ Portfolio-Wide `05_Regulatory/`); environmental permits (→ `06_Environmental/`); ISO market paper (→ `07_Market-Participation/`).
**Doctypes:** `nerc-registration` · `nerc-attestation` · `nerc-audit` · `cip-documentation` · `siting-certificate` · `eia-filing` · `regulator-correspondence`.

### §28 `02_Assets/<asset>/06_Environmental/` · `stamp: yes` · `applies: all`
**Belongs**, by medium (leaf subfolders, no READMEs — this section is their rule): `Air/` (PSD/NSR, Title V + renewals, compliance certifications + deviation reports, allowance records) · `CEMS/` (monitoring plan, RATA/QA, quarterly EDRs) · `Water/` (NPDES + DMRs, withdrawal permits, SPCC, SWPPP) · `Waste/` (RCRA records, manifests) · `Site/` (Phase I/II ESAs, wetlands/§404, Tier II, tank registrations, incident reports).
**Rules:** permits and their compliance streams stay together by medium — the Title V and the reports certifying against it belong side by side; renewals file beside the permit they renew.
**Not:** siting certificates (→ `05_Regulatory/`); emissions *performance data* feeding models (→ the database; the documents here are its provenance).
**Doctypes:** `psd-permit` · `title-v-permit` · `air-compliance-report` · `deviation-report` · `allowance-record` · `cems-plan` · `rata-report` · `edr` · `npdes-permit` · `dmr` · `water-permit` · `spcc-plan` · `swppp` · `rcra-record` · `waste-manifest` · `esa` · `wetlands-permit` · `tier-ii` · `incident-report`.

### §29 `02_Assets/<asset>/07_Market-Participation/` · `stamp: yes` · `applies: all`
**Belongs:** unit/market registrations, Declarations of Authority, RPM auction offers + cleared results, Capacity Performance obligations + transfers, MSOC/unit-parameter documentation, ISO settlement statements + invoices (the recurring truth), meter correction/resettlement notices, FTR/ARR records if held.
**Not:** the membership agreement (→ Portfolio-Wide `05_Regulatory/`); ISO manuals/tariffs (→ Portfolio-Wide `06_Market-Reference/`); offers as *operational records* (→ `08_Operations/Dispatch/` — the market-rules paper trail lives here).
**Doctypes:** `market-registration` · `declaration-of-authority` · `rpm-record` · `cp-obligation` · `msoc-parameters` · `iso-settlement` · `iso-invoice` · `resettlement-notice` · `ftr-record`.

### §30 `02_Assets/<asset>/08_Operations/` · `stamp: yes` · `applies: all`
**Belongs**, by stream (leaf subfolders, no READMEs — this section is their rule): `Daily/` (daily operating reports) · `Monthly/` (operator's monthly reports; narratives must cohere with the daily stream and the month's variance report) · `Outages/` (planned schedules + completion reports, forced-outage RCAs, borescope/NDE inspections, GADS, eDART — one event, one story: the GADS record, ticket, trip log, and RCA must describe the same reality) · `Dispatch/` (DA/RT offers as submitted, startup/shutdown/trip logs) · `Fuel-Logistics/` (nominations + burn reconciliation) · `HSE/` (OSHA logs, incidents, training records).
**Rules:** recurring names drop the counterparty (`<code>_daily-report_2026-07-15.pdf`); **streams shard by date at volume** — `YYYY/MM/` for monthly-or-faster cadence (the month folder is a bundle: the report + its support), `YYYY/` for slower. Shards are partitions, not structure (P13).
**Not:** performance *tests* and condition studies (→ `09_Engineering/`); the O&M contract (→ `02_Contracts/Asset-Services/`).
**Doctypes:** `daily-report` · `monthly-operating-report` · `outage-plan` · `outage-report` · `rca` · `inspection-report` · `gads-submission` · `edart-ticket` · `dispatch-record` · `trip-log` · `gas-nomination` · `burn-reconciliation` · `hse-record` · `training-record`.

### §31 `02_Assets/<asset>/09_Engineering/` · `stamp: yes` · `applies: all`
**Belongs:** performance test reports (acceptance + periodic), the OEM performance correction package (the math from test to guaranteed conditions), heat balances + design basis, P&IDs/one-lines/as-builts, equipment O&M manuals, DCS/controls documentation, condition assessments + remaining-life studies, uprate/modification studies. Interiors flex by technology — this is where a CCGT grows turbine material and a battery grows augmentation records (P14).
**Rules:** tested values at reference conditions extract to the database; the reports here are their provenance — citations point at page and table.
**Not:** the EPC contract and warranties (→ `02_Contracts/EPC-Warranty/`); routine operational inspections (→ `08_Operations/Outages/`).
**Doctypes:** `performance-test` · `correction-package` · `heat-balance` · `design-basis` · `drawing-set` · `om-manual` · `controls-documentation` · `condition-assessment` · `uprate-study`.

### §32 `02_Assets/<asset>/10_Financials/` · `stamp: yes` · `applies: all`
**Belongs**, by stream (leaf subfolders, no READMEs — this section is their rule): `Budget/` (annual budgets + reforecasts as new versions) · `Actuals/` (monthly/quarterly packages, asset audited FS) · `Variance/` (budget-vs-actual attribution: price/volume/heat-rate/fuel/hedge/capacity — bridges must tie to Budget, Actuals, and the same month's operating narrative) · `Distributions/` (calculations + waterfall certificates — consistent with the depositary mechanics in `04_Financing/`) · `Tax/` (sales & use, fixed asset register + depreciation; the PILOT itself → `02_Contracts/Land/`).
**Not:** consolidated/fund reporting + entity returns (→ Portfolio-Wide `07_Financial-Reporting/`); lender-delivered copies (→ `04_Financing/`).
**Doctypes:** `budget` · `reforecast` · `financial-package` · `asset-audit` · `variance-report` · `distribution-calc` · `waterfall-certificate` · `sales-use-filing` · `fixed-asset-register`.

### §33 `02_Assets/<asset>/11_Insurance/` · `stamp: yes` · `applies: all`
**Belongs:** certificates of insurance issued to counterparties (recurring on demand), asset schedules under the corporate program, risk-engineering survey reports, asset-specific claims files, lender-required insurance consultant certificates.
**Notes:** named-insured chains on certificates must match the entity structure in `01_Corporate-Governance/`.
**Not:** the policies and the renewal cycle (→ Portfolio-Wide `04_Insurance-Program/`) — the program is entity-level; this folder holds what is issued *about this asset*.
**Doctypes:** `certificate-of-insurance` · `asset-schedule` · `risk-survey` · `claim-file` · `insurance-certificate`.

### §34 `02_Assets/<asset>/12_Correspondence/` · `stamp: yes` · `applies: all`
**Belongs** (one subfolder per counterparty as volume warrants): formal notices under contracts (force majeure, default, consent requests, rate changes), regulator letters not attached to a filing, material letter exchanges. The registry row cross-references the contract a notice acts under.
**Not:** routine email (stays in mail); the contracts themselves; invoices/statements (→ their streams). If a document *changes* a contract (amendment, waiver), it files beside that contract — this folder is for communications *about* obligations, not instruments that alter them.
**Doctypes:** `contract-notice` · `regulator-letter` · `correspondence`.

### §35 `02_Assets/<asset>/13_Work-Product/` · `stamp: yes` · `applies: all`
**Belongs** (subfolders by subject on demand — `LTSA/`, `Offtake/`, `Budget/`…): what the team made about this asset — models, memos, decks, decision analyses (the LTSA-renewal economics, the refinancing case).
**Not:** anything the world executed or issued (→ categories `01`–`12`).
**Why:** source vs. work-product (P21) — *everything above this folder is what the world gave you; this folder is what you made of it.* One folder to exclude in any share or diligence cut, instead of scrubbing forty-three. Registry rows: yes — findable, never shipped by default.
**Doctypes:** `analysis` · `model` · `memo` · `deck-draft` *(shared with §12 — the one deliberate two-home vocabulary: the level referee (executing/owning scope) decides which Work-Product folder)*.

### §36 `02_Assets/_multi-asset/` · `stamp: on-birth` · `applies: all`
Materialized on demand — never pre-created. **Belongs:** documents executed jointly by/for multiple named ProjectCos (a shared O&M covering two plants, a common facilities agreement among siblings). Same category logic as any asset (`02_Contracts/Asset-Services/` etc., created as needed); filename code `multi`; the companion's `asset_codes` names the members; the sweep maintains generated `_shared-documents.md` pointer stubs at each member asset's would-be home.
**Not:** parent-entity paper that merely *touches* many assets (executing entity is the HoldCo → `01_Portfolio-Wide/`).

### §37 `03_Index/` · `stamp: no` · `applies: all`
No README — `MAP.md` is this folder's self-description (a generated three-line header states: built by the sweep, never hand-edit, rules live in `04_Rulebook/`). Contents: `document_registry.csv` + `MAP.md`, both generated (P17). The registry is the finding aid the agent filters before walking the tree. **The boundary with `04_Rulebook/`:** this folder is *generated* — facts about the corpus, rebuilt by every sweep, never hand-edited; its sibling is *authored* — the rules the corpus is filed under, edited only through the change protocol. One folder holding both edit disciplines is the confusion P17 exists to prevent.

### §38 `04_Rulebook/` · `stamp: yes` · `applies: all`
**Belongs:** the room's law — the stamped copies of `principles.md` and `filing_standard.md`, this room's `routing_sections.md` (the file this README is stamped from, containing the room's derived doctype vocabulary as its sections' `Doctypes:` lines), and the onboarding guide. This folder documents *how the room works*, nothing else. It is the cold-arrival self-description: an agent or tool that reaches the room without any packaged instructions finds the room's full rulebook here (root level — the most findable spot in the room, beside the generated `03_Index/`).
**Not:** the migration method that built the room (tool documentation — its trace lives in `_migration/`); upstream research or priors the derivation consulted (the package keeps what runs; this room keeps only what governs it); any filed document, ever.
**Why:** room metadata is not portfolio content — nobody *executes* a filing standard, so it cannot live under `01_Portfolio-Wide/` (P2 decides even this). Generated-vs-authored splits this folder from `03_Index/` (see §37).
**Doctypes:** `filing-standard` (`dated: living`) · `onboarding-guide` (`dated: living`).

### §39 `_migration/` · `stamp: no` · `applies: all`
Present only in a room an agent built from an existing corpus — created before the tree exists and never in a room that was seeded clean. **Belongs:** the record of that migration only — the census, the converted text keyed by content hash, the per-document observations, the working vocabulary iterations (the room's *final* vocabulary lands in `04_Rulebook/routing_sections.md`), the structure proposal, the exclusion and reconciliation ledgers, and the **run manifest**: tool version, rulebook file versions, arguments, date, and a snapshot of the prior as used — the one input not otherwise recoverable from the room. Its own `README.md` is authored by the migration, not stamped from this file.
**Not:** any filed document, ever. Nothing here is part of the taxonomy, nothing here is registered, and nothing here is copied into `03_Index/` or `04_Rulebook/` — a migration ledger is true about a tree that no longer exists, which is precisely the maintenance promise P15 refuses to make.
**Why:** the ledgers earn their trust at the moment of migration, when someone is deciding whether to believe the tool; afterwards they are history. The folder is the owner's to archive or delete, and its README says so. Full method: [execution_rules](execution_rules.md).

### §40 `_custodian/` · `stamp: no` · `applies: all`
Present in every room the method builds — pre-created at Pass 7 **with its own README installed from the package** (the folder's self-description; nothing here is stamped from this file). **Belongs:** the custodian's workspace only — the daily and monthly briefs and their launchers, morning reports and review packets, pending proposals, the watchlist, the rename ledger, logs. All agent-written; the owner reads and rules. **Not:** any filed document, ever — nothing here is registered or part of the taxonomy, and the folder is excluded from every cut. **Why:** the maintenance loop needs a home inside the room (its scheduled account may see nothing else), and generated-vs-authored discipline holds even for the agent's own paperwork. The guarantees and the autonomy boundary live in the filing standard's custodian section.

---

## Related

- [filing_standard](filing_standard.md) — the generic standard every room obeys (registry schema, naming, tie-breakers, change protocol, custodian guarantees, stamp semantics)
- [principles](principles.md) — the 29 principles + CW criteria these sections apply
- [document_universe](document_universe.md) — the IPP research these sections' vocabulary was mined from
- [execution_rules](execution_rules.md) — how a new room's agent derives its own sections (D6, Pass 7)
- `check_rulebook.py` — the completeness gate (tree ↔ sections, doctype uniqueness, stamp flags ↔ disk)
