# pages/trends.py

import streamlit as st
import pandas as pd
from utils.theme import inject_theme_and_header, inject_disclaimer
from visualization.trends import get_trend_chart, get_bp_trend_chart

st.set_page_config(
    page_title="VitalBridge - Live Trends",
    page_icon="📈",
    layout="wide"
)

inject_theme_and_header()

st.subheader("📈 Real-Time 2D Vital Trend Charts")

if not st.session_state.history:
    st.info("Awaiting clinical data. Go to the Home reception center or Data Import to load records.")
else:
    df = pd.DataFrame(st.session_state.history)
    
    # 2x2 grid layout
    col1, col2 = st.columns(2)
    
    # Heart Rate
    with col1:
        st.plotly_chart(get_trend_chart(df, "HR", "Heart Rate (HR)", "#ff6b7a", "bpm"), use_container_width=True)
        
    # SpO2
    with col2:
        st.plotly_chart(get_trend_chart(df, "SpO2", "Oxygen Saturation (SpO₂)", "#55d9ff", "%"), use_container_width=True)
        
    # Blood Pressure (SBP, DBP, MAP)
    with col1:
        st.plotly_chart(get_bp_trend_chart(df), use_container_width=True)
        
    # EtCO2
    with col2:
        st.plotly_chart(get_trend_chart(df, "EtCO2", "End-Tidal CO₂ (EtCO₂)", "#ffbf69", "mmHg"), use_container_width=True)
        
    # Respiratory Rate (RR)
    with col1:
        st.plotly_chart(get_trend_chart(df, "RR", "Respiratory Rate (RR)", "#35d39b", "/min"), use_container_width=True)

inject_disclaimer()
