# visualization/correlation.py

import plotly.graph_objects as go
import pandas as pd
import numpy as np

def get_correlation_matrix(df):
    """
    Renders an interactive correlation matrix heatmap.
    """
    cols = ["HR", "SpO2", "SBP", "DBP", "MAP", "EtCO2", "RR"]
    # Filter to only columns that exist and have numeric type
    available_cols = [c for c in cols if c in df.columns]
    
    if len(df) < 2 or len(available_cols) < 2:
        # Not enough data or columns to build correlation
        fig = go.Figure()
        fig.update_layout(
            title="<b>Correlation Matrix (Awaiting Data)</b>",
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            height=300
        )
        return fig
        
    corr_df = df[available_cols].corr().round(2)
    
    # Fill nan with 0 for coloring
    corr_matrix = corr_df.fillna(0.0).values
    
    # Text annotation matrix
    text_matrix = []
    for r in range(len(available_cols)):
        row_text = []
        for c in range(len(available_cols)):
            row_text.append(f"{corr_matrix[r, c]}")
        text_matrix.append(row_text)
        
    fig = go.Figure(data=go.Heatmap(
        z=corr_matrix,
        x=available_cols,
        y=available_cols,
        zmin=-1.0,
        zmax=1.0,
        colorscale="RdBu", # red is positive, blue is negative correlation (or vice versa)
        showscale=True,
        colorbar=dict(
            title="Corr",
            tickvals=[-1, 0, 1],
            tickfont=dict(color="#8fa5bd")
        ),
        text=text_matrix,
        texttemplate="%{text}",
        hoverinfo="x+y+z"
    ))
    
    fig.update_layout(
        title=dict(
            text="<b>Vital Signs Correlation Matrix</b>",
            font=dict(size=16, color="#edf5ff")
        ),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        margin=dict(l=50, r=20, t=50, b=40),
        height=320
    )
    
    return fig
