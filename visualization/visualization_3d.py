# visualization/visualization_3d.py

import plotly.graph_objects as go
import pandas as pd
import numpy as np

def get_3d_vital_space(df):
    """
    X = HR, Y = SpO2, Z = EtCO2
    Points connected sequentially by lines.
    """
    if len(df) == 0:
        return go.Figure()

    fig = go.Figure()
    
    # Extract prediction labels if available, default to "Stable"
    preds = df["Prediction"].tolist() if "Prediction" in df.columns else ["Stable"] * len(df)
    
    # Build text descriptions for hover
    hover_texts = []
    for idx, row in df.iterrows():
        pred = row.get("Prediction", "N/A")
        ts = row.get("Timestamp", "N/A")
        hover_texts.append(
            f"<b>Time:</b> {ts}<br>"
            f"<b>HR:</b> {row['HR']} bpm<br>"
            f"<b>SpO2:</b> {row['SpO2']}%<br>"
            f"<b>EtCO2:</b> {row['EtCO2']} mmHg<br>"
            f"<b>Prediction:</b> {pred}<extra></extra>"
        )

    # Add the lines connecting sequential readings
    fig.add_trace(go.Scatter3d(
        x=df["HR"],
        y=df["SpO2"],
        z=df["EtCO2"],
        mode="lines+markers",
        line=dict(
            color="#55d9ff",
            width=3
        ),
        marker=dict(
            size=6,
            color="#ffbf69",
            opacity=0.9
        ),
        text=hover_texts,
        hovertemplate="%{text}"
    ))

    fig.update_layout(
        title=dict(
            text="<b>3D Vital Space Trajectory</b>",
            font=dict(color="#edf5ff", size=16)
        ),
        scene=dict(
            xaxis=dict(
                title="Heart Rate (bpm)",
                gridcolor="#1b3048",
                backgroundcolor="rgba(13,26,43,0.4)",
                color="#8fa5bd"
            ),
            yaxis=dict(
                title="SpO2 (%)",
                gridcolor="#1b3048",
                backgroundcolor="rgba(13,26,43,0.4)",
                color="#8fa5bd"
            ),
            zaxis=dict(
                title="EtCO2 (mmHg)",
                gridcolor="#1b3048",
                backgroundcolor="rgba(13,26,43,0.4)",
                color="#8fa5bd"
            ),
            camera=dict(
                eye=dict(x=1.5, y=1.5, z=1.5)
            )
        ),
        paper_bgcolor="rgba(0,0,0,0)",
        margin=dict(l=0, r=0, t=40, b=0),
        height=500
    )

    return fig

def get_3d_vital_landscape(df):
    """
    X = HR, Y = SpO2, Z = MAP
    Point size = Risk Score / Confidence
    Point color = Prediction class
    """
    if len(df) == 0:
        return go.Figure()

    fig = go.Figure()
    
    # Map colors for categories
    color_map = {
        "Stable": "#35d39b",            # Green
        "Attention Required": "#ffbf69", # Amber
        "Critical Trend": "#ff6b7a"      # Red
    }
    
    # Group data by prediction to display separate legend items
    categories = ["Stable", "Attention Required", "Critical Trend"]
    
    for cat in categories:
        sub_df = df[df["Prediction"] == cat]
        if len(sub_df) == 0:
            continue
            
        sizes = []
        hover_texts = []
        for idx, row in sub_df.iterrows():
            risk = row.get("Risk Score", 50.0)
            # Map size: min 6, max 20 based on risk score
            sz = 6 + (risk / 100.0) * 14
            sizes.append(sz)
            
            ts = row.get("Timestamp", "N/A")
            hr = row["HR"]
            spo2 = row["SpO2"]
            map_val = row["MAP"]
            pred = row.get("Prediction", "N/A")
            score = row.get("Risk Score", 0)
            
            hover_texts.append(
                f"<b>Time:</b> {ts}<br>"
                f"<b>HR:</b> {hr} bpm<br>"
                f"<b>SpO2:</b> {spo2}%<br>"
                f"<b>MAP:</b> {map_val:.1f} mmHg<br>"
                f"<b>Status:</b> {pred}<br>"
                f"<b>Risk Score:</b> {score}%<extra></extra>"
            )
            
        fig.add_trace(go.Scatter3d(
            x=sub_df["HR"],
            y=sub_df["SpO2"],
            z=sub_df["MAP"],
            mode="markers",
            name=cat,
            marker=dict(
                size=sizes,
                color=color_map.get(cat, "#edf5ff"),
                opacity=0.85,
                line=dict(color="#1b3048", width=1)
            ),
            text=hover_texts,
            hovertemplate="%{text}"
        ))

    fig.update_layout(
        title=dict(
            text="<b>3D Patient Vital Landscape</b>",
            font=dict(color="#edf5ff", size=16)
        ),
        scene=dict(
            xaxis=dict(
                title="Heart Rate (bpm)",
                gridcolor="#1b3048",
                backgroundcolor="rgba(13,26,43,0.4)",
                color="#8fa5bd"
            ),
            yaxis=dict(
                title="SpO2 (%)",
                gridcolor="#1b3048",
                backgroundcolor="rgba(13,26,43,0.4)",
                color="#8fa5bd"
            ),
            zaxis=dict(
                title="MAP (mmHg)",
                gridcolor="#1b3048",
                backgroundcolor="rgba(13,26,43,0.4)",
                color="#8fa5bd"
            ),
            camera=dict(
                eye=dict(x=1.7, y=1.7, z=1.2)
            )
        ),
        paper_bgcolor="rgba(0,0,0,0)",
        margin=dict(l=0, r=0, t=40, b=0),
        height=500,
        legend=dict(
            font=dict(color="#edf5ff"),
            yanchor="top",
            y=0.9,
            xanchor="left",
            x=0.1
        )
    )

    return fig
