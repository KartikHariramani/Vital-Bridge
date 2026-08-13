# pages/reports.py

import streamlit as st
import pandas as pd
from utils.theme import inject_theme_and_header, inject_disclaimer
from utils.pdf_generator import generate_patient_pdf

st.set_page_config(
    page_title="VitalBridge - Reports & Summaries",
    page_icon="📄",
    layout="wide"
)

inject_theme_and_header()

st.subheader("📄 Digital Anaesthesia Case Summary & Reports")

if not st.session_state.history:
    st.info("Awaiting clinical data. Go to the Home reception center or Data Import to load records.")
else:
    df = pd.DataFrame(st.session_state.history)
    c_info = st.session_state.case_info
    
    col_rep1, col_rep2 = st.columns([1, 1])
    
    with col_rep1:
        st.markdown("### 📋 Case Information")
        st.markdown(f"""
        *   **Case ID**: `{c_info['Case ID']}`
        *   **Patient ID**: `{c_info['Patient ID']}`
        *   **Procedure**: `{c_info['Procedure']}`
        *   **Start Time**: `{c_info['Start Time']}`
        *   **Elapsed Time**: `{c_info['Elapsed Time']}`
        *   **Monitor Source**: `{c_info['Monitor Source']}`
        *   **Data Source**: `{c_info['Data Source']}`
        """)
        
        # Prediction timeline count
        st.markdown("### 🔮 Prediction Statistics")
        preds = df["Prediction"].value_counts()
        total = len(df)
        
        st.markdown(f"""
        *   **Total Readings Checked**: {total}
        *   🟢 **Stable state**: {preds.get('Stable', 0)} ({preds.get('Stable', 0)/total*100:.1f}%)
        *   🟡 **Attention Required**: {preds.get('Attention Required', 0)} ({preds.get('Attention Required', 0)/total*100:.1f}%)
        *   🔴 **Critical Trend**: {preds.get('Critical Trend', 0)} ({preds.get('Critical Trend', 0)/total*100:.1f}%)
        """)
        
    with col_rep2:
        st.markdown("### 📈 Session Statistics Summary")
        stats_rows = []
        params = ["HR", "SpO2", "SBP", "DBP", "MAP", "EtCO2", "RR"]
        units = {"HR": "bpm", "SpO2": "%", "SBP": "mmHg", "DBP": "mmHg", "MAP": "mmHg", "EtCO2": "mmHg", "RR": "/min"}
        
        for p in params:
            if p in df.columns:
                stats_rows.append({
                    "Parameter": f"{p} ({units[p]})",
                    "Min": round(df[p].min(), 1),
                    "Max": round(df[p].max(), 1),
                    "Mean": round(df[p].mean(), 1)
                })
        
        st.dataframe(pd.DataFrame(stats_rows), use_container_width=True, hide_index=True)
        
        # Download options
        st.markdown("### 💾 Export Reports")
        
        # CSV Export
        csv_data = df.to_csv(index=False).encode("utf-8")
        st.download_button(
            label="📥 Download CSV Raw Data Log",
            data=csv_data,
            file_name=f"vitalbridge_{c_info['Case ID']}_logs.csv",
            mime="text/csv",
            use_container_width=True
        )
        
        # PDF Export
        try:
            pdf_data = generate_patient_pdf(c_info, st.session_state.history)
            st.download_button(
                label="📥 Download PDF Clinical Summary Report",
                data=pdf_data,
                file_name=f"vitalbridge_{c_info['Case ID']}_summary.pdf",
                mime="application/pdf",
                use_container_width=True,
                type="primary"
            )
        except Exception as e:
            st.error(f"Could not build PDF generator: {str(e)}")

    st.markdown("---")
    st.markdown("### 🗄️ Full Timestamped Session Logs")
    st.dataframe(df, use_container_width=True, hide_index=True)

inject_disclaimer()
