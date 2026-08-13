# adapters/manual_adapter.py

def parse_manual_vitals(hr, spo2, sbp, dbp, etco2, rr, map_val=None):
    """
    Standardizes manual input fields.
    """
    hr_val = float(hr)
    spo2_val = float(spo2)
    sbp_val = float(sbp)
    dbp_val = float(dbp)
    etco2_val = float(etco2)
    rr_val = float(rr)
    
    if map_val is None or map_val == 0:
        map_val = dbp_val + (sbp_val - dbp_val) / 3.0
    else:
        map_val = float(map_val)
        
    return {
        "HR": hr_val,
        "SpO2": spo2_val,
        "SBP": sbp_val,
        "DBP": dbp_val,
        "MAP": round(map_val, 1),
        "EtCO2": etco2_val,
        "RR": rr_val
    }
