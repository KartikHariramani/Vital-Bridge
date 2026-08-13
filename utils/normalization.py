# utils/normalization.py

NORMALIZATION_RANGES = {
    "HR": (40, 160),
    "SpO2": (80, 100),
    "SBP": (70, 190),
    "DBP": (40, 110),
    "MAP": (50, 140),
    "EtCO2": (15, 55),
    "RR": (8, 32)
}

def normalize_val(val, min_val, max_val):
    return max(0.0, min(1.0, (val - min_val) / (max_val - min_val)))

def normalize_vitals(values):
    """
    Normalizes a dictionary of vitals into [0, 1] values.
    Provides fallback/calculated MAP if MAP is missing.
    """
    normalized = {}
    
    # Calculate MAP if missing: MAP = DBP + 1/3 * (SBP - DBP)
    if "MAP" not in values or pd.isna(values["MAP"]) or values["MAP"] is None:
        if "SBP" in values and "DBP" in values:
            try:
                sbp = float(values["SBP"])
                dbp = float(values["DBP"])
                values["MAP"] = dbp + (sbp - dbp) / 3.0
            except Exception:
                values["MAP"] = 90.0 # fallback
        else:
            values["MAP"] = 90.0
            
    for key, (lo, hi) in NORMALIZATION_RANGES.items():
        if key in values:
            try:
                val = float(values[key])
                normalized[key] = normalize_val(val, lo, hi)
            except (ValueError, TypeError):
                normalized[key] = 0.5
        else:
            normalized[key] = 0.5
            
    return normalized
