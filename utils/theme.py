# utils/theme.py

import streamlit as st
from datetime import datetime

def init_session_state():
    """
    Initializes globally shared session state variables.
    """
    if "history" not in st.session_state:
        st.session_state.history = []
        
    if "case_info" not in st.session_state:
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
        
    if "demo" not in st.session_state:
        st.session_state.demo = False

def inject_theme_and_header():
    """
    Injects custom CSS style rules and header components.
    """
    init_session_state()
    
    st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;600;800&family=Inter:wght@300;400;600;700&display=swap');
    
    :root {
      --bg: #07111f;
      --panel: #0d1a2b;
      --panel2: #102238;
      --line: #1b3048;
      --text: #edf5ff;
      --muted: #8fa5bd;
      --cyan: #55d9ff;
      --green: #35d39b;
      --amber: #ffbf69;
      --red: #ff6b7a;
    }
    
    .stApp {
      background:
        radial-gradient(circle at 10% 10%, rgba(85, 217, 255, 0.12), transparent 40%),
        radial-gradient(circle at 90% 10%, rgba(53, 211, 155, 0.08), transparent 45%),
        var(--bg);
      color: var(--text);
    }
    
    .block-container {
      max-width: 1400px;
      padding-top: 1.5rem;
      padding-bottom: 3rem;
    }
    
    h1, h2, h3, p, span, label, div {
      font-family: 'Outfit', 'Inter', system-ui, sans-serif;
    }
    
    .hero {
      padding: 24px 30px;
      border: 1px solid var(--line);
      border-radius: 20px;
      background: linear-gradient(135deg, rgba(13,26,43,0.92), rgba(8,16,28,0.96));
      box-shadow: 0 16px 45px rgba(0,0,0,0.35);
      margin-bottom: 25px;
    }
    
    .hero-title {
      font-size: 36px;
      font-weight: 800;
      letter-spacing: -0.8px;
      background: linear-gradient(90deg, #ffffff, #55d9ff);
      -webkit-background-clip: text;
      -webkit-text-fill-color: transparent;
    }
    
    .hero-sub {
      color: var(--muted);
      margin-top: 4px;
      font-size: 15px;
      font-weight: 400;
    }
    
    .badge {
      display: inline-block;
      padding: 4px 10px;
      border-radius: 8px;
      background: rgba(85,217,255,0.08);
      color: var(--cyan);
      border: 1px solid rgba(85,217,255,0.2);
      font-size: 11px;
      font-weight: 700;
      text-transform: uppercase;
      letter-spacing: 0.8px;
      margin-bottom: 8px;
    }
    
    .status-container {
      display: flex;
      flex-wrap: wrap;
      gap: 15px;
      margin-top: 15px;
      padding-top: 15px;
      border-top: 1px solid var(--line);
    }
    
    .status-indicator {
      display: flex;
      align-items: center;
      font-size: 12px;
      color: var(--muted);
      font-weight: 600;
    }
    
    .status-dot {
      height: 8px;
      width: 8px;
      border-radius: 50%;
      display: inline-block;
      margin-right: 8px;
      box-shadow: 0 0 8px currentColor;
    }
    
    .status-active { color: var(--green); }
    .status-inactive { color: var(--muted); }
    
    /* Rounded Cards */
    .vital-card {
      border: 1px solid var(--line);
      border-radius: 18px;
      padding: 20px;
      background: rgba(13,26,43,0.85);
      backdrop-filter: blur(10px);
      box-shadow: 0 8px 30px rgba(0,0,0,0.15);
      position: relative;
      overflow: hidden;
      transition: all 0.3s ease;
    }
    
    .vital-card:hover {
      border-color: rgba(85, 217, 255, 0.4);
      transform: translateY(-2px);
    }
    
    .vital-label {
      color: var(--muted);
      font-size: 12px;
      font-weight: 700;
      text-transform: uppercase;
      letter-spacing: 0.8px;
    }
    
    .vital-value-container {
      display: flex;
      align-items: baseline;
      justify-content: space-between;
      margin-top: 10px;
    }
    
    .vital-value {
      font-size: 32px;
      font-weight: 800;
      color: #ffffff;
    }
    
    .vital-unit {
      font-size: 13px;
      color: var(--muted);
      margin-left: 4px;
    }
    
    .vital-trend {
      font-size: 12px;
      font-weight: 700;
      display: flex;
      align-items: center;
    }
    
    .trend-up { color: var(--red); }
    .trend-down { color: var(--cyan); }
    .trend-stable { color: var(--green); }
    
    .vital-footer {
      margin-top: 10px;
      font-size: 11px;
      color: var(--muted);
      border-top: 1px dashed var(--line);
      padding-top: 8px;
      display: flex;
      justify-content: space-between;
    }
    
    /* Medical Disclaimer Footer */
    .disclaimer-container {
      margin-top: 40px;
      padding: 18px 24px;
      border: 1px solid rgba(255, 107, 122, 0.2);
      border-radius: 12px;
      background: rgba(255, 107, 122, 0.03);
      font-size: 12px;
      color: #ff8b97;
      text-align: center;
      line-height: 1.5;
    }
    
    /* Tables and Streamlit tweaks */
    div[data-testid="stMetric"] {
      background: rgba(13,26,43,0.85) !important;
      border: 1px solid var(--line) !important;
      border-radius: 16px !important;
    }
    
    .sidebar .sidebar-content {
      background-color: var(--panel) !important;
    }
    </style>
    """, unsafe_allow_html=True)
    
    # Render global header banner
    st.markdown(f"""
    <div class="hero">
      <div class="badge">PROTOTYPE • SMART CLINICAL CARE</div>
      <div class="hero-title">VITALBRIDGE</div>
      <div class="hero-sub">Smart Universal Anaesthesia Data Digitizer • From Monitor Data to Intelligent Visualization</div>
      <div class="status-container">
        <div class="status-indicator">
          <span class="status-dot status-active"></span>Data Connected
        </div>
        <div class="status-indicator">
          <span class="status-dot status-active"></span>Local Edge Processing
        </div>
        <div class="status-indicator">
          <span class="status-dot status-active"></span>ML Model Active
        </div>
        <div class="status-indicator">
          <span class="status-dot status-active"></span>Visualization Active
        </div>
      </div>
    </div>
    """, unsafe_allow_html=True)

def inject_disclaimer():
    """
    Renders the safety / medical disclaimer.
    """
    st.markdown("""
    <div class="disclaimer-container">
      <strong>⚠️ SAFETY & MEDICAL DISCLAIMER:</strong><br>
      VitalBridge is a research/hackathon prototype for data digitization and visualization. 
      Predictions are not clinical diagnoses, and must not be used as a substitute for professional medical judgment or direct patient monitoring. 
      Not clinically validated. Localized calculations only.
    </div>
    """, unsafe_allow_html=True)

def get_trend_arrow(current_val, prev_val, param):
    """
    Returns an arrow string and a CSS class for styling the trend.
    """
    if prev_val is None or current_val == prev_val:
        return "→ stable", "trend-stable"
        
    diff = current_val - prev_val
    if param == "SpO2":
        # SpO2 dropping is bad (red), rising is good (green)
        if diff < 0:
            return f"↓ {abs(diff):.1f}%", "trend-up" # Red
        else:
            return f"↑ {abs(diff):.1f}%", "trend-stable" # Green
    else:
        # For other vitals, major changes up are reddish/alerting
        arrow = "↑" if diff > 0 else "↓"
        color_cls = "trend-up" if abs(diff) > (prev_val * 0.1) else "trend-down"
        return f"{arrow} {abs(diff):.1f}", color_cls
