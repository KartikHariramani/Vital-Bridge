# visualization/risk_gauge.py

import plotly.graph_objects as go

def get_risk_gauge(risk_score):
    """
    Renders a gauge chart representing the prototype risk score.
    """
    # Define colors based on score
    if risk_score < 30:
        color = "#35d39b" # Green
        level = "LOW RISK"
    elif risk_score < 70:
        color = "#ffbf69" # Amber
        level = "MODERATE RISK"
    else:
        color = "#ff6b7a" # Red
        level = "HIGH RISK"
        
    fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=risk_score,
        domain={'x': [0, 1], 'y': [0, 1]},
        title={'text': f"<b>PROTOTYPE RISK SCORE</b><br><span style='font-size:0.8em;color:{color}'>{level}</span>", 'font': {'color': '#edf5ff', 'size': 16}},
        gauge={
            'axis': {'range': [None, 100], 'tickwidth': 1, 'tickcolor': "#8fa5bd", 'tickfont': {'color': '#8fa5bd'}},
            'bar': {'color': color},
            'bgcolor': "rgba(13, 26, 43, 0.8)",
            'borderwidth': 1,
            'bordercolor': "#1b3048",
            'steps': [
                {'range': [0, 30], 'color': 'rgba(53, 211, 155, 0.1)'},
                {'range': [30, 70], 'color': 'rgba(255, 191, 105, 0.1)'},
                {'range': [70, 100], 'color': 'rgba(255, 107, 122, 0.1)'}
            ],
            'threshold': {
                'line': {'color': "#ff6b7a", 'width': 3},
                'thickness': 0.75,
                'value': risk_score
            }
        }
    ))
    
    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        font={'color': "#edf5ff", 'family': "Inter, sans-serif"},
        height=250,
        margin=dict(l=30, r=30, t=50, b=20)
    )
    
    return fig
