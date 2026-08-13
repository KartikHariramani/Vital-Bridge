# pages/data_import.py

import streamlit as st
import pandas as pd
from datetime import datetime
from utils.theme import inject_theme_and_header, inject_disclaimer
from utils.prediction import load_bundle, predict_vitals
from adapters.csv_adapter import parse_vital_file

st.set_page_config(
    page_title="VitalBridge - Data Import",
    page_icon="📥",
    layout="wide"
)

inject_theme_and_header()

st.subheader("📥 Bulk Data Import (CSV / Excel)")

st.markdown("""
Upload monitor recordings from clinical databases or digital logs. 
The system automatically maps column aliases (e.g., *Pulse* to *HR*, *SYS* to *SBP*) and normalizes the incoming format.
""")

uploaded_file = st.file_uploader("Choose a CSV or Excel file", type=["csv", "xlsx", "xls"])

if uploaded_file is not None:
    try:
        # Parse standard values using the CSV adapter
        df_imported = parse_vital_file(uploaded_file, uploaded_file.name)
        
        st.success(f"Successfully read file! Detected {len(df_imported)} records.")
        
        # Run ML model on each imported row
        bundle = load_bundle()
        predictions = []
        confidences = []
        risks = []
        
        for idx, row in df_imported.iterrows():
            vitals = {
                "HR": float(row["HR"]),
                "SpO2": float(row["SpO2"]),
                "SBP": float(row["SBP"]),
                "DBP": float(row["DBP"]),
                "MAP": float(row["MAP"]),
                "EtCO2": float(row["EtCO2"]),
                "RR": float(row["RR"])
            }
            label, conf, risk = predict_vitals(bundle, vitals)
            predictions.append(label)
            confidences.append(round(conf * 100, 1))
            risks.append(round(risk, 1))
            
        df_imported["Prediction"] = predictions
        df_imported["Confidence"] = confidences
        df_imported["Risk Score"] = risks
        
        st.markdown("### 📋 Preview of Imported Data & ML Predictions")
        st.dataframe(df_imported, use_container_width=True, hide_index=True)
        
        col1, col2 = st.columns(2)
        with col1:
            if st.button("💾 Append to Active Session History", use_container_width=True, type="primary"):
                # Convert df to list of dicts and extend session history
                new_records = df_imported.to_dict(orient="records")
                st.session_state.history.extend(new_records)
                st.session_state.case_info["Monitor Source"] = f"File: {uploaded_file.name}"
                st.session_state.case_info["Data Source"] = "CSV/Excel Upload"
                st.session_state.case_info["is_active"] = True
                
                st.success(f"Added {len(new_records)} records to active session history!")
                st.rerun()
                
        with col2:
            if st.button("🔄 Replace Session History", use_container_width=True):
                # Replace instead of append
                new_records = df_imported.to_dict(orient="records")
                st.session_state.history = new_records
                st.session_state.case_info["Monitor Source"] = f"File: {uploaded_file.name}"
                st.session_state.case_info["Data Source"] = "CSV/Excel Upload"
                st.session_state.case_info["is_active"] = True
                
                st.success(f"Set session history to {len(new_records)} records!")
                st.rerun()
                
    except Exception as e:
        st.error(f"Error parsing file: {str(e)}")

# Display info about mappings
with st.expander("🔍 Column Name Mappings Reference"):
    st.markdown("""
    The importer automatically matches the following columns (case-insensitive):
    *   **Heart Rate (HR)**: `heart rate`, `hr`, `pulse`, `heartrate`, `hr (bpm)`
    *   **SpO2**: `oxygen saturation`, `spo2`, `sp_o2`, `saturation`, `spo2 (%)`
    *   **Systolic BP (SBP)**: `systolic`, `sys`, `sbp`, `systolic bp`, `sbp (mmHg)`
    *   **Diastolic BP (DBP)**: `diastolic`, `dia`, `dbp`, `diastolic bp`, `dbp (mmHg)`
    *   **Mean Arterial Pressure (MAP)**: `mean arterial pressure`, `map`, `mean pressure` (automatically calculated if absent)
    *   **EtCO2**: `etco2`, `et co2`, `et_co2`, `etco2 (mmHg)`
    *   **Respiratory Rate (RR)**: `respiratory rate`, `rr`, `resp rate`, `rr (/min)`
    """)

inject_disclaimer()
