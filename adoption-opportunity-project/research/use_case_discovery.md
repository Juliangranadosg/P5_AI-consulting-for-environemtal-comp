# Use Case Discovery and AI Adoption Recommendation
## Client: 30–50 Employee Environmental Company
## Sector: Biodiversity Credits, Carbon Credits, Rewilding, Conservation

---

## 1. Stakeholder Context

**CEO (Cleo)** is not scared of AI but is worried about hype. Key concerns:
- "Everyone is promising transformation"
- "Vendors are pushing tools"
- "I don't know if investing now creates real value or burns budget"

**Decision constraint:** No internal dataset available. Any pilot must be built on public data with realistic cost assumptions.

**What Cleo needs to walk away with:**
1. Evidence that AI adoption in this sector is real, not only hype
2. A clear, focused use case that is defensible and practical for their company size
3. A sensible first investment that does not require a large platform purchase

---

## 2. Business Pain Points Identified (Desk Research)

| Pain Point | Source of Evidence | Priority |
|-----------|-------------------|----------|
| Manual MRV is slow, expensive, and hard to audit | Deloitte, Nature Tech Collective | **Critical** |
| Greenwashing scrutiny threatens buyer confidence | BCG, Reuters | **Critical** |
| Geographic data gaps in tropical project areas | GBIF gap analysis | **High** |
| No scalable way to screen multiple project geographies fast | Market gap (no single tool) | **High** |
| Species monitoring requires repeated costly fieldwork | Camera-trap literature | **High** |
| Reporting to TNFD / CSRD-aligned buyers is time-consuming | TNFD documentation | **Medium** |
| Small team cannot scale manual processes as portfolio grows | Company size assumption | **Medium** |

---

## 3. Use Cases Considered

### Use Case A — AI-Supported MRV Dashboard (Screening Tool)
**Description:** Build a Tableau-based decision tool that combines public biodiversity and forest-risk data to help screen potential project areas before committing to expensive fieldwork.

**AI functions inside this use case:**
- Public data aggregation from GBIF (biodiversity density) and GFW (forest-loss risk)
- AI-assisted species classification from camera-trap images (feasibility evidence only in pilot)
- Confidence scoring and data-gap flagging
- Visualisation layer for CEO and buyer communication

**Why it matters:** Directly addresses the credibility bottleneck. Faster screening means more projects evaluated with less cost. Dashboard gives buyers visible evidence, not just verbal claims.

**Feasibility for 30–50 employees:** High. Can start with public data, Tableau, and one data analyst. No ML infrastructure required in Phase 1.

**Evidence strength:** High. Operational examples from GFW, Pachama, Deloitte.

---

### Use Case B — AI-Assisted Field Species Monitoring (Camera Trap Classifier)
**Description:** Deploy an AI image classification model (using pre-trained models such as iNaturalist/BioTrove-trained classifiers) to reduce manual review of camera-trap footage during fieldwork.

**Why it matters:** Each field survey currently requires manual review of thousands of images by ecologists. AI pre-filtering can reduce review time by 60–80% according to published benchmarks.

**Feasibility for 30–50 employees:** Medium. Requires field cameras and a basic data pipeline. Can be introduced as a Phase 2 component inside Use Case A.

**Evidence strength:** High. YOLOv10 curlew study (F1 > 95%), iNaturalist Challenge benchmarks, BioTrove dataset.

---

### Use Case C — AI-Generated TNFD-Aligned Reporting
**Description:** Use LLMs (e.g., GPT-4 or Claude) to help draft TNFD-aligned nature disclosure reports for buyers based on project MRV data.

**Why it matters:** TNFD reporting is time-consuming and requires structured input. AI can draft structured reports faster if given verified data inputs.

**Feasibility for 30–50 employees:** High in terms of adoption. Medium in terms of safety — outputs need expert review to prevent greenwashing.

**Evidence strength:** Medium. LLM reporting tools are widely available but not yet validated against TNFD audit standards.

**Risk:** Highest greenwashing risk of the three options if not carefully controlled.

---

## 4. Use Case Selection and Justification

### SELECTED USE CASE: **Use Case A — AI-Supported MRV Screening Dashboard**

**Full name:** AI-Supported MRV Dashboard for Biodiversity and Carbon-Credit Project Screening

**Why this use case wins:**

| Criterion | Assessment |
|-----------|-----------|
| Directly addresses core pain point | Yes — credibility and verification cost |
| Evidence-backed (not hype) | Yes — GFW, Pachama, Deloitte operational examples |
| Feasible for 30–50 employees | Yes — Tableau + public data, no ML infrastructure in Phase 1 |
| Scalable | Yes — dashboard can add geographies and data layers over time |
| Positions company with buyers | Yes — visible, auditable evidence layer improves buyer confidence |
| Low first-investment risk | Yes — 8–10 week pilot, no large platform required |
| Aligns with TNFD/CSRD demand | Yes — metrics can be structured to TNFD framework |

---

## 5. What the Use Case Does

The system helps the company assess whether a potential conservation, rewilding, biodiversity-credit, or carbon-credit project area has enough public evidence to justify deeper field investment.

**Phase 1 — Tableau MRV Screening Dashboard (this project)**
- Inputs: GBIF occurrence records, GFW tree cover loss data, iNaturalist/BioTrove feasibility evidence
- Processing: Cleaned and structured CSV files, Tableau workbook
- Outputs: Interactive dashboard showing biodiversity data density, forest-risk signals, AI feasibility evidence, and investment recommendation scorecard

**Phase 2 — AI Component Integration (after pilot validation)**
- Add camera-trap image classifier (pre-trained model, human validation required)
- Add acoustic monitoring data layer
- Add satellite-based biomass estimation via GFW API or Planet Labs

**Phase 3 — Reporting Automation (after Phase 2)**
- AI-assisted TNFD-aligned report drafting from structured Phase 1–2 data
- Human expert review mandatory before any external publication

---

## 6. What AI Does vs. What Humans Do

| Task | AI Role | Human Role |
|------|---------|-----------|
| Aggregate public biodiversity and forest data | Automate data pull and cleaning | Set criteria, validate sources |
| Flag geographic data gaps | Algorithmic gap detection | Interpret ecological significance |
| Species classification from images | Pre-filter image sets, flag uncertain classifications | Final review and taxonomic validation |
| Forest-risk scoring | Generate risk signal from satellite data | Contextualise within local ecology and policy |
| Dashboard interpretation | None | CEO and ecologists interpret for decisions |
| Credit issuance recommendation | None — AI does not make this decision | Ecologists and compliance team decide |

---

## 7. Datasets Selected and Why

| Dataset | Source | Role in Dashboard | Tableau Metrics |
|---------|--------|-------------------|-----------------|
| GBIF Species Occurrences | gbif.org | Biodiversity data density and monitoring coverage | Occurrence count by country, trend by year, taxonomic gaps |
| GFW Tree Cover Loss | globalforestwatch.org | Forest-risk signal for project screening | Annual loss by country, loss trend, risk ranking |
| BioTrove / iNaturalist | HuggingFace / Kaggle | AI feasibility evidence (not model training) | Species coverage, image availability, data imbalance |
| Market signals (structured) | Reports (WEF, BCG, McKinsey, TNFD) | Market context for CEO decision slide | Market size, growth potential, credibility risk score |

---

## 8. Final Recommendation for Cleo

> **Invest now — but only in a focused 8–10 week pilot.**

Do not buy a large AI platform. Do not attempt to automate biodiversity credit scoring. Do not deploy a chatbot as a first AI investment.

The strongest first move is a **Tableau-based AI-supported MRV screening dashboard** that combines public biodiversity and forest data, demonstrates AI feasibility with public image datasets, and gives Cleo a credible, auditable, and buyer-visible evidence layer for project decisions.

This approach:
- Costs a fraction of a vendor platform
- Produces a real asset the company can use and build on
- Does not create greenwashing risk if methodology is documented
- Positions the company ahead of competitors who are still doing everything manually
- Creates a foundation for AI expansion in Phase 2 and 3

---

