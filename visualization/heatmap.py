# visualization/heatmap.py

import pandas as pd
import numpy as np
import plotly.graph_objects as go
from utils.normalization import normalize_vitals

def get_vitals_heatmap(df):
    """
    Renders a heatmap of vital signs over time.
    Color is based on normalized deviations, hover displays raw values.
    """
    if len(df) == 0:
        return go.Figure()
        
    params = ["HR", "SpO2", "SBP", "DBP", "EtCO2", "RR"]
    
    # Compute normalized matrix
    norm_matrix = []
    raw_matrix = []
    
    for idx, row in df.iterrows():
        # Get normalized values
        v = {k: row[k] for k in params if k in row}
        norm_v = normalize_vitals(v)
        norm_matrix.append([norm_v.get(p, 0.5) for p in params])
        raw_matrix.append([row.get(p, np.nan) for p in params])
        
    norm_matrix = np.array(norm_matrix).T # Transpose: rows = params, cols = time
    raw_matrix = np.array(raw_matrix).T
    
    timestamps = df["Timestamp"].tolist()
    
    # Text annotation matrix
    text_matrix = []
    for r_idx, p in enumerate(params):
        row_text = []
        for c_idx, ts in enumerate(timestamps):
            val = raw_matrix[r_idx, c_idx]
            row_text.append(f"<b>Time:</b> {ts}<br><b>{p}:</b> {val}<extra></extra>")
        text_matrix.append(row_text)
        
    fig = go.Figure(data=go.Heatmap(
        z=norm_matrix,
        x=timestamps,
        y=params,
        colorscale="RdYlBu_r", # Red = high deviation/danger, Blue = low/stable (or vice versa, reversed RdYlBu)
        showscale=True,
        colorbar=dict(
            title="Norm. Value",
            tickvals=[0, 0.5, 1],
            ticktext=["Low", "Normal", "High"],
            tickfont=dict(color="#8fa5bd")
        ),
        text=text_matrix,
        hoverinfo="text"
    ))
    
    fig.update_layout(
        title=dict(
            text="<b>Vital Sign Heatmap Over Time</b>",
            font=dict(size=16, color="#edf5ff")
        ),
        xaxis=dict(
            title="Reading Timestamp",
            gridcolor="#1b3048",
            color="#8fa5bd"
        ),
        yaxis=dict(
            gridcolor="#1b3048",
            color="#8fa5bd"
        ),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        margin=dict(l=60, r=20, t=50, b=40),
        height=320
    )
    
    return fig
