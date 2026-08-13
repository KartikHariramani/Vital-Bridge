# utils/validation.py

FEATURES = ["HR", "SpO2", "SBP", "DBP", "EtCO2", "RR"]

RANGES = {
    "HR": (20, 240),
    "SpO2": (0, 100),
    "SBP": (30, 250),
    "DBP": (15, 180),
    "EtCO2": (1, 100),
    "RR": (1, 80),
}

def validate_vitals(values):
    """
    Validates vital signs.
    Returns a list of error strings or an empty list if valid.
    """
    errors = []
    for key, (lo, hi) in RANGES.items():
        if key not in values:
            errors.append(f"Missing parameter: {key}")
            continue
        try:
            val = float(values[key])
            if not (lo <= val <= hi):
                errors.append(f"{key} ({val}) must be between {lo} and {hi}.")
        except (ValueError, TypeError):
            errors.append(f"Invalid numeric value for {key}: {values[key]}")

    if "SBP" in values and "DBP" in values:
        try:
            sbp = float(values["SBP"])
            dbp = float(values["DBP"])
            if dbp >= sbp:
                errors.append("Diastolic BP must be less than Systolic BP.")
        except (ValueError, TypeError):
            pass

    return errors
