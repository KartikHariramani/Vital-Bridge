# visualization/radar.py

import plotly.graph_objects as go
from utils.normalization import normalize_vitals

def get_radar_chart(latest_vitals):
    """
    Renders the radar chart for the current patient vital profile.
    Values are normalized between 0 and 1 to prevent scale distortion.
    """
    normalized = normalize_vitals(latest_vitals)
    
    categories = ["HR", "SpO2", "SBP", "DBP", "MAP", "EtCO2", "RR"]
    values = [normalized.get(cat, 0.5) for cat in categories]
    # Close the radar loop
    categories_loop = categories + [categories[0]]
    values_loop = values + [values[0]]
    
    # Text labels (original values to show on hover)
    hover_texts = []
    for cat in categories:
        val = latest_vitals.get(cat, "N/A")
        hover_texts.append(f"{cat}: {val}")
    hover_texts_loop = hover_texts + [hover_texts[0]]
    
    fig = go.Figure()
    
    fig.add_trace(go.Scatterpolar(
        r=values_loop,
        theta=categories_loop,
        fill="toself",
        name="Patient Vital Profile",
        line=dict(color="#55d9ff", width=2.5),
        fillcolor="rgba(85, 217, 255, 0.2)",
        text=hover_texts_loop,
        hovertemplate="<b>%{text}</b><extra></extra>"
    ))
    
    fig.update_layout(
        polar=dict(
            radialaxis=dict(
                visible=True,
                range=[0, 1],
                gridcolor="#1b3048",
                linecolor="#1b3048",
                tickfont=dict(color="#8fa5bd")
            ),
            angularaxis=dict(
                gridcolor="#1b3048",
                linecolor="#1b3048",
                tickfont=dict(color="#edf5ff", size=11)
            ),
            bgcolor="rgba(0,0,0,0)"
        ),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        margin=dict(l=40, r=40, t=40, b=40),
        height=320,
        showlegend=False
    )
    
    return fig
