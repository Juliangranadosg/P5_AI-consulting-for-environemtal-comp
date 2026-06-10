# AI Adoption Opportunity Project
## Sector: Biodiversity Credits, Carbon Credits, Rewilding, Conservation
## Client: 30–50 Employee Environmental SME ("Cleo's company")

---

## Project Summary

This project presents a complete AI adoption business case for a small environmental company working in biodiversity credits, carbon credits, rewilding, and nature conservation.

**Core question answered:** Where does market data show AI adoption is worth exploring for this sector and company size — and what should the first investment look like?

**Recommendation:** Invest in a focused 15–18 week AI-supported MRV (Monitoring, Reporting, and Verification) screening dashboard pilot, using public data (GBIF, Global Forest Watch) and Tableau. Estimated cost: ~$15,000. Estimated payback: 5–9 months.

---

## Repository Structure

```
ai-adoption-opportunity-project/
├── data/
│   ├── raw/
│   └── processed/
│       ├── market_signals.csv
│       ├── ai_use_cases.csv
│       └── risk_mapping.csv
├── research/
│   ├── market_research.md
│   ├── opportunities_risks.md
│   └── use_case_discovery.md
├── dashboard/
│   ├── dashboard.twbx
│   └── dashboard_documentation.md
├── implementation/
│   ├── solution_proposal.md
│   └── implementation_plan.md
├── cost_estimation/
│   ├── cost_analysis.md
│   └── timeline_estimate.md
├── requirements.txt
└── README.md
```

---

## Tableau Dashboard

**Tableau Public link:** (https://prod-uk-a.online.tableau.com/#/site/gragalvj-b62ce447ce/views/AIinplementationstrategy/Dashboard1?:iid=1)

**Dashboard sections:**
1. KPI Market Signals — key market numbers and credibility signals
2. AI Adoption Evidence — quantified proof AI works in this sector
3. Use Case Priority — 8 use cases ranked by evidence, value, and fit
4. Risk Heatmap — 12 adoption risks by severity and likelihood

---

## Key Findings

| Finding | Evidence |
|---------|----------|
| Biodiversity credit market could reach $69B by 2050 | WEF / McKinsey 2023 |
| Only 18% of ESG AI tools have validated methodology | Literature review |
| AI reduces manual image review time by ~75% | Camera-trap studies |
| AI species classification achieves ~92% accuracy | iNaturalist benchmarks |
| Greenwashing risk affects ~30% of current projects | BCG 2023 |
| 50,000 EU companies now required to report biodiversity | CSRD / ESRS E4 |

---

## Recommended Use Case

**AI-Supported MRV Screening Dashboard**

| Dimension | Detail |
|-----------|--------|
| Phase | 1 of 3 |
| Duration | 8–10 weeks |
| Estimated cost | ~$15,000 |
| Annual saving | $20,000–$35,000 |
| Payback | 5–9 months |
| Tools | Tableau Public, Python/pandas, GBIF API, GFW data (all free) |

---

## Public Datasets Used

| Dataset | Source | Purpose |
|---------|--------|---------|
| GBIF Species Occurrences | gbif.org | Biodiversity data density |
| GFW Tree Cover Loss | globalforestwatch.org | Forest-risk signal |
| BioTrove / iNaturalist | HuggingFace / Kaggle | AI feasibility evidence |

---

## Setup

```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
# Open dashboard/dashboard.twbx in Tableau Public
```

---

## Key Sources

WEF Nature Economy 2023 · McKinsey Nature Analytics 2023 · BCG Biodiversity Credits 2023 · TNFD v1.0 · EU CSRD/ESRS E4 · Reuters/WWF Forest Foresight · Deloitte Biodiversity Dashboard · Nature Tech Collective · GBIF 2023 · Global Forest Watch · iNaturalist Challenge 2021 · YOLOv10 curlew study 2024 · Pachama/Terrasos
