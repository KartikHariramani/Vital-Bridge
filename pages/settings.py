# pages/settings.py

import streamlit as st
from utils.theme import inject_theme_and_header, inject_disclaimer
from adapters.monitor_adapter import get_lan_monitor_status

st.set_page_config(
    page_title="VitalBridge - System Settings",
    page_icon="⚙️",
    layout="wide"
)

inject_theme_and_header()

st.subheader("⚙️ System Configuration & Device Settings")

col1, col2 = st.columns(2)

with col1:
    st.markdown("### 🛜 Future LAN / API Monitor Integration")
    st.write("Configure connections to physical bedside patient monitors via local area networks.")
    
    st.text_input("Monitor IP Address", value="192.168.1.150", placeholder="e.g. 192.168.1.100")
    st.text_input("Port", value="5001", placeholder="e.g. 5001")
    
    status_info = get_lan_monitor_status()
    st.selectbox("Communication Protocol Driver", status_info["compatible_devices"])
    st.selectbox("Internal Receiver Subsystem", status_info["available_drivers"])
    
    st.info(f"**Integration Status:** {status_info['message']}")
    
    if st.button("🔌 Test LAN Connection", use_container_width=True):
        st.warning("Connection Timeout. LAN integration ready — awaiting validated device protocol.")

with col2:
    st.markdown("### 🧠 Machine Learning Model Status")
    st.write("View the configuration parameters of the decision-support classifier.")
    
    st.markdown("""
    *   **Classifier Algorithm**: `Random Forest Classifier` (Scikit-Learn)
    *   **Ensemble Trees**: `250 estimators`
    *   **Maximum Depth**: `8`
    *   **Class Balancer**: `Balanced Weights`
    *   **Features Evaluated**:
        1.  Heart Rate (HR)
        2.  Oxygen Saturation (SpO₂)
        3.  Systolic Blood Pressure (SBP)
        4.  Diastolic Blood Pressure (DBP)
        5.  End-Tidal Carbon Dioxide (EtCO₂)
        6.  Respiratory Rate (RR)
    """)
    
    if st.button("🔄 Reload Model Weights", use_container_width=True):
        from utils.prediction import load_bundle
        try:
            load_bundle()
            st.success("Model weights reloaded successfully.")
        except Exception as e:
            st.error(f"Error loading model: {str(e)}")

inject_disclaimer()
