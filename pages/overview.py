# pages/overview.py

import streamlit as st
import pandas as pd
from datetime import datetime
from utils.theme import inject_theme_and_header, inject_disclaimer, get_trend_arrow
from utils.prediction import load_bundle, predict_vitals
from utils.validation import validate_vitals
from adapters.manual_adapter import parse_manual_vitals
from visualization.risk_gauge import get_risk_gauge

st.set_page_config(
    page_title="VitalBridge - Patient Overview",
    page_icon="🩺",
    layout="wide"
)

inject_theme_and_header()

# Header block
st.subheader("🩺 Real-Time Patient cockpit & Overview")

# Calculate elapsed time
if st.session_state.case_info.get("is_active", False):
    try:
        start_dt = datetime.strptime(st.session_state.case_info["Start Time"], "%Y-%m-%d %H:%M")
        elapsed = datetime.now() - start_dt
        hours, remainder = divmod(elapsed.seconds, 3600)
        minutes, seconds = divmod(remainder, 60)
        elapsed_str = f"{elapsed.days * 24 + hours:02d}:{minutes:02d}:{seconds:02d}"
    except Exception:
        elapsed_str = "00:00:00"
else:
    elapsed_str = "00:00:00"

st.session_state.case_info["Elapsed Time"] = elapsed_str

# Patient Case Info Banner
c_info = st.session_state.case_info
st.markdown(f"""
<div style="background: rgba(13,26,43,0.7); border: 1px solid var(--line); border-radius: 12px; padding: 12px 20px; margin-bottom: 20px; font-size: 13px;">
  <div style="display: flex; flex-wrap: wrap; justify-content: space-between; gap: 15px;">
    <div><strong>Case ID:</strong> <span style="color:var(--cyan);">{c_info['Case ID']}</span></div>
    <div><strong>Patient ID:</strong> {c_info['Patient ID']}</div>
    <div><strong>Procedure:</strong> {c_info['Procedure']}</div>
    <div><strong>Start Time:</strong> {c_info['Start Time']}</div>
    <div><strong>Elapsed:</strong> <span style="color:var(--amber);">{elapsed_str}</span></div>
    <div><strong>Source:</strong> {c_info['Data Source']}</div>
  </div>
</div>
""", unsafe_allow_html=True)

# Main layout split
col_vitals, col_pred = st.columns([1.1, 0.9])

with col_vitals:
    st.markdown("### 📊 Current Vitals")
    
    # Grab the current readings
    if st.session_state.history:
        current = st.session_state.history[-1]
        prev = st.session_state.history[-2] if len(st.session_state.history) > 1 else None
    else:
        # Default fallback values
        current = {"HR": 75, "SpO2": 98.5, "SBP": 120, "DBP": 80, "MAP": 93.3, "EtCO2": 36, "RR": 14, "Prediction": "Stable", "Risk Score": 0.0, "Confidence": 100.0}
        prev = None
        
    c1, c2, c3 = st.columns(3)
    c4, c5, c6 = st.columns(3)
    
    # Heart Rate Card
    with c1:
        prev_hr = prev["HR"] if prev else None
        arrow, cl_cls = get_trend_arrow(current["HR"], prev_hr, "HR")
        prev_text = f"Prev: {prev_hr} bpm" if prev_hr else "Awaiting data"
        st.markdown(f"""
        <div class="vital-card">
          <div class="vital-label">Heart Rate</div>
          <div class="vital-value-container">
            <span class="vital-value">{current['HR']}</span>
            <span class="vital-unit">bpm</span>
          </div>
          <div class="vital-footer">
            <span>{prev_text}</span>
            <span class="vital-trend {cl_cls}">{arrow}</span>
          </div>
        </div>
        """, unsafe_allow_html=True)
        
    # SpO2 Card
    with c2:
        prev_spo2 = prev["SpO2"] if prev else None
        arrow, cl_cls = get_trend_arrow(current["SpO2"], prev_spo2, "SpO2")
        prev_text = f"Prev: {prev_spo2}%" if prev_spo2 else "Awaiting data"
        st.markdown(f"""
        <div class="vital-card">
          <div class="vital-label">SpO₂ (Sat)</div>
          <div class="vital-value-container">
            <span class="vital-value">{current['SpO2']}</span>
            <span class="vital-unit">%</span>
          </div>
          <div class="vital-footer">
            <span>{prev_text}</span>
            <span class="vital-trend {cl_cls}">{arrow}</span>
          </div>
        </div>
        """, unsafe_allow_html=True)

    # Blood Pressure Card
    with c3:
        prev_bp = f"{prev['SBP']}/{prev['DBP']}" if prev else None
        arrow_sbp, cl_cls = get_trend_arrow(current["SBP"], prev["SBP"] if prev else None, "SBP")
        prev_text = f"Prev: {prev_bp}" if prev_bp else "Awaiting data"
        st.markdown(f"""
        <div class="vital-card">
          <div class="vital-label">Blood Pressure</div>
          <div class="vital-value-container">
            <span class="vital-value">{current['SBP']}/{current['DBP']}</span>
            <span class="vital-unit">mmHg</span>
          </div>
          <div class="vital-footer">
            <span>{prev_text}</span>
            <span class="vital-trend {cl_cls}">{arrow_sbp}</span>
          </div>
        </div>
        """, unsafe_allow_html=True)

    # MAP Card
    with c4:
        prev_map = prev["MAP"] if prev else None
        arrow, cl_cls = get_trend_arrow(current["MAP"], prev_map, "MAP")
        prev_text = f"Prev: {prev_map:.1f}" if prev_map else "Awaiting data"
        st.markdown(f"""
        <div class="vital-card">
          <div class="vital-label">Mean Arterial (MAP)</div>
          <div class="vital-value-container">
            <span class="vital-value">{current['MAP']:.1f}</span>
            <span class="vital-unit">mmHg</span>
          </div>
          <div class="vital-footer">
            <span>{prev_text}</span>
            <span class="vital-trend {cl_cls}">{arrow}</span>
          </div>
        </div>
        """, unsafe_allow_html=True)

    # EtCO2 Card
    with c5:
        prev_et = prev["EtCO2"] if prev else None
        arrow, cl_cls = get_trend_arrow(current["EtCO2"], prev_et, "EtCO2")
        prev_text = f"Prev: {prev_et}" if prev_et else "Awaiting data"
        st.markdown(f"""
        <div class="vital-card">
          <div class="vital-label">EtCO₂</div>
          <div class="vital-value-container">
            <span class="vital-value">{current['EtCO2']}</span>
            <span class="vital-unit">mmHg</span>
          </div>
          <div class="vital-footer">
            <span>{prev_text}</span>
            <span class="vital-trend {cl_cls}">{arrow}</span>
          </div>
        </div>
        """, unsafe_allow_html=True)

    # RR Card
    with c6:
        prev_rr = prev["RR"] if prev else None
        arrow, cl_cls = get_trend_arrow(current["RR"], prev_rr, "RR")
        prev_text = f"Prev: {prev_rr}" if prev_rr else "Awaiting data"
        st.markdown(f"""
        <div class="vital-card">
          <div class="vital-label">Respiratory Rate</div>
          <div class="vital-value-container">
            <span class="vital-value">{current['RR']}</span>
            <span class="vital-unit">/min</span>
          </div>
          <div class="vital-footer">
            <span>{prev_text}</span>
            <span class="vital-trend {cl_cls}">{arrow}</span>
          </div>
        </div>
        """, unsafe_allow_html=True)

    # Manual input sub-panel
    st.markdown("---")
    st.markdown("### 📝 Enter / Update Vital Signs")
    
    with st.form("manual_entry_form"):
        r1, r2, r3 = st.columns(3)
        with r1:
            hr_in = st.number_input("Heart Rate (bpm)", min_value=20, max_value=240, value=int(current["HR"]))
            sbp_in = st.number_input("Systolic BP (mmHg)", min_value=30, max_value=250, value=int(current["SBP"]))
        with r2:
            spo2_in = st.number_input("SpO₂ (%)", min_value=0, max_value=100, value=int(current["SpO2"]))
            dbp_in = st.number_input("Diastolic BP (mmHg)", min_value=15, max_value=180, value=int(current["DBP"]))
        with r3:
            et_in = st.number_input("EtCO₂ (mmHg)", min_value=1, max_value=100, value=int(current["EtCO2"]))
            rr_in = st.number_input("Resp. Rate (/min)", min_value=1, max_value=80, value=int(current["RR"]))
            
        submitted = st.form_submit_button("Predict Status & Log Reading", type="primary", use_container_width=True)
        
        if submitted:
            # Standardize manual values using adapter
            vitals = parse_manual_vitals(hr_in, spo2_in, sbp_in, dbp_in, et_in, rr_in)
            errors = validate_vitals(vitals)
            
            if errors:
                for err in errors:
                    st.error(err)
            else:
                bundle = load_bundle()
                label, conf, risk = predict_vitals(bundle, vitals)
                
                new_row = {
                    "Timestamp": datetime.now().strftime("%H:%M:%S"),
                    **vitals,
                    "Prediction": label,
                    "Confidence": round(conf * 100, 1),
                    "Risk Score": round(risk, 1)
                }
                
                st.session_state.history.append(new_row)
                st.session_state.case_info["is_active"] = True
                st.success("New reading recorded and predicted successfully.")
                st.rerun()

with col_pred:
    st.markdown("### 🧠 ML Decision-Support Insight")
    
    latest_label = current.get("Prediction", "Stable")
    latest_risk = current.get("Risk Score", 0.0)
    latest_conf = current.get("Confidence", 100.0)
    
    # State mapping for visual display
    if latest_label == "Stable":
        state_color = "var(--green)"
        state_icon = "🟢"
        explanation = "The patient's current vital trend parameters are classified as **STABLE**. Vitals are within expected ranges."
    elif latest_label == "Attention Required":
        state_color = "var(--amber)"
        state_icon = "🟡"
        explanation = "The system has flagged an **ABNORMAL TREND ALERT**. Physiological parameters are showing drift or early signs of deviation."
    else:
        state_color = "var(--red)"
        state_icon = "🔴"
        explanation = "The system has flagged a **CRITICAL TREND ALERT**. Multiple parameters are outside normal safety boundaries."
        
    st.markdown(f"""
    <div style="border:1px solid var(--line); border-radius:18px; padding:24px; background:linear-gradient(135deg, rgba(16,34,56,0.95), rgba(12,25,42,0.92));">
      <div class="pred-title" style="color:var(--muted); font-size:12px; font-weight:800; text-transform:uppercase; letter-spacing:1px;">Prototype Trend Classification</div>
      <div class="pred-status" style="font-size:32px; font-weight:900; color:{state_color}; margin:10px 0;">{state_icon} {latest_label}</div>
      <div style="font-size:14px; margin-bottom:8px;">Model Confidence: <strong>{latest_conf:.1f}%</strong></div>
      <div style="font-size:14px; margin-bottom:16px;">Risk Index: <strong>{latest_risk:.1f}%</strong></div>
      <p style="color:#a7b8ca; line-height:1.5; font-size:14px;">{explanation}</p>
      <div style="font-size:11px; color:#71869c; border-top:1px solid var(--line); padding-top:12px; margin-top:15px;">
        Model: Random Forest Classifier (local edge processing).
      </div>
    </div>
    """, unsafe_allow_html=True)
    
    # Gauge rendering
    st.markdown("---")
    st.plotly_chart(get_risk_gauge(latest_risk), use_container_width=True)

inject_disclaimer()
