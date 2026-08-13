# app.py

import streamlit as st
import pandas as pd
from datetime import datetime
from utils.theme import inject_theme_and_header, inject_disclaimer, init_session_state
from utils.prediction import generate_demo_data

# Set page config first
st.set_page_config(
    page_title="VitalBridge - Anaesthesia Digitizer",
    page_icon="🏥",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Initialize global state and inject styling
init_session_state()
inject_theme_and_header()

st.subheader("🏥 Clinical Case Reception & Control Center")

col1, col2 = st.columns([1.1, 0.9])

with col1:
    st.markdown("""
    ### Welcome to VitalBridge
    VitalBridge serves as an intelligent bridge between raw medical monitors and digital visualization pipelines.
    Use the sidebar links to navigate between the overview, data loading systems, image analysis, and advanced 3D visualizers.
    
    #### ⚙️ Quick Simulation Setup
    To test the full suite of interactive widgets and Plotly visualizations without uploading a file, use the button below to load a synthetic clinical dataset.
    """)
    
    d1, d2 = st.columns(2)
    with d1:
        if st.button("🚀 Load Demo Case (150 Readings)", use_container_width=True, type="primary"):
            st.session_state.history = generate_demo_data(150)
            st.session_state.case_info["Monitor Source"] = "Simulated Anaesthesia Monitor"
            st.session_state.case_info["Data Source"] = "Demo Time-Series"
            st.session_state.case_info["is_active"] = True
            st.session_state.demo = True
            st.success("Demo dataset populated successfully! Navigate to 'Overview' or 'Live Trends'.")
            st.rerun()
            
    with d2:
        if st.button("❌ Clear Case & History", use_container_width=True):
            st.session_state.history = []
            st.session_state.case_info = {
                "Case ID": "CASE-2026-89A",
                "Patient ID": "PT-9982-X",
                "Procedure": "General Laparoscopy",
                "Start Time": datetime.now().strftime("%Y-%m-%d %H:%M"),
                "Elapsed Time": "00:00:00",
                "Monitor Source": "Awaiting device...",
                "Data Source": "Manual / Not set",
                "is_active": False,
                "is_paused": False
            }
            st.session_state.demo = False
            st.info("System reset successfully.")
            st.rerun()

    # Patient Case Config Form
    st.markdown("---")
    st.markdown("### 📋 Case Information Setup")
    with st.form("case_setup_form"):
        c_id = st.text_input("Case ID", value=st.session_state.case_info["Case ID"])
        p_id = st.text_input("Patient ID/Alias", value=st.session_state.case_info["Patient ID"])
        proc = st.text_input("Procedure", value=st.session_state.case_info["Procedure"])
        src = st.selectbox("Data Collection Source Type", 
                           ["Manual Entry", "CSV File Upload", "Excel Sheet", "Monitor Image OCR", "LAN Monitor Stream (Future)"])
        
        submit_setup = st.form_submit_submit = st.form_submit_button("Update Case Metadata", use_container_width=True)
        if submit_setup:
            st.session_state.case_info["Case ID"] = c_id
            st.session_state.case_info["Patient ID"] = p_id
            st.session_state.case_info["Procedure"] = proc
            st.session_state.case_info["Data Source"] = src
            st.success("Case metadata updated.")
            st.rerun()

with col2:
    st.markdown("### 🚦 Current Case Control Status")
    
    # State Indicators
    is_active = st.session_state.case_info["is_active"]
    is_paused = st.session_state.case_info["is_paused"]
    
    status_str = "🟢 Active Monitoring" if (is_active and not is_paused) else \
                 "🟡 Paused Monitoring" if is_paused else "⚪ Idle / Off"
                 
    st.info(f"**Monitoring Status:** {status_str}")
    
    b1, b2, b3 = st.columns(3)
    with b1:
        if st.button("▶️ Start Case", use_container_width=True, disabled=is_active and not is_paused):
            st.session_state.case_info["is_active"] = True
            st.session_state.case_info["is_paused"] = False
            if not st.session_state.history:
                # Add a dummy first reading if starting fresh
                from adapters.manual_adapter import parse_manual_vitals
                dummy = parse_manual_vitals(80, 99, 120, 80, 35, 14)
                dummy["Timestamp"] = datetime.now().strftime("%H:%M:%S")
                dummy["Prediction"] = "Stable"
                dummy["Confidence"] = 100.0
                dummy["Risk Score"] = 0.0
                st.session_state.history.append(dummy)
            st.rerun()
    with b2:
        if st.button("⏸️ Pause", use_container_width=True, disabled=not is_active or is_paused):
            st.session_state.case_info["is_paused"] = True
            st.rerun()
    with b3:
        if st.button("⏹️ End Case", use_container_width=True, disabled=not is_active):
            st.session_state.case_info["is_active"] = False
            st.session_state.case_info["is_paused"] = False
            st.success("Case terminated. Navigate to 'Reports' to compile summaries.")
            st.rerun()
            
    # System Info metrics
    hist_len = len(st.session_state.history)
    st.markdown("---")
    st.markdown("### 📊 Live Session Statistics")
    
    metric_cols = st.columns(3)
    metric_cols[0].metric("Total Readings", f"{hist_len}")
    
    if hist_len > 0:
        df = pd.DataFrame(st.session_state.history)
        preds = df["Prediction"].value_counts()
        stable_cnt = preds.get("Stable", 0)
        warning_cnt = preds.get("Attention Required", 0) + preds.get("Critical Trend", 0)
        
        metric_cols[1].metric("Stable States", f"{stable_cnt}")
        metric_cols[2].metric("Abnormal Trends", f"{warning_cnt}")
    else:
        metric_cols[1].metric("Stable States", "0")
        metric_cols[2].metric("Abnormal Trends", "0")

    st.markdown("### 🖥️ Next Steps")
    st.markdown("""
    1. **Load data**: Go to **Data Import** or **Image OCR** in the sidebar.
    2. **Monitor**: Visit **Overview** to see the vital signs cards and warning status.
    3. **Visualize**: Check **Live Trends** and the **3D Vital Space**.
    4. **Generate Report**: Go to **Reports** to export the clinical summary.
    """)

inject_disclaimer()
