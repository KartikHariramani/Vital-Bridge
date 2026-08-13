
FEATURES = ["HR", "SpO2", "SBP", "DBP", "EtCO2", "RR"]

RANGES = {
    "HR": (20, 240),
    "SpO2": (0, 100),
    "SBP": (30, 250),
    "DBP": (15, 180),
    "EtCO2": (1, 100),
    "RR": (1, 80),
}

def validate(values):
    errors = []
    for key, (lo, hi) in RANGES.items():
        value = float(values[key])
        if not (lo <= value <= hi):
            errors.append(f"{key} must be between {lo} and {hi}.")
    if values["DBP"] >= values["SBP"]:
        errors.append("Diastolic BP should be lower than systolic BP.")
    return errors
