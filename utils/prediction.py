# utils/prediction.py

import os
import pandas as pd
import numpy as np
from joblib import load
from datetime import datetime, timedelta

FEATURES = ["HR", "SpO2", "SBP", "DBP", "EtCO2", "RR"]

def load_bundle(path="model/vital_model.pkl"):
    """
    Loads the trained model bundle. If it doesn't exist, retrains a default one.
    """
    if not os.path.exists(path):
        from train_model import train_and_save_model
        train_and_save_model()
    return load(path)

def predict_vitals(bundle, values):
    """
    Predicts patient status based on vital signs.
    Returns:
        - label (str): 'Stable', 'Attention Required', or 'Critical Trend'
        - confidence (float): prediction probability for the selected label (0 to 1)
        - risk_score (float): calculated risk score (0 to 100)
    """
    X = pd.DataFrame([[float(values[f]) for f in FEATURES]], columns=FEATURES)
    model = bundle["model"]
    
    label = model.predict(X)[0]
    probs = model.predict_proba(X)[0]
    prob_map = dict(zip(model.classes_, probs))
    
    confidence = float(prob_map.get(label, 0.0))
    
    # Risk Score: Stable=0, Attention Required=55, Critical Trend=100
    risk_score = (prob_map.get("Attention Required", 0.0) * 55.0 + 
                  prob_map.get("Critical Trend", 0.0) * 100.0)
    risk_score = max(0.0, min(100.0, risk_score))
    
    return label, confidence, risk_score

def generate_demo_data(num_readings=150):
    """
    Generates realistic clinical time-series vital data with physiological drifts.
    Transitions through Stable -> Attention Required -> Critical -> Recovery -> Stable.
    """
    bundle = load_bundle()
    rng = np.random.default_rng(42)
    
    base_time = datetime.now() - timedelta(minutes=num_readings)
    history = []
    
    # State drift parameters
    hr = 75.0
    spo2 = 98.5
    sbp = 120.0
    dbp = 78.0
    etco2 = 36.0
    rr = 14.0
    
    for i in range(num_readings):
        # Determine clinical phase based on progression
        # Phase 0: Stable (first 30%)
        # Phase 1: Drift towards Attention Required (30% to 55%)
        # Phase 2: Critical Trend (55% to 75%)
        # Phase 3: Recovery (75% to 100%)
        progress = i / num_readings
        
        if progress < 0.30:
            # Stable phase
            hr += rng.normal(0, 0.5)
            spo2 += rng.normal(0, 0.05)
            sbp += rng.normal(0, 0.6)
            dbp += rng.normal(0, 0.4)
            etco2 += rng.normal(0, 0.2)
            rr += rng.normal(0, 0.15)
            
            # Keep in normal bounds
            hr = max(60.0, min(85.0, hr))
            spo2 = max(97.0, min(100.0, spo2))
            sbp = max(110.0, min(130.0, sbp))
            dbp = max(70.0, min(85.0, dbp))
            etco2 = max(33.0, min(38.0, etco2))
            rr = max(12.0, min(16.0, rr))
            
        elif progress < 0.55:
            # Entering distress (Attention Required)
            hr += rng.normal(0.8, 0.7) # HR rising
            spo2 += rng.normal(-0.15, 0.1) # SpO2 dropping
            sbp += rng.normal(-0.9, 0.8) # BP dropping
            dbp += rng.normal(-0.5, 0.5)
            etco2 += rng.normal(0.4, 0.3) # EtCO2 rising (hypoventilation)
            rr += rng.normal(0.3, 0.2) # RR rising
            
            hr = max(80.0, min(110.0, hr))
            spo2 = max(92.0, min(97.0, spo2))
            sbp = max(95.0, min(120.0, sbp))
            dbp = max(60.0, min(75.0, dbp))
            etco2 = max(37.0, min(44.0, etco2))
            rr = max(16.0, min(24.0, rr))
            
        elif progress < 0.75:
            # Critical distress
            hr += rng.normal(1.2, 1.0)
            spo2 += rng.normal(-0.4, 0.15)
            sbp += rng.normal(-1.5, 1.2)
            dbp += rng.normal(-0.8, 0.7)
            etco2 += rng.normal(0.6, 0.4)
            rr += rng.normal(0.5, 0.3)
            
            hr = max(100.0, min(140.0, hr))
            spo2 = max(82.0, min(92.0, spo2))
            sbp = max(75.0, min(95.0, sbp))
            dbp = max(45.0, min(60.0, dbp))
            etco2 = max(42.0, min(55.0, etco2))
            rr = max(22.0, min(32.0, rr))
            
        else:
            # Recovery (treatment administered)
            hr += rng.normal(-1.5, 0.9)
            spo2 += rng.normal(0.6, 0.1)
            sbp += rng.normal(1.8, 1.0)
            dbp += rng.normal(0.9, 0.6)
            etco2 += rng.normal(-0.6, 0.3)
            rr += rng.normal(-0.5, 0.2)
            
            hr = max(70.0, min(115.0, hr))
            spo2 = max(90.0, min(99.0, spo2))
            sbp = max(90.0, min(125.0, sbp))
            dbp = max(60.0, min(80.0, dbp))
            etco2 = max(34.0, min(45.0, etco2))
            rr = max(13.0, min(25.0, rr))

        # Build map
        map_val = dbp + (sbp - dbp) / 3.0
        
        values = {
            "HR": round(hr, 1),
            "SpO2": round(spo2, 1),
            "SBP": round(sbp, 1),
            "DBP": round(dbp, 1),
            "MAP": round(map_val, 1),
            "EtCO2": round(etco2, 1),
            "RR": round(rr, 1)
        }
        
        # Predict label and confidence
        label, conf, risk = predict_vitals(bundle, values)
        
        ts_str = (base_time + timedelta(minutes=i)).strftime("%H:%M:%S")
        history.append({
            "Timestamp": ts_str,
            **values,
            "Prediction": label,
            "Confidence": round(conf * 100, 1),
            "Risk Score": round(risk, 1)
        })
        
    return history
