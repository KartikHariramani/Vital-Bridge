# pages/visualization_3d.py

import streamlit as st
import pandas as pd
from utils.theme import inject_theme_and_header, inject_disclaimer
from visualization.visualization_3d import get_3d_vital_space, get_3d_vital_landscape

st.set_page_config(
    page_title="VitalBridge - 3D Vital Space",
    page_icon="🌌",
    layout="wide"
)

inject_theme_and_header()

st.subheader("🌌 3D Multidimensional Vital Analysis")

st.info("💡 **INTERACTIVE ENGINE:** Click and drag to rotate the 3D plots. Scroll to zoom, and right-click & drag to pan. Hover over data nodes to inspect detailed timestamps and state predictions.")

if not st.session_state.history:
    st.info("Awaiting clinical data. Go to the Home reception center or Data Import to load records.")
else:
    df = pd.DataFrame(st.session_state.history)
    
    tab1, tab2 = st.tabs(["💫 3D Vital Space Trajectory", "📐 3D Patient Vital Landscape"])
    
    with tab1:
        st.markdown("""
        #### 3D Vital Space (HR × SpO₂ × EtCO₂)
        This plot connects sequential patient readings over time. The line tracks the patient's state trajectory:
        *   **X axis**: Heart Rate (bpm)
        *   **Y axis**: SpO₂ (%)
        *   **Z axis**: EtCO₂ (mmHg)
        """)
        st.plotly_chart(get_3d_vital_space(df), use_container_width=True)
        
    with tab2:
        st.markdown("""
        #### 3D Patient Vital Landscape (HR × SpO₂ × MAP)
        This scatter plot maps readings as states clustered by risk:
        *   **X axis**: Heart Rate (bpm)
        *   **Y axis**: SpO₂ (%)
        *   **Z axis**: Mean Arterial Pressure (MAP)
        *   **Point Color**: State Alert Category (Green = Stable, Orange = Attention, Red = Critical)
        *   **Point Size**: Continuous Risk Score (Larger points indicate higher physiological stress/distress)
        """)
        st.plotly_chart(get_3d_vital_landscape(df), use_container_width=True)

    # Medical geometry disclaimer
    st.markdown("""
    <div style="background: rgba(85, 217, 255, 0.05); border: 1px solid rgba(85, 217, 255, 0.15); border-radius: 10px; padding: 15px; margin-top: 20px; font-size: 12px; color: var(--muted);">
      <strong>📐 3D Visualizer Note:</strong> The 3D geometries shown in these charts are analytical projections of multidimensional physiological signals. They do not possess standardized clinical medical geometric meanings, but are meant as visual aids to identify complex trends, drifts, and transitions in clinical states.
    </div>
    """, unsafe_allow_html=True)

inject_disclaimer()
