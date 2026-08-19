# IPP Document Universe — The Research Prior

_The Hephaestus portfolio in this file is a fictional exemplar — a fabricated corpus built to demonstrate the method. Real company names appear as counterparties for realism; all documents are fabricated._

The IPP-domain research half of the document architecture, **carried as a prior, never a constraint** (P27): every document type an IPP power generation asset lives with — fifteen research domains, ~120 document types — and the worked example those types produced: a full-depth CCGT portfolio instantiation (parent entities + gas/renewable generation assets) inside the Microsoft 365 environment IPPs already have. The bar is go-live grade: broad enough that a real asset's full document set files cleanly with no misfits.

**How this file is used.** The organizing agent derives a room's structure by applying [principles](principles.md) to the corpus it finds ([execution_rules](execution_rules.md) is the method); this file is the derivation's **seed** — vocabulary and grouping harmonize against it and extend where the corpus demands, with every deviation logged. It is an anchor for judgment, not a template to force: a structure that can only be copied was never understood. The finished example room's routing law is [hephaestus_routing_sections](hephaestus_routing_sections.md); the rules every room obeys regardless of corpus are [filing_standard](filing_standard.md).

---

## The two-level model

| Level | Holds | Examples |
|---|---|---|
| **Portfolio-Wide** (parent entities: HoldCo, trading entity, manager) | What is executed or maintained above any single asset | Corporate governance, ISDA/EEI/NAESB masters + CSAs, hedge policy, corporate insurance program, HoldCo financing + guaranties, fund reporting, counterparty KYC files |
| **Asset** (ProjectCo, one per asset) | Everything attributable to one plant | PPAs, FSAs, LTSA, interconnection, project financing, permits, operations, engineering, asset financials |

File at the level of the *executing entity* (P2). A portfolio-level master governing asset-level instruments links down via the registry's `master_agreement` column (P3). Documents executed jointly by/for multiple named assets file at `02_Assets/_multi-asset/`, materialized on demand (P6).

## Domain taxonomy

Fifteen research domains — the topical metadata axis (P1, P4). Level: **P** = portfolio-wide, **A** = asset, **P/A** = split or either. *(rec.)* = recurring document stream, not a one-time artifact — recurring streams dominate real shares by volume. **Domains are deliberately not folders**: folders answer *where does it live* (one answer); the domain answers *what is it about* (recorded in the registry, queried across the tree). The full domain ↔ folder crosswalk is [hephaestus_routing_sections](hephaestus_routing_sections.md)' section set; each folder's expected document types are its section's `Doctypes:` line.

### 1. Corporate & Governance

| Document type | Level | What it is |
|---|---|---|
| Certificate of formation / articles + foreign qualifications | P | ProjectCo + HoldCo state formation filings; certificates of authority where the site state differs from the formation state |
| LLC / operating agreement + amendments | P/A | Ownership %, distributions, governance, tax allocations — per entity in the chain |
| Membership-interest purchase agreements | P | M&A history of the asset/platform |
| Minutes + written consents / resolutions *(rec.)* | P | Board and member actions — an event-driven stream (closings, budgets, distributions) |
| Officer / incumbency certificates | P | Signing authority evidence, demanded by every counterparty |
| Good-standing certificates | P | Periodic state certifications |
| Org charts / structure memos | P | The entity chain (who owns what through which SPVs) |
| KYC / beneficial-ownership files | P | W-9s, EIN assignment letters (CP 575 / 147C), FinCEN/BOI, counterparty onboarding packets |
| Affiliate services agreements | P | Intercompany service/cost-sharing arrangements |

### 2. Financing & Credit

| Document type | Level | What it is |
|---|---|---|
| Credit agreement (project facility / term loan B) | A | The debt: pricing, covenants, cash sweeps, mandatory prepays; in multi-facility deals the covenants live in a common terms agreement |
| Note purchase agreement / indenture | A | If bond/private-placement financed |
| Security + pledge agreements | A | Collateral package over assets and equity; DACAs and UCC filings/continuations file beside them |
| Mortgage / deed of trust | A | Real-property collateral (cross-ref Land) |
| Intercreditor / collateral agency agreement | A | Priority among lender groups |
| Depositary / accounts agreement | A | The waterfall accounts and their flow-of-funds mechanics |
| Guaranties | P | Parent/sponsor credit support |
| Letters of credit + reimbursement agreements *(rec.)* | A | LC support for PPAs, ISOs, pipelines — the LC book turns over continuously |
| Equity contribution agreement + capital call notices | P | Sponsor equity commitments and draws |
| Amendments / waivers / consents | A | The living history of the facility |
| Compliance certificates *(rec.)* | A | Periodic DSCR/covenant certifications to lenders |
| Lender reporting packages *(rec.)* | A | Budgets, operating reports, insurance certs to the agent |
| Independent engineer report | A | Lender diligence: technical |
| Market consultant report | A | Lender diligence: price curves and energy margin |
| Insurance consultant report | A | Lender diligence: coverage adequacy |
| Closing sets / closing indexes | A | The financing's document bible — often the best map of everything else |

### 3. Offtake & Revenue

| Document type | Level | What it is |
|---|---|---|
| PPA — fixed / indexed | A | Price × volume block on defined terms |
| Tolling agreement | A | Offtaker supplies fuel, pays capacity + conversion; removes commodity risk |
| VPPA / financial CfD | A | Sell merchant, settle vs. strike financially |
| Capacity sales agreement (bilateral) *(rec.)* | A | Cleared-MW or unit-specific capacity sold bilaterally — behaves as a per-planning-year confirm stream |
| REC purchase & sale agreement | A | Environmental attributes (mostly renewables) |
| Ancillary services arrangements | A | Reg/reserves revenue is normally market-based via offers (see Market Participation); rare bespoke bilateral AS agreements file here |
| Physical power confirmations *(rec.)* | A | Deals under the EEI/bespoke masters (masters live Portfolio-Wide) |
| Offtaker consents / estoppels | A | Lender-driven acknowledgments from counterparties |
| Term sheets + amendments | A | Pre-execution shape and post-execution evolution |

### 4. Fuel Supply & Transport

| Document type | Level | What it is |
|---|---|---|
| NAESB base contract + special provisions | P | The physical-gas master; specials carry the real negotiation |
| Gas / fuel supply agreement (long-form FSA) | A | Named supply deal: index + adders, legs, seasonality |
| Gas transaction confirmations *(rec.)* | A | Individual purchases under the NAESB |
| Firm transportation agreements (FT) | A | Pipeline capacity: reservation + commodity; the gas lifeline |
| Negotiated rate / discount agreements | A | Deviations from pipeline tariff recourse rates |
| Operational balancing agreement (OBA) | A | Imbalance mechanics at the interconnect |
| Pipeline interconnection / tap + lateral agreement | A | Physical connection to the pipe |
| Storage / park-and-loan agreements | A | Gas shaping and reliability services |
| Fuel management / agency agreement | A | Third party managing nominations and supply |
| Capacity release records *(rec.)* | A | Released/acquired FT capacity trail |
| Pipeline tariff excerpts + critical notices *(rec.)* | A | The rules and the OFOs that bind operations |

### 5. Hedging & Trading

| Document type | Level | What it is |
|---|---|---|
| ISDA Master + Schedule | P | The financial-trading master; Schedule carries the negotiated substance |
| Credit Support Annex (CSA) | P | Collateral thresholds, MTAs, eligible collateral |
| ISDA confirmations — swaps / HRCOs / revenue puts / collars *(rec.)* | A | The hedge book, deal by deal |
| EEI master + cover sheet | P | Physical power master (physical confirms file under Offtake); WSPP is the western-markets analog |
| Long-form confirmations (structured hedges) | A | Bespoke deals too structured for short-form confirms |
| Novation / assignment agreements | A | Book moves between counterparties |
| Trading guaranties / LCs | P | Credit support for trading lines |
| FCM / clearing agreements | P | Futures account documentation |
| Broker agreements | P | OTC/ICE brokerage terms |
| Risk management / hedge policy | P | The governance document behind the book |
| Margin + collateral statements *(rec.)* | P/A | Counterparty-issued margin calls and holdings — file where the account lives |

### 6. Interconnection & Transmission

| Document type | Level | What it is |
|---|---|---|
| Interconnection Service Agreement (ISA / LGIA) | A | PJM three-party agreement; fixes the POI and MW rights (CIRs); the pnode — the settlement point — is assigned in PJM's model at that POI. Post-2023 cycles merge ISA + ICSA into a single GIA |
| Interconnection Construction Service Agreement (ICSA) | A | Who builds/pays for interconnection facilities |
| Interconnection studies (feasibility / SIS / facilities) | A | The queue-era engineering record |
| Network upgrade agreements + cost true-ups | A | Upgrade funding and true-up mechanics |
| Shared / common facilities agreement | A | Multi-unit or multi-owner switchyard arrangements |
| Substation & switchyard agreements | A | Ownership/maintenance boundaries at the POI — in PJM often folded into ISA schedules; frequently, correctly absent |
| Transmission service agreements | A | Firm PTP service, if held — bus-sellers need none |
| ISA amendments (uprates, CIR changes) | A | The evolving MW envelope |

### 7. Market Participation (ISO/RTO)

| Document type | Level | What it is |
|---|---|---|
| PJM membership / Operating Agreement signature | P | Entity's admission to the market |
| Market participant registrations | P/A | Accounts, sub-accounts, unit registrations |
| Declaration of Authority | P/A | Agent designations (who may transact/schedule) |
| RPM auction offers + cleared results *(rec.)* | A | Capacity market participation record |
| Capacity Performance obligations + transfers | A | CP commitments, bilateral transfers, deficiency exposure |
| Market Seller Offer Cap / unit parameters | A | Unit-specific offer parameters and their justification |
| PJM settlement statements + invoices *(rec.)* | A | Weekly/monthly line-item settlement truth |
| Meter correction / resettlement notices *(rec.)* | A | The corrections trail |
| FTR / ARR portfolio records | P | Transmission-rights positions, if held |

### 8. Regulatory & Compliance

| Document type | Level | What it is |
|---|---|---|
| FERC MBR authority: application, order, triennials | P/A | Authority to sell at market-based rates; change-in-status notices are the higher-volume recurring stream |
| Electric Quarterly Reports (EQR) *(rec.)* | P | Quarterly transaction reporting to FERC (a structured data submission, not a document) |
| EWG determination / FPA §203/§204 authorizations | P/A | Exempt-wholesale-generator status; M&A + securities approvals |
| NERC registration (GO/GOP) | A | Reliability registration |
| NERC compliance program + self-certifications *(rec.)* | P/A | Shared program/internal controls at the platform; unit attestations, RSAWs at the asset |
| NERC audits + mitigation plans | A | Audit findings and remediation record |
| CIP program documentation | A | Cyber-security standards compliance |
| State CPCN / siting approvals | A | The build authorization record |
| State + EIA generator filings *(rec.)* | A | EIA-860/923 federal filings; state registrations where they exist (many states have none) |
| Regulator correspondence + data requests | P/A | The running dialogue with FERC/NERC/state |

### 9. Environmental & Permits

| Document type | Level | What it is |
|---|---|---|
| PSD / NSR construction air permit | A | The build-era air authorization; emission limits originate here |
| Title V operating permit + renewals | A | The operating air permit — the plant's environmental constitution |
| Air compliance + deviation reports *(rec.)* | A | Semiannual/annual certifications; deviation self-reports |
| CEMS: monitoring plan, RATA/QA, quarterly EDRs *(rec.)* | A | Continuous emissions monitoring record |
| Emissions allowance records *(rec.)* | A | ARP/CSAPR holdings, transfers, true-ups |
| NPDES permit + DMRs *(rec.)* | A | Water discharge permit + monthly monitoring reports |
| Water withdrawal / supply permits | A | Intake and consumption authorizations |
| SPCC plan + SWPPP | A | Spill prevention and stormwater plans |
| RCRA hazardous waste records *(rec.)* | A | Generator status, manifests |
| EPCRA Tier II filings *(rec.)* | A | Annual chemical inventory reports |
| Phase I / II ESAs | A | Site environmental due-diligence record |
| Wetlands / §404 permits | A | Construction-era water permits |
| Spill / incident reports | A | Environmental event record |

### 10. Asset Services (O&M / LTSA / AM / EM)

| Document type | Level | What it is |
|---|---|---|
| O&M agreement | A | The operator contract (staffing, standards, fees, incentives) |
| LTSA / CSA + amendments + scope letters | A | OEM long-term service: covered scope, factored hours, escalation, outage intervals |
| LTSA invoices + milestone statements *(rec.)* | A | The running financial reality of the LTSA |
| Asset management agreement (AMA) | A | Commercial/administrative management of the ProjectCo |
| Energy management agreement (EMA) | A | Market-facing scheduling/bidding/hedging agent |
| BOP service contracts | A | Water treatment, cooling tower, SCR/CO catalyst, misc plant services |
| Chemicals & consumables supply | A | Ammonia/urea, water chems, gases |
| Spare parts purchase / pooling agreements | A | Parts strategy, shared inventory arrangements |
| Site services contracts | A | Security, waste, grounds |
| Collective bargaining agreement | A | If site staff are unionized |

### 11. Engineering & OEM

| Document type | Level | What it is |
|---|---|---|
| EPC agreement + change orders + completion certificates | A | The build contract and its milestone record |
| Equipment purchase agreements (CTG/STG/HRSG) | A | Major equipment supply terms |
| Warranties (EPC + equipment) | A | Post-completion recourse |
| Performance test reports | A | Acceptance + periodic capacity/heat-rate tests — anchor the DB's reference values |
| OEM performance correction package | A | Correction curves: the math from test conditions to guaranteed conditions |
| Heat balances + design basis documents | A | The thermodynamic design record |
| P&IDs, one-lines, as-builts | A | Drawing sets |
| Equipment O&M manuals | A | OEM operating documentation |
| DCS / controls documentation | A | Control system configuration record |
| Condition assessments / remaining-life studies | A | Rotor life, major-component condition |
| Uprate / modification studies | A | Engineering basis for capability changes |

### 12. Operations Records

| Document type | Level | What it is |
|---|---|---|
| Daily operating reports *(rec.)* | A | Generation, starts, burns, events — the daily pulse |
| Monthly operating reports *(rec.)* | A | Operator's formal monthly account to owner |
| Planned outage schedules + completion reports | A | The outage-cycle record |
| Forced outage RCAs | A | Root-cause analyses of trips and failures |
| Borescope / NDE inspection reports | A | Internal condition evidence between outages |
| GADS submissions *(rec.)* | A | NERC generating-availability data |
| eDART outage tickets *(rec.)* | A | ISO-facing outage reporting |
| DA/RT offer + dispatch records *(rec.)* | A | Bidding history |
| Gas nominations + burn reconciliation *(rec.)* | A | Daily fuel logistics |
| Startup / shutdown / trip logs *(rec.)* | A | Event-level operating record |
| HSE records *(rec.)* | A | OSHA logs, incidents, near-misses |
| Training / qualification records | A | Operator qualification evidence |

### 13. Insurance & Risk

| Document type | Level | What it is |
|---|---|---|
| Property / machinery-breakdown policy | P/A | The big physical-damage program |
| Business interruption schedule | P/A | Lost-margin coverage terms |
| GL / excess / umbrella policies | P | Liability program |
| D&O / E&O policies | P | Entity-level management coverage |
| Renewal packages: proposals, binders, endorsements *(rec.)* | P | The annual renewal cycle |
| Certificates of insurance *(rec.)* | A | Issued to lenders, offtakers, pipelines on demand |
| Risk-engineering survey reports | A | Insurer site inspections and recommendations |
| Claims files + loss runs | P/A | The loss history |
| Insurance consultant certificates | A | Lender-required coverage confirmations |

### 14. Land & Real Property

| Document type | Level | What it is |
|---|---|---|
| Deed / ground lease | A | Site tenure |
| Easements | A | Access, transmission, gas lateral, water rights-of-way |
| Title policy + commitments | A | Title insurance record |
| ALTA survey | A | The surveyed reality of the site |
| Zoning + land-use approvals | A | Local build/operate authorizations |
| Host community / road use agreements | A | Local arrangements and obligations |
| Property tax assessments + appeals *(rec.)* | A | The annual valuation fight |
| PILOT / tax stabilization agreement | A | Negotiated property-tax terms — often the largest fixed cost after the LTSA |
| Crossing / encroachment agreements | A | Third-party facility crossings |
| Water rights agreements | A | Where water is deeded/contracted separately |

### 15. Financial Reporting & Tax

| Document type | Level | What it is |
|---|---|---|
| Audited financial statements *(rec.)* | P/A | Annual audits per entity |
| Monthly / quarterly reporting packages *(rec.)* | P/A | The management-reporting rhythm |
| Annual budget + reforecasts *(rec.)* | A | The forward plan the variance work measures against |
| Budget-vs-actual variance reports *(rec.)* | A | The variance-attribution stream |
| Board / investor decks *(rec.)* | P | Periodic governance reporting |
| Distribution calculations / waterfall certificates *(rec.)* | A | Cash out the bottom of the waterfall, step by step |
| Partnership returns + K-1s *(rec.)* | P | Federal/state tax filings per entity |
| Sales & use tax filings *(rec.)* | A | Transactional tax record |
| Fixed asset register / depreciation schedules | A | Book/tax basis record |
| Internal MTM / hedge accounting reports *(rec.)* | P/A | Position valuation for reporting |

---

## The portfolio file tree

The structure of the worked-example room. Numbered prefixes on the two structural levels only; deeper folders unnumbered; date shards inside streams are partitions, not levels (P13). READMEs exist at decision density (P10) — each stamped from its [hephaestus_routing_sections](hephaestus_routing_sections.md) section.

```text
<room-root>/
├── README.md                          # the entry contract — any agent's forced first read (P26)
├── 00_Inbox/                          # the sanctioned handoff — drained daily, empty at rest (P25)
├── 01_Portfolio-Wide/
│   ├── 01_Corporate-Governance/       # formation, operating agreements, minutes, incumbency, KYC — per entity
│   ├── 02_Financing/                  # HoldCo-level facilities, guaranties, equity contribution
│   ├── 03_Trading/                    # the entity book: Masters/<counterparty>/ + Confirms/ + the hedge policy
│   ├── 04_Insurance-Program/          # corporate policies, renewal cycle, claims; asset certificates live with the asset
│   ├── 05_Regulatory/                 # entity-level FERC (MBR, EQR), corporate NERC program
│   ├── 06_Market-Reference/           # ISO tariffs/manuals — the shared reference library
│   ├── 07_Financial-Reporting/        # fund-level audits, investor reporting, consolidated packages, returns
│   ├── 08_Counterparties/             # per-counterparty relationship files: KYC, W-9s, credit reviews
│   └── 09_Work-Product/               # what the team made at portfolio level (P21)
├── 02_Assets/
│   ├── aetna/                         # CCGT · PJM — the full-depth build
│   │   ├── 01_Asset-Profile/          # key-facts, contacts, site overview — living documents, the orientation folder
│   │   ├── 02_Contracts/
│   │   │   ├── Offtake/               # PPA / tolling / VPPA-by-substance / capacity / REC + physical confirms + consents
│   │   │   ├── Fuel-Supply/           # FSA, gas confirms, fuel management (NAESB master lives Portfolio-Wide)
│   │   │   ├── Fuel-Transport/        # FT, OBA, laterals, storage, capacity releases, pipeline notices
│   │   │   ├── Interconnection/       # ISA/ICSA, studies, upgrades, shared facilities
│   │   │   ├── Asset-Services/        # O&M, AMA, EMA, BOP, chemicals, spares, site services, CBA
│   │   │   ├── LTSA/                  # the OEM LTSA + amendments + running invoices (volume earns the wall — CW3)
│   │   │   ├── EPC-Warranty/          # EPC + change orders + completion certs + warranties
│   │   │   └── Land/                  # deeds, leases, easements, title, surveys, PILOT
│   │   ├── 03_Hedges/                 # the asset's window into the book — the generated _allocated-positions.md stub (P28)
│   │   ├── 04_Financing/              # project credit agreement, security, depositary, compliance certs, closing set
│   │   ├── 05_Regulatory/             # asset FERC/NERC/state: registrations, CIP, audits, correspondence
│   │   ├── 06_Environmental/          # Air/ · CEMS/ · Water/ · Waste/ · Site/ — permit + its compliance stream together
│   │   ├── 07_Market-Participation/   # ISO registrations, auctions + CP, settlements + invoices, MSOC
│   │   ├── 08_Operations/             # Daily/ · Monthly/ · Outages/ · Dispatch/ · Fuel-Logistics/ · HSE/ — sharded at volume
│   │   ├── 09_Engineering/            # tests, correction package, heat balances, drawings, manuals — interiors flex (P14)
│   │   ├── 10_Financials/             # Budget/ · Actuals/ · Variance/ · Distributions/ · Tax/
│   │   ├── 11_Insurance/              # certificates issued, surveys, asset claims
│   │   ├── 12_Correspondence/         # formal notices + letters, per counterparty
│   │   └── 13_Work-Product/           # what the team made about this asset (P21) — one exclusion per share
│   ├── lemnos/                        # CCGT — scaffold (common base, awaiting its build round)
│   ├── volcana/                       # CCGT — scaffold
│   ├── helios/                        # Solar — scaffold (no fuel folders materialize; interiors flex by type)
│   └── _multi-asset/                  # jointly-executed documents — materializes on demand (P6), never pre-created
├── 03_Index/                          # GENERATED room metadata — never hand-edited (P17)
│   ├── document_registry.csv          # the one registry — 8 columns, facts only (P15)
│   └── MAP.md                         # generated overview: tree, counts, changes, column key
├── 04_Rulebook/                       # AUTHORED room metadata — the room's law, changed only via the protocol
│   ├── principles.md                  # stamped copy — the why
│   ├── filing_standard.md             # stamped copy — the generic rules
│   └── routing_sections.md            # this room's own routing law + doctype vocabulary
└── _custodian/                        # the maintenance agent's workspace — self-described by its own README
```

## Conventions

**Codes** — lowercase, the executing entity (P2): asset codes `aetna` / `lemnos` / `volcana` / `helios`; entity code `hephaestus`; `multi` for jointly-executed documents.

**File naming:**

```text
[code]_[doctype]_[counterparty]_[YYYY-MM-DD]_[qualifier].[ext]

aetna_fsa_shell-energy_2024-03-01_executed.pdf
hem_isda-confirm_macquarie_2026-01-15_hrco-summer26.pdf
aetna_title-v-permit_ohio-epa_2023-08-12_renewal.pdf
hem_isda-master_macquarie_2023-05-01_executed.pdf
```

- `doctype` from the controlled vocabulary ([hephaestus_routing_sections](hephaestus_routing_sections.md) — each folder section's `Doctypes:` line).
- **The date is transcribed, never invented** (P20): the document's own execution/issue/as-of date; living documents take none.
- `qualifier` (optional): `executed` / `amd-1` / `draft-1` / deal identifier — every numbered qualifier hyphenates the same way ([filing_standard](filing_standard.md) carries the full vocabulary).
- **URI-safe** (P19): lowercase, hyphens, no spaces, no `& # % ( )` — paths work verbatim as `dim_source.source_uri`.
- Recurring streams drop the counterparty where redundant: `aetna_pjm-invoice_2026-06.pdf`.
- **Amendments file beside their parent** under `amd-N` qualifiers — never overwrite; adjacency plus the documents' own language answer "which governs."
- The companion records `original_filename` — people search by what they remember.

## The room-metadata layer (`03_Index/` + `04_Rulebook/`)

One registry — **`document_registry.csv`**: `file_path` (identity + provenance seam) · `document_type` · `domain` · `counterparties` · `document_date` · `summary` · `tags` · `master_agreement`. Facts only, set once at filing (P15); asset scope derives from the path; compiled from per-document companions, never hand-edited (P17). **`MAP.md`** — the generated overview the sweep refreshes. Full schema, companion model, and generation rules: [filing_standard](filing_standard.md).

**`04_Rulebook/`** is the authored sibling — the room's law (stamped `principles.md` + `filing_standard.md`, the room's own `routing_sections.md`, the onboarding guide), `dated: living`, changed only through the change protocol. Generated vs. authored is the boundary: `03_Index/` is facts about the corpus; `04_Rulebook/` is the rules the corpus is filed under.

## Asset-type extension pattern

The category set (`01`–`13`) is identical for every asset (P6); technology differences live in two places only (P14):

1. **Which document types actually occur** — a battery has no Title V permit or gas transport; a solar asset adds irradiance and degradation studies. Doctype `applies:` tags carry this; absent types simply never file, and their conditional folders never materialize.
2. **Category interiors** — the same `09_Engineering/` holds turbine specs and heat balances for a CCGT, augmentation plans and capacity-fade tests for a battery, and shared grid-intertie material for both. Interiors flex; categories never do. A document family genuinely fitting *no* category is a proposal for a new one (P7) — never a type-specific dumping ground.

---

## Related

- [principles](principles.md) — the 29 principles + category-worthiness criteria this example was derived under
- [filing_standard](filing_standard.md) — the generic operative standard (registry schema, naming, referees, change protocol)
- [hephaestus_routing_sections](hephaestus_routing_sections.md) — the example room's routing law: per-folder sections + the doctype vocabulary