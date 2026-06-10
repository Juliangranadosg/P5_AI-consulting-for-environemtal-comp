# Implementation Plan — Phase 1 MRV Screening Dashboard
## Client: 30–50 Employee Environmental Company

---

## Week-by-Week Plan (15 Weeks)

| Week | Phase | Activities | Owner | Output |
|------|-------|-----------|-------|--------|
| 1 | Discovery | Confirm 2 pilot geographies; inventory existing data; interview 2 staff on current screening process | Project lead + ecologist | Scoping document |
| 2 | Data | Pull GBIF occurrence data for pilot geographies; download GFW tree cover loss data; clean and structure CSVs | Analyst | 3 clean data files |
| 3 | Data | Validate data quality; flag gaps; document confidence levels for each data layer | Analyst + ecologist | Data quality report |
| 4 | Dashboard | Build Tableau dashboard — KPI cards, bar charts, risk signals | Analyst | Dashboard v0.1 |
| 5 | Dashboard | Add forest-risk layer, biodiversity density map, AI feasibility evidence | Analyst | Dashboard v0.2 |
| 6 | Validation | Expert review with ecologist; check ecological validity of all indicators; adjust thresholds | Ecologist + analyst | Validated dashboard |
| 7 | Refinement | CEO review session; refine language and layout for non-technical readability | CEO + analyst | Dashboard v1.0 |
| 8 | Handover | Write methodology document; train 2 staff members; write pilot report and Phase 2 recommendation | Project lead | Final deliverables |

---

## Roles and Responsibilities

| Role | Time commitment | Responsibilities |
|------|----------------|-----------------|
| Project lead (internal or consultant) | 3 days/week | Coordination, methodology, deliverables |
| Data analyst (internal or junior consultant) | 2–3 days/week | Data processing, Tableau build |
| Ecologist (internal staff member) | 3–4 days total | Validate ecological indicators; interpret data gaps |
| CEO (Cleo) | 2 sessions of 2 hours | Review at Week 4 and Week 7 |

---

## Tools Required

| Tool | Cost | Purpose |
|------|------|---------|
| Tableau Public | Free | Dashboard build and visualisation |
| Python (pandas) | Free | Data cleaning and preparation |
| GBIF API or download | Free | Species occurrence data |
| Global Forest Watch download | Free | Tree cover loss data |
| GitHub or shared folder | Free | Version control and file sharing |
| Google Sheets or Excel | Free / existing | Supplementary data entry |

---

## Phase 2 and Phase 3 Preview

### Phase 2 — AI Field Monitoring (Weeks 15–18)
- Deploy pre-trained image classifier for camera-trap data
- Integrate acoustic monitoring sensor data (BirdNET or ARBIMON)
- Add satellite biomass estimation layer via GFW API
- Estimated cost: $25,000–$35,000
- Key dependency: at least one field site with camera traps or acoustic sensors operating

### Phase 3 — Reporting Automation (Weeks 6–8)
- Use LLM (GPT-4 or equivalent) to draft TNFD-aligned project reports from structured Phase 1–2 data
- Human expert review mandatory before any external publication
- Estimated cost: $15,000–$20,000
- Key dependency: Phase 2 data pipeline operational and validated

