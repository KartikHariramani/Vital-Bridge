# visualization/trends.py

import plotly.graph_objects as go

def get_trend_chart(df, param_name, title, color, unit):
    """
    Generates a single line plot for a vital sign parameter.
    """
    fig = go.Figure()
    
    fig.add_trace(go.Scatter(
        x=df["Timestamp"],
        y=df[param_name],
        mode="lines+markers",
        name=param_name,
        line=dict(color=color, width=3),
        marker=dict(size=7, color=color, symbol="circle"),
        hovertemplate=f"<b>Time:</b> %{{x}}<br><b>{param_name}:</b> %{{y}} {unit}<extra></extra>"
    ))
    
    fig.update_layout(
        title=dict(
            text=f"<b>{title}</b>",
            font=dict(size=16, color="#edf5ff")
        ),
        xaxis=dict(
            title="Timestamp",
            gridcolor="#1b3048",
            color="#8fa5bd"
        ),
        yaxis=dict(
            title=unit,
            gridcolor="#1b3048",
            color="#8fa5bd"
        ),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        margin=dict(l=40, r=20, t=50, b=40),
        height=280,
        hovermode="x unified"
    )
    
    return fig

def get_bp_trend_chart(df):
    """
    Generates a combined chart for SBP, DBP, and MAP.
    """
    fig = go.Figure()
    
    # Systolic (Reddish/Amber)
    fig.add_trace(go.Scatter(
        x=df["Timestamp"],
        y=df["SBP"],
        mode="lines+markers",
        name="Systolic (SBP)",
        line=dict(color="#ff6b7a", width=2.5),
        marker=dict(size=6),
        hovertemplate="<b>SBP:</b> %{y} mmHg<extra></extra>"
    ))
    
    # Diastolic (Blueish/Teal)
    fig.add_trace(go.Scatter(
        x=df["Timestamp"],
        y=df["DBP"],
        mode="lines+markers",
        name="Diastolic (DBP)",
        line=dict(color="#35d39b", width=2.5),
        marker=dict(size=6),
        hovertemplate="<b>DBP:</b> %{y} mmHg<extra></extra>"
    ))
    
    # MAP (Orange/Yellow)
    if "MAP" in df.columns:
        fig.add_trace(go.Scatter(
            x=df["Timestamp"],
            y=df["MAP"],
            mode="lines+markers",
            name="Mean Arterial (MAP)",
            line=dict(color="#ffbf69", width=2, dash="dash"),
            marker=dict(size=5),
            hovertemplate="<b>MAP:</b> %{y} mmHg<extra></extra>"
        ))
        
    fig.update_layout(
        title=dict(
            text="<b>Blood Pressure Trend</b>",
            font=dict(size=16, color="#edf5ff")
        ),
        xaxis=dict(
            title="Timestamp",
            gridcolor="#1b3048",
            color="#8fa5bd"
        ),
        yaxis=dict(
            title="mmHg",
            gridcolor="#1b3048",
            color="#8fa5bd"
        ),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        margin=dict(l=40, r=20, t=50, b=40),
        height=280,
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.02,
            xanchor="right",
            x=1,
            font=dict(color="#edf5ff")
        ),
        hovermode="x unified"
    )
    
    return fig
