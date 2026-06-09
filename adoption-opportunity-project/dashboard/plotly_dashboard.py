import pandas as pd
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import os

# File paths — reads from your data/processed/ folder
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(BASE, "data", "processed")
OUT  = os.path.join(BASE, "dashboard", "ai_adoption_dashboard.html")

C = {
    "green":  "#1D9E75",
    "teal":   "#5DCAA5",
    "blue":   "#3A85D4",
    "amber":  "#BA7517",
    "coral":  "#D85A30",
    "bg":     "#152a1e",
    "paper":  "#0f1a14",
    "grid":   "#1e3d28",
    "text":   "#8ab89a",
    "light":  "#7ecca0",
}

#helper functions

def band_colour(score):
    """Assign bar colour based on priority score."""
    if score >= 8:   return C["green"]
    if score >= 6.5: return C["blue"]
    if score >= 5:   return C["amber"]
    return C["coral"]

def risk_colour(sev, lik):
    """Assign dot colour based on severity and likelihood."""
    if sev >= 8 and lik >= 7: return C["coral"]
    if sev >= 7 or  lik >= 7: return C["amber"]
    if sev >= 5 or  lik >= 5: return C["teal"]
    return "#5a8a6a"

# Load CSVs
ms = pd.read_csv(os.path.join(DATA, "market_signals.csv"))
uc = pd.read_csv(os.path.join(DATA, "ai_use_cases.csv"))
rm = pd.read_csv(os.path.join(DATA, "risk_mapping.csv"))

# Add short display names to use cases
short_names = [
    "MRV Dashboard", "Species ID", "Forest Risk", "Acoustic Monitor",
    "Biomass Est.", "TNFD Reports", "Stakeholder Bot", "Auto Scoring"
]
uc["short_name"]   = short_names
uc["bar_colour"]   = uc["overall_priority_score"].apply(band_colour)
uc["hype_inverse"] = 10 - uc["hype_risk_score"]

# Add short names and colours to risks
rm["short_name"] = rm["risk_name"].str[:28]
rm["dot_colour"] = rm.apply(
    lambda r: risk_colour(r["severity_score"], r["likelihood_score"]), axis=1
)

#create chart grid

fig = make_subplots(
    rows=2, cols=2,
    subplot_titles=[
        "AI Effectiveness Evidence (%)",
        "Use Case Priority Ranking",
        "Hype vs Evidence Matrix",
        "Risk Heatmap — Severity vs Likelihood",
    ],
    vertical_spacing=0.14,
    horizontal_spacing=0.10,
)

#chart 1

ai = ms[ms["signal_category"] == "AI Adoption"].sort_values("value", ascending=True)
ai_labels = [
    "Manual image review saved",
    "Species classification accuracy",
    "Monitoring cost reduction",
    "Env. firms using AI",
    "Curlew detection F1 (YOLOv10)"
]

fig.add_trace(go.Bar(
    orientation="h",
    x=ai["value"].tolist(),
    y=ai_labels,
    marker_color=[C["green"], C["green"], C["teal"], C["teal"], C["green"]],
    text=[f"{v}%" for v in ai["value"].tolist()],
    textposition="outside",
    textfont=dict(color=C["light"], size=11),
    hovertemplate="<b>%{y}</b><br>Value: %{x}%<extra></extra>",
    showlegend=False,
), row=1, col=1)

#chart 2

uc_sorted = uc.sort_values("overall_priority_score", ascending=True)

fig.add_trace(go.Bar(
    orientation="h",
    x=uc_sorted["overall_priority_score"].tolist(),
    y=uc_sorted["short_name"].tolist(),
    marker_color=uc_sorted["bar_colour"].tolist(),
    text=[f"{s:.1f}" for s in uc_sorted["overall_priority_score"].tolist()],
    textposition="outside",
    textfont=dict(color=C["light"], size=11),
    hovertemplate="<b>%{y}</b><br>Priority score: %{x}<extra></extra>",
    showlegend=False,
), row=1, col=2)

#chart 3

fig.add_trace(go.Scatter(
    x=uc["evidence_strength_score"].tolist(),
    y=uc["hype_inverse"].tolist(),
    mode="markers+text",
    text=uc["short_name"].tolist(),
    textposition="top center",
    textfont=dict(size=9, color=C["text"]),
    marker=dict(
        size=[s * 4 for s in uc["overall_priority_score"].tolist()],
        color=uc["bar_colour"].tolist(),
        opacity=0.85,
        line=dict(color="rgba(255,255,255,0.15)", width=1),
    ),
    hovertemplate="<b>%{text}</b><br>Evidence: %{x}/10<br>Low hype: %{y}/10<extra></extra>",
    showlegend=False,
), row=2, col=1)

# global layout and styling

fig.update_layout(
    height=800,
    paper_bgcolor=C["paper"],
    plot_bgcolor=C["bg"],
    font=dict(family="sans-serif", color=C["text"], size=11),
    title=dict(
        text="🌿  AI Adoption Opportunity — Biodiversity Credits · Carbon Credits · Rewilding",
        font=dict(size=16, color=C["light"]),
        x=0.01,
    ),
    margin=dict(l=20, r=20, t=60, b=20),
)

# Axis ranges and labels
fig.update_xaxes(gridcolor=C["grid"], zerolinecolor=C["grid"])
fig.update_yaxes(gridcolor=C["grid"], zerolinecolor=C["grid"])
fig.update_xaxes(range=[0, 115], row=1, col=1, visible=False)
fig.update_xaxes(range=[0, 13],  row=1, col=2, visible=False)
fig.update_xaxes(range=[0, 11],  row=2, col=1, title_text="Evidence strength →")
fig.update_xaxes(range=[0, 11],  row=2, col=2, title_text="Likelihood →")
fig.update_yaxes(range=[0, 11],  row=2, col=1, title_text="← Low hype risk")
fig.update_yaxes(range=[0, 11],  row=2, col=2, title_text="Severity →")

# Style the subplot titles
for ann in fig.layout.annotations:
    ann.font.color = "#5a8a6a"
    ann.font.size  = 11

fig.write_html(
    OUT,
    full_html=True,
    include_plotlyjs="cdn",
    config={"displayModeBar": False},
)

print(f"✅ Dashboard saved to: {OUT}")
print("   Open ai_adoption_dashboard.html in your browser.")