# pages/analytics.py

import streamlit as st
import pandas as pd
from utils.theme import inject_theme_and_header, inject_disclaimer
from visualization.radar import get_radar_chart
from visualization.heatmap import get_vitals_heatmap
from visualization.correlation import get_correlation_matrix

st.set_page_config(
    page_title="VitalBridge - Analytics",
    page_icon="📊",
    layout="wide"
)

inject_theme_and_header()

st.subheader("📊 Advanced Physiological Analytics")

if not st.session_state.history:
    st.info("Awaiting clinical data. Go to the Home reception center or Data Import to load records.")
else:
    df = pd.DataFrame(st.session_state.history)
    latest_vitals = st.session_state.history[-1]
    
    col1, col2 = st.columns([1, 1.2])
    
    with col1:
        st.markdown("### 🕸️ Current Vital Profile (Radar)")
        st.write("Displays normalized vitals. Equalized shape helps identify overall clinical pattern deviance at a glance.")
        st.plotly_chart(get_radar_chart(latest_vitals), use_container_width=True)
        
    with col2:
        st.markdown("### 🌡️ Vital Sign Heatmap")
        st.write("Normalized parameter values over time to highlight systemic drifts across different channels simultaneously.")
        st.plotly_chart(get_vitals_heatmap(df), use_container_width=True)
        
    st.markdown("---")
    
    col3, col4 = st.columns([1.2, 0.8])
    with col3:
        st.markdown("### 🧮 Parameter Correlation Matrix")
        st.write("Calculates Pearson correlation coefficients across the monitoring history to find coupled parameters (e.g. SpO₂ dropping alongside breathing rate drops).")
        st.plotly_chart(get_correlation_matrix(df), use_container_width=True)
        
    with col4:
        st.markdown("### 🧬 Analytical Insights")
        # Generate some smart insights based on correlation or value thresholds
        st.markdown("""
        *   **Multi-system Coupling**: Correlation values near +1 or -1 show coupled movements. For example, heart rate often rises to compensate for falling blood pressure or SpO₂.
        *   **Drift Analysis**: The heatmap reveals slow, persistent physiological drifts that can go unnoticed in discrete numerical readouts.
        *   **Profile Symmetry**: A symmetrical pentagon/hexagon on the radar profile represents balanced parameters, while asymmetric spikes highlight critical outliers.
        """)

inject_disclaimer()
